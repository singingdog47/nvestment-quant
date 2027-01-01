"""Independent dated price snapshot for public research codes only.

Secondary Yahoo daily bars; no brokerage, account, order, or private PF inputs.
No financial advice, trading signals, or IR completeness assertion.
"""
import argparse
import csv
import datetime as dt
import json
import math
import pathlib
import re
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

try:
    from src.jpx_market_calendar import is_jpx_session
except ModuleNotFoundError:
    from jpx_market_calendar import is_jpx_session

JST = ZoneInfo("Asia/Tokyo")
FILES = ("independent_watchlist", "watchlist_master", "intelligence_watchlist")
ACTION_PATH = "config/public_corporate_actions.csv"
ACTION_TYPES = {"stock_split", "reverse_split", "warrant_allotment", "share_allotment"}
BENCHMARKS = {"nikkei225": "^N225", "topix_etf_proxy": "1306.T"}
SOURCE = "Yahoo Finance daily chart (secondary; not exchange-certified)"
CLOSE_TIME = dt.time(15, 30)
COLLECT_FROM = dt.time(15, 50)
OVERNIGHT_CUTOFF = dt.time(9, 0)
CODE = re.compile(r"^[0-9][0-9A-Z]{3}$")


def collection_session(now):
    """A safe same-day close or a delayed run before the next market opens."""
    if now.tzinfo is None:
        raise ValueError("collection clock must be timezone-aware")
    local = now.astimezone(JST)
    day = local.date()
    if is_jpx_session(day) and local.time() >= COLLECT_FROM:
        return day
    yesterday = day - dt.timedelta(days=1)
    if local.time() < OVERNIGHT_CUTOFF and is_jpx_session(yesterday):
        return yesterday
    return None


def latest_completed_session(now):
    """Last session eligible for a closed-price observation, including holidays."""
    if now.tzinfo is None:
        raise ValueError("collection clock must be timezone-aware")
    local = now.astimezone(JST)
    day = local.date()
    if local.time() < COLLECT_FROM:
        day -= dt.timedelta(days=1)
    while not is_jpx_session(day):
        day -= dt.timedelta(days=1)
    return day


def number(x, positive=False):
    return (isinstance(x, (int, float)) and not isinstance(x, bool)
            and math.isfinite(x) and (x > 0 if positive else x >= 0))


def load_codes(root):
    sources = {}
    for fname in FILES:
        path = root / "config" / (fname + ".csv")
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if not {"market", "code"}.issubset(reader.fieldnames or []):
                raise ValueError(f"Invalid headers: {fname}")
            for row in reader:
                if row["market"].strip().upper() != "JP":
                    continue
                code = row["code"].strip().upper()
                if not CODE.fullmatch(code):
                    raise ValueError(f"Invalid JP code in {fname}: {code}")
                if row.get("ticker", "").strip() not in ("", code + ".T"):
                    raise ValueError(f"Ticker/code mismatch in {fname}: {code}")
                sources.setdefault(code, []).append(fname)
    if not sources:
        raise ValueError("Empty public watchlist")
    return {c: sorted(set(s)) for c, s in sorted(sources.items())}


def load_public_actions(root):
    """Manually verified public events, NOT a complete corporate-action feed."""
    path = pathlib.Path(root) / ACTION_PATH
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = {"market", "code", "action_type", "ex_date", "effective_date",
                    "ratio_from", "ratio_to", "source_url", "calendar_source_url"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Invalid corporate action register headers")
        rows, seen = [], set()
        for row in reader:
            day, effective = (dt.date.fromisoformat(row[k]) for k in ("ex_date", "effective_date"))
            key = (row["code"], row["action_type"], day)
            if (row["market"] != "JP" or not CODE.fullmatch(row["code"])
                    or row["action_type"] not in ACTION_TYPES or day > effective
                    or not is_jpx_session(day) or key in seen
                    or not all(number(float(row[k]), True) for k in ("ratio_from", "ratio_to"))
                    or not all(row[k].startswith("https://") for k in ("source_url", "calendar_source_url"))):
                raise ValueError("Invalid or duplicate public corporate action")
            seen.add(key)
            rows.append({k: row[k] for k in sorted(required)})
    return rows


def apply_public_actions(row, actions, day):
    """Retain raw close; suppress unadjusted comparisons crossing a known action."""
    if not isinstance(row, dict) or row.get("status") != "dated_quote":
        return row
    row = dict(row)
    applicable = [a for a in actions if a["code"] + ".T" == row.get("ticker")
                  and dt.date.fromisoformat(a["ex_date"]) <= day]
    blocked = set(row.get("known_action_blocked_periods", []))
    base_dates = row.get("comparison_base_dates", {})
    # Legacy retained quotes without base-day evidence cannot establish
    # comparability if a relevant action may have occurred in the lookback.
    for n in (1, 5, 20):
        base = base_dates.get(str(n))
        if n == 1 and base is None:
            base = row.get("previous_price_date")
        if base is None:
            if applicable:
                blocked.add(n)
        elif any(dt.date.fromisoformat(base) < dt.date.fromisoformat(a["ex_date"]) <= day
                 for a in applicable):
            blocked.add(n)
    row["known_action_blocked_periods"] = sorted(blocked)
    row["known_public_actions"] = applicable
    row["returns_pct"] = {k:v for k,v in row.get("returns_pct",{}).items()
                          if int(k) not in blocked}
    row["relative_to_topix_etf_proxy_pct_points"] = {
        k:v for k,v in row.get("relative_to_topix_etf_proxy_pct_points",{}).items()
        if int(k) not in blocked}
    if 20 in blocked:
        row["volume_ratio"] = None
    if 1 in blocked:
        row["previous_close_comparison"] = "known_corporate_action_crossing_not_comparable"
    return row


def as_jst(ts):
    return dt.datetime.fromtimestamp(ts, JST)


def summarize(result, ticker, day, received):
    meta = result["meta"]
    if (meta.get("symbol") != ticker or meta.get("currency") != "JPY"
            or meta.get("exchangeTimezoneName") != "Asia/Tokyo"):
        raise ValueError("symbol/currency/timezone mismatch")
    # Daily timestamps normally point at the session start, not the closing tick.
    q = result["indicators"]["quote"][0]
    bars = {}
    history = list(zip(result["timestamp"], q["close"], q["volume"], strict=True))
    for ts, price, vol in history:
        d = as_jst(ts).date()
        if d > day:
            raise ValueError("future bar")
        if number(price, positive=True):
            if d in bars:
                raise ValueError("duplicate daily bar")
            bars[d] = (price, vol if number(vol) else None)
    dates = sorted(bars)
    latest = dates[-1] if dates else None
    base = {"source": SOURCE, "ticker": ticker, "retrieved_at": received.isoformat(),
            "price_date": latest.isoformat() if latest else None}
    if latest != day:
        return dict(base, status="missing_or_stale")
    # The current daily bar alone does not establish that the session ended.
    market_ts = meta.get("regularMarketTime")
    if not number(market_ts, positive=True):
        return dict(base, status="close_time_unverified")
    market_time = as_jst(market_ts)
    session_end_raw = (meta.get("currentTradingPeriod") or {}).get("regular", {}).get("end")
    session_end = as_jst(session_end_raw) if number(session_end_raw, positive=True) else None
    session_ended = (session_end is not None and session_end.date() == day
                     and session_end.time() >= CLOSE_TIME and session_end <= received)
    # Illiquid securities may have no closing-auction trade. Accept an explicitly
    # ended same-day regular session, but mark the early last trade for review.
    early_last_trade = market_time.time() < CLOSE_TIME
    if (market_time.date() != day or (early_last_trade and not session_ended)
            or market_time > received or collection_session(received) != day):
        return dict(base, status="close_time_unverified",
                    market_time=market_time.isoformat())
    prices = [bars[d][0] for d in dates]
    vols = [bars[d][1] for d in dates]
    if (not number(meta.get("regularMarketPrice"), positive=True)
            or not math.isclose(meta["regularMarketPrice"], prices[-1], rel_tol=1e-5)):
        return dict(base, status="close_price_mismatch",
                    market_time=market_time.isoformat())
    split_dates = sorted({as_jst(e["date"]).date() for e in
                          (result.get("events", {}).get("splits") or {}).values()})
    returns = {}
    comparison_base_dates = {}
    blocked = []
    for n in (1, 5, 20):
        if len(prices) <= n:
            continue
        comparison_base_dates[str(n)] = dates[-1-n].isoformat()
        if any(dates[-1-n] < s <= day for s in split_dates):
            blocked.append(n)
        else:
            returns[str(n)] = round(100 * (prices[-1] / prices[-1-n] - 1), 3)
    prior_vol = vols[-21:-1] if len(vols) >= 21 else []
    volume_ratio = (round(vols[-1] / (sum(prior_vol) / 20), 4)
                    if vols[-1] is not None and len(prior_vol) == 20
                    and all(v is not None for v in prior_vol) and sum(prior_vol) > 0
                    and not any(dates[-21] < s <= day for s in split_dates)
                    else None)
    return dict(base, status="dated_quote", market_time=market_time.isoformat(),
                session_end=session_end.isoformat() if session_end else None,
                last_trade_before_close=early_last_trade,
                close_verification=("provider_session_ended_early_last_trade" if early_last_trade
                                    else "provider_last_trade_at_or_after_close"),
                close=prices[-1], previous_close=prices[-2] if len(prices) > 1 else None,
                previous_price_date=dates[-2].isoformat() if len(prices) > 1 else None,
                volume=vols[-1], volume_ratio=volume_ratio, returns_pct=returns,
                split_dates=[d.isoformat() for d in split_dates], split_blocked_periods=blocked,
                comparison_base_dates=comparison_base_dates,
                history_count=len(prices),
                previous_close_comparison=("split_crossing_not_comparable" if 1 in blocked
                                           else "corporate_action_check_required"),
                corporate_action_coverage="provider_splits_only; rights_and_other_actions_unverified")


def fetch(ticker, day):
    # One provider, bounded retry. Do not evade denial or rate limiting.
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/"
           + quote(ticker, safe="") + "?interval=1d&range=3mo&events=div%2Csplits")
    for attempt in range(2):
        try:
            with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                         timeout=12) as f:
                payload = json.load(f)
            result = payload["chart"]["result"][0]
            row = summarize(result, ticker, day, dt.datetime.now(JST))
            row["attempts"] = attempt + 1
            return row
        except HTTPError as exc:
            error = f"HTTP {exc.code}"
            if exc.code < 500:
                break
        except (URLError, TimeoutError) as exc:
            error = type(exc).__name__
        except (ValueError, KeyError, IndexError, TypeError, OverflowError) as exc:
            error = f"invalid_response:{type(exc).__name__}"
            break
        if attempt == 0:
            time.sleep(2)
    return {"status": "unavailable", "source": SOURCE, "ticker": ticker,
            "price_date": None, "retrieved_at": dt.datetime.now(JST).isoformat(),
            "attempts": attempt + 1, "error": error}


def valid_current(row, day, ticker=None):
    if (not isinstance(row, dict) or row.get("status") != "dated_quote"
            or row.get("price_date") != str(day) or not number(row.get("close"), positive=True)
            or (ticker is not None and row.get("ticker") != ticker)):
        return False
    try:
        market = dt.datetime.fromisoformat(row["market_time"])
        retrieved = dt.datetime.fromisoformat(row["retrieved_at"])
        if market.tzinfo is None or retrieved.tzinfo is None:
            return False
        market, retrieved = market.astimezone(JST), retrieved.astimezone(JST)
        if market.date() != day or market > retrieved or collection_session(retrieved) != day:
            return False
        if market.time() < CLOSE_TIME:
            end = dt.datetime.fromisoformat(row["session_end"])
            if end.tzinfo is None:
                return False
            end = end.astimezone(JST)
            if not (row.get("last_trade_before_close") and end.date() == day
                    and end.time() >= CLOSE_TIME and end <= retrieved):
                return False
        return True
    except (KeyError, TypeError, ValueError):
        return False


def retain_same_day(rows, previous, day):
    # Never mix old-day or an old schema's unverified records.
    if previous.get("schema_version") != 2 or previous.get("expected_date") != str(day):
        return rows
    for code, row in rows.items():
        old = previous.get("quotes", {}).get(code, {})
        if not valid_current(row, day, code + ".T") and valid_current(old, day, code + ".T"):
            rows[code] = dict(old, retained_from=previous.get("generated_at"),
                              latest_attempt={k: row.get(k) for k in
                                              ("status", "error", "retrieved_at", "attempts")})
    return rows


def snapshot(codes, rows, benchmarks, day, started, previous=None, actions=()):
    previous = previous or {}
    rows = retain_same_day(rows, previous, day)
    # A failed retry must not discard benchmark evidence from the same session.
    benchmarks = dict(benchmarks)
    if previous.get("schema_version") == 2 and previous.get("expected_date") == str(day):
        for key, ticker in BENCHMARKS.items():
            row = benchmarks.get(key, {})
            old = previous.get("benchmarks", {}).get(key, {})
            if not valid_current(row, day, ticker) and valid_current(old, day, ticker):
                benchmarks[key] = dict(old, retained_from=previous.get("generated_at"),
                    latest_attempt={k: row.get(k) for k in ("status", "error", "retrieved_at", "attempts")})
    rows = {c: apply_public_actions(r,actions,day) for c,r in rows.items()}
    for code, row in rows.items():
        row["universe_sources"] = codes[code]
        row.pop("relative_to_topix_etf_proxy_pct_points", None)
        ref = benchmarks.get("topix_etf_proxy", {})
        if valid_current(row, day, code + ".T") and valid_current(ref, day, BENCHMARKS["topix_etf_proxy"]):
            row["relative_to_topix_etf_proxy_pct_points"] = {
                k: round(v - ref["returns_pct"][k], 3)
                for k, v in row["returns_pct"].items() if k in ref.get("returns_pct", {})}
    good = [r for code, r in rows.items() if valid_current(r, day, code + ".T")]
    n = len(rows)
    count = len(good)
    missing = [c for c, r in rows.items() if not valid_current(r, day, c + ".T")]
    status = "complete" if count == n else ("partial" if count else "no_current_quotes")
    return {"schema_version": 2, "source": SOURCE, "expected_date": str(day),
            "started_at": started.isoformat(), "generated_at": dt.datetime.now(JST).isoformat(),
            "status": status, "total": n, "attempted_count": n, "dated_count": count,
            "volume_count": sum(number(r.get("volume")) for r in good),
            "volume_ratio_count": sum(number(r.get("volume_ratio")) for r in good),
            "return_counts": {str(i): sum(str(i) in r.get("returns_pct", {}) for r in good)
                              for i in (1, 5, 20)},
            "missing_codes": missing, "retained_count": sum("retained_from" in r for r in good),
            "early_last_trade_codes": [c for c,r in rows.items() if r.get("last_trade_before_close")],
            "benchmarks": benchmarks,
            "benchmark_coverage": {key: valid_current(benchmarks.get(key, {}), day, ticker)
                                   for key, ticker in BENCHMARKS.items()},
            "coverage_scope": "public research universe only; not private PF",
            "credit_status": "not_collected", "ir_status": "not_collected",
            "corporate_action_coverage": "partial_manual_register_and_provider_splits; not comprehensive",
            "corporate_action_blocked_codes": [c for c,r in rows.items() if r.get("known_action_blocked_periods")],
            "quotes": rows}


def read_previous(path):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            pass
    return {}


def audit_coverage(data, codes, day):
    """Count actual security-level observations rather than trusting summary counters."""
    expected = set(codes)
    quotes = data.get("quotes", {})
    got = {c for c in expected if valid_current(quotes.get(c, {}), day, c + ".T")}
    if (data.get("expected_date") != str(day) or set(quotes) != expected
            or data.get("status") != "complete" or got != expected
            or data.get("dated_count") != len(expected)
            or data.get("total") != len(expected)
            or data.get("attempted_count") != len(expected)):
        raise ValueError("Current price coverage incomplete: "
                         + ",".join(sorted(expected - got)))
    return len(got)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    p.add_argument("--output", type=pathlib.Path, default=pathlib.Path("data/watch_close.json"))
    p.add_argument("--workers", type=int, choices=(1, 2, 3, 4), default=3)
    p.add_argument("--check-universe", action="store_true")
    p.add_argument("--audit-session", type=dt.date.fromisoformat)
    p.add_argument("--collection-session", action="store_true")
    p.add_argument("--audit-latest-completed", action="store_true")
    args = p.parse_args()
    if args.collection_session:
        session = collection_session(dt.datetime.now(JST))
        print(session.isoformat() if session else "none")
        return
    codes = load_codes(args.root)
    actions = load_public_actions(args.root)
    if args.audit_latest_completed:
        day = latest_completed_session(dt.datetime.now(JST))
        print("No collection needed; audited latest completed session", day,
              audit_coverage(read_previous(args.output), codes, day))
        return
    if args.audit_session:
        print("Verified price coverage:", audit_coverage(read_previous(args.output), codes, args.audit_session))
        return
    print(f"Public research universe: {len(codes)}", flush=True)
    if args.check_universe:
        return
    started = dt.datetime.now(JST)
    day = collection_session(started)
    if day is None:
        raise SystemExit("Outside safe close collection window")
    work = [(c, c + ".T") for c in codes] + list(BENCHMARKS.items())
    with ThreadPoolExecutor(args.workers) as pool:
        results = dict(zip((k for k, _ in work),
                           pool.map(lambda x: fetch(x[1], day), work), strict=True))
    if collection_session(dt.datetime.now(JST)) != day:
        raise SystemExit("Collection session changed during collection; no mixed-session release")
    rows = {c: results[c] for c in codes}
    benchmarks = {k: results[k] for k in BENCHMARKS}
    output = snapshot(codes, rows, benchmarks, day, started, read_previous(args.output), actions)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(".tmp")
    temporary.write_text(json.dumps(output, ensure_ascii=False, indent=2,
                                    allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(f"{day} dated {output['dated_count']}/{output['total']}; "
          f"volume {output['volume_count']}/{output['total']}; {output['status']}",
          flush=True)


if __name__ == "__main__":
    main()
