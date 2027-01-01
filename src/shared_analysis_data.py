"""Public, version-pinned shared evidence index for PF analysis and independent watch.

No network requests, private files, user holdings/orders, or trading decisions.
An index pins the exact Git commit and byte hashes of allowlisted public inputs.
Current and historical observations are kept distinct; unknown never means zero.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import re
from zoneinfo import ZoneInfo

try:
    from src.independent_watch_close import load_codes, collection_session, load_public_actions, apply_public_actions, ACTION_PATH
    from src.jpx_market_calendar import is_jpx_session
except ModuleNotFoundError:
    from independent_watch_close import load_codes, collection_session, load_public_actions, apply_public_actions, ACTION_PATH
    from jpx_market_calendar import is_jpx_session

JST = ZoneInfo("Asia/Tokyo")
SCHEMA_VERSION = 1
OUTPUT = "data/shared_analysis_latest.json"
PATHS = {
    "prices": "data/watch_close.json",
    "screening": "data/screening_latest.csv",
    "screening_quality": "data/quality_report.json",
    "fundamentals_primary": "data/fundamentals_latest.csv",
    "company_valuation": "data/intelligence/company_snapshot_latest.csv",
    "company_targets": "data/intelligence/intelligence_targets_latest.csv",
    "events": "data/intelligence/company_events_latest.csv",
    "event_source_health": "data/intelligence/source_health_latest.csv",
    "supply_demand": "data/supply_demand/supply_demand_latest.csv",
    "supply_summary": "data/supply_demand/supply_demand_summary_latest.json",
    "jpx_margin_raw": "data/regime/jpx_margin_latest.csv",
    "jpx_source_index": "data/regime/jpx_source_index_latest.csv",
    "market_regime": "data/regime/market_regime_latest.json",
    "market_coverage": "data/data_coverage_latest.json",
    "decision_context": "data/decision_context_latest.json",
    "system_health": "data/health/latest.json",
    "public_corporate_actions": ACTION_PATH,
    "research_watchlist": "config/independent_watchlist.csv",
    "master_watchlist": "config/watchlist_master.csv",
    "intelligence_watchlist": "config/intelligence_watchlist.csv",
}
HASH = re.compile(r"^[a-f0-9]{40}$")
JP = re.compile(r"^[0-9][0-9A-Z]{3}$")


def completed_session(now):
    now = now.astimezone(JST)
    day = now.date()
    if now.time() < dt.time(15, 30):
        day -= dt.timedelta(days=1)
    while not is_jpx_session(day):
        day -= dt.timedelta(days=1)
    return day


def number(x, positive=False):
    try:
        if isinstance(x, bool) or x in (None, ""):
            return False
        n = float(x)
        return math.isfinite(n) and (n > 0 if positive else n >= 0)
    except (ValueError, TypeError):
        return False


def timestamp(v):
    try:
        z = dt.datetime.fromisoformat(str(v).replace("Z", "+00:00"))
        return z.astimezone(JST) if z.tzinfo else None
    except (ValueError, TypeError):
        return None


def valid_close(row, code, day, now):
    if not isinstance(row, dict) or row.get("status") != "dated_quote":
        return False
    if row.get("ticker") != code + ".T" or row.get("price_date") != str(day):
        return False
    t = timestamp(row.get("market_time"))
    fetched = timestamp(row.get("retrieved_at"))
    if not t or not fetched or t.date() != day or not t <= fetched <= now:
        return False
    if collection_session(fetched) != day:
        return False
    if t.time() < dt.time(15, 30):
        end = timestamp(row.get("session_end"))
        if (not row.get("last_trade_before_close") or not end or end.date() != day
                or not dt.time(15,30) <= end.time() or end > fetched):
            return False
    return number(row.get("close"), True)


def read_source(root, key, commit):
    path = PATHS[key]
    try:
        raw = (root / path).read_bytes()
        if path.endswith(".json"):
            obj = json.loads(raw)
            if not isinstance(obj, dict):
                raise ValueError("not an object")
        else:
            reader = csv.DictReader(raw.decode("utf-8-sig").splitlines(keepends=True))
            if not reader.fieldnames:
                raise ValueError("missing CSV header")
            obj = list(reader)
        return obj, {"path": path, "commit": commit,
                     "sha256": hashlib.sha256(raw).hexdigest(), "status": "available"}
    except (OSError, ValueError, UnicodeError, csv.Error):
        return None, {"path": path, "commit": commit, "status": "missing_or_invalid"}


def jp_codes(rows, target, predicate=lambda r: True):
    return set(str(r.get("code", "")).strip().upper() for r in (rows or [])
               if (r.get("market") in ("JP", None) and str(r.get("code","")).strip().upper() in target
                   and predicate(r)))


def dated_strings(rows, key):
    return sorted({str(r.get(key)) for r in (rows or []) if r.get(key)})


def margin_coverage(rows, index, target=(), now=None):
    """Normalize only the recognized JPX daily-publication table.

    This is a restricted population, not market-wide credit balance.
    Validate the declared date and units, identity and totals against breakdown.
    Unmatched securities or malformed rows are unknown, never zero.
    """
    matches = [r for r in (index or []) if r.get("dataset") == "margin"]
    record = matches[0] if len(matches) == 1 else {}
    try:
        reported = int(record["rows"])
    except (KeyError, ValueError, TypeError):
        reported = None
    saved = len(rows or [])
    state = ("missing" if not saved or reported is None else
             "row_count_mismatch" if reported != saved else "raw_only_unverified")
    base = {"state": state, "source_rows": reported, "saved_rows": saved,
            "source_url": record.get("download_url"), "retrieved_at": record.get("fetched_at"),
            "verified_security_balance_count": 0, "target_covered_count": 0,
            "missing_target_codes": sorted(target), "observations": {},
            "note": "JPX daily-publication subset only; unmatched stocks or unrecognized schema are unknown."}
    if state != "raw_only_unverified":
        return base
    source = str(record.get("download_url") or "")
    source_match = re.fullmatch(r"https://www\.jpx\.co\.jp/[^?#]+/(20[0-9]{6})_mtdaily\.xlsx", source)
    if not source_match:
        return base
    try:
        day = dt.datetime.strptime(source_match.group(1), "%Y%m%d").date()
    except ValueError:
        return base
    fetched = timestamp(record.get("fetched_at"))
    if not fetched or not is_jpx_session(day) or fetched.date() < day or (now and fetched > now):
        return base
    # The source file declares both the application date and the share unit.
    if not any(str(r.get("1 銘柄欄:") or "").strip() == "as of " + day.strftime("%Y/%m/%d") + " application based" for r in rows):
        return base
    if not any("(Unit:1Share)" in str(r.get("Unnamed: 22") or "") for r in rows):
        return base
    if not any(str(r.get("Unnamed: 6") or "").strip() == "コード"
               and "Outstanding Sales" in str(r.get("Unnamed: 8") or "")
               and "Outstanding Purchases" in str(r.get("Unnamed: 11") or "") for r in rows):
        return base
    def integer(v, signed=False):
        v = str(v or "").strip().replace(",", "").replace("▲", "-")
        if not re.fullmatch(r"-?[0-9]+", v):
            raise ValueError("not an integer")
        n = int(v)
        if n < 0 and not signed:
            raise ValueError("negative balance")
        return n
    out, duplicates, invalid = {}, set(), 0
    for r in rows:
        raw = str(r.get("Unnamed: 6") or "").strip()
        if not re.fullmatch(r"[0-9][0-9A-Z]{3}0", raw):
            continue
        code = raw[:-1]
        try:
            if not re.fullmatch(r"JP[A-Z0-9]{10}", str(r.get("Unnamed: 7") or "")):
                raise ValueError("ISIN missing")
            s, p = integer(r.get("Unnamed: 8")), integer(r.get("Unnamed: 11"))
            sn, ss = integer(r.get("Unnamed: 15")), integer(r.get("Unnamed: 17"))
            pn, ps = integer(r.get("Unnamed: 19")), integer(r.get("Unnamed: 21"))
            if s != sn + ss or p != pn + ps:
                raise ValueError("breakdown mismatch")
            ds, dp = integer(r.get("Unnamed: 9"), True), integer(r.get("Unnamed: 12"), True)
        except ValueError:
            invalid += 1
            duplicates.add(code)
            continue
        if code in out:
            duplicates.add(code)
        out[code] = {"code": code, "as_of_date": str(day), "unit": "shares",
                     "sell_balance": s, "buy_balance": p, "sell_daily_change": ds,
                     "buy_daily_change": dp, "buy_to_sell_ratio": p/s if s else None,
                     "source_url": source, "retrieved_at": record["fetched_at"],
                     "status": "verified_table_row",
                     "scope": "JPX issues subject to daily publication"}
    out = {c:v for c,v in out.items() if c not in duplicates}
    selected = {c:v for c,v in out.items() if c in target}
    base.update(state="normalized_subset" if out else "raw_only_unverified",
                verified_security_balance_count=len(out), target_covered_count=len(selected),
                missing_target_codes=sorted(set(target)-set(selected)), observations=selected,
                as_of_date=str(day), invalid_rows=invalid, ambiguous_codes=sorted(duplicates))
    return base


def corporate_action_evidence(events, target, current, historical, actions):
    pattern = re.compile(r"株式分割|株式併合|新株予約権|ライツ[・ ]?オファリング|"
                         r"stock split|reverse split|rights (?:issue|offering)|warrants?", re.I)
    candidates = []
    for r in events:
        code = str(r.get("code", "")).strip().upper()
        title = r.get("title") or ""
        if code not in target or r.get("market") not in ("JP", None) or not pattern.search(title):
            continue
        candidates.append({k: r.get(k) for k in ("code", "event_date", "title", "source",
                                                  "source_url", "source_tier", "data_status")})
    splits = {c: h["quote"].get("split_dates") for c, h in historical.items()
              if h["quote"].get("split_dates")}
    return {"state": "unverified", "provider_split_dates": splits,
            "verified_manual_actions": [a for a in actions if a["code"] in target],
            "comparison_blocked_codes": sorted(c for c,h in current.items() if h["comparison_assessment"].get("known_action_blocked_periods")),
            "event_candidates": candidates,
            "current_prices_with_provider_split_check": sum(
                "split_dates" in h["quote"] for h in current.values()),
            "note": "Announcement dates are not effective/ex-right dates. Rights holdings, split entitlement, "
                    "cost basis and order adjustments require verified corporate action terms and private broker originals."}


def safe_previous(value):
    return (value if isinstance(value, dict) and
            value.get("schema_version") == SCHEMA_VERSION else {})


def ref_valid(ref):
    return (isinstance(ref, dict) and ref.get("path") == PATHS["prices"]
            and HASH.fullmatch(str(ref.get("commit", ""))) is not None
            and re.fullmatch(r"[a-f0-9]{64}", str(ref.get("sha256", ""))) is not None)


def build(root, source_commit, now=None, previous=None):
    if not HASH.fullmatch(source_commit):
        raise ValueError("source commit must be an immutable Git SHA")
    now = (now or dt.datetime.now(JST)).astimezone(JST)
    day = completed_session(now)
    target = load_codes(root)
    actions = load_public_actions(root)
    previous = safe_previous(previous)
    objects, refs = {}, {}
    for key in PATHS:
        objects[key], refs[key] = read_source(root, key, source_commit)

    watch = objects["prices"] or {}
    watch_ref = refs["prices"]
    current, historical, missing = {}, {}, []
    old = previous.get("price_observations", {})
    old_history = previous.get("last_successful_price", {})
    for code in target:
        q = (watch.get("quotes") or {}).get(code, {})
        if watch.get("schema_version") == 2 and ref_valid(watch_ref) and q.get("price_date"):
            try:
                qday = dt.date.fromisoformat(q["price_date"])
            except (TypeError, ValueError):
                qday = None
            if qday and qday <= day and valid_close(q, code, qday, now):
                historical[code] = {"quote": q, "source_ref": watch_ref}
        for prior in (old.get(code), old_history.get(code)):
            if not isinstance(prior, dict) or not ref_valid(prior.get("source_ref")):
                continue
            pq = prior.get("quote") or {}
            try:
                pday = dt.date.fromisoformat(pq["price_date"])
            except (KeyError, TypeError, ValueError):
                continue
            if pday > day or not valid_close(pq, code, pday, now):
                continue
            new = historical.get(code, {}).get("quote", {})
            if not new or (pq["price_date"], pq["retrieved_at"]) > (new["price_date"], new["retrieved_at"]):
                historical[code] = {"quote": pq, "source_ref": prior["source_ref"]}
        if code in historical and historical[code]["quote"]["price_date"] == str(day):
            h = historical[code]
            assessed = apply_public_actions(h["quote"],actions,day)
            current[code] = dict(h, comparison_assessment={
                "known_action_blocked_periods": assessed.get("known_action_blocked_periods",[]),
                "known_public_actions": assessed.get("known_public_actions",[]),
                "returns_pct": assessed.get("returns_pct",{}),
                "volume_ratio": assessed.get("volume_ratio"),
            }, status=("current_source" if h["source_ref"]["commit"] == source_commit
                                            else "retained_verified_same_session"))
        else:
            missing.append(code)

    target_set = set(target)
    valuations = objects["company_valuation"] or []
    primary = objects["fundamentals_primary"] or []
    supply = objects["supply_demand"] or []
    events = objects["events"] or []
    targets = objects["company_targets"] or []
    source_health = objects["event_source_health"] or []
    quality = objects["screening_quality"] or {}
    regime = objects["market_regime"] or {}
    ref_status = {k: v["status"] for k, v in refs.items()}
    price_coverage = {"expected_jpx_session": str(day), "target_count": len(target),
                      "current_count": len(current), "missing_codes": missing,
                      "volume_count": sum(number(v["quote"].get("volume")) for v in current.values()),
                      "return_20d_count": sum("20" in (v["comparison_assessment"].get("returns_pct") or {}) for v in current.values()),
                      "retained_same_session_count": sum(v["status"] != "current_source" or bool(v.get("quote", {}).get("retained_from")) for v in current.values()),
                      "state": "complete" if not missing else ("partial" if current else "missing"),
                      "source_status": watch.get("status", "missing"),
                      "source_expected_date": watch.get("expected_date"),
                      "source_generated_at": watch.get("generated_at")}
    primary_codes = jp_codes(primary,target_set,lambda r:
        r.get("source_tier")=="primary" and bool(r.get("document_id")) and bool(r.get("filed_date"))
        and any(number(r.get(k)) for k in ("net_sales_jpy","assets_jpy","liabilities_jpy")))
    valuation_codes = jp_codes(valuations,target_set,lambda r:
        any(number(r.get(k),True) for k in ("yf_trailing_pe","yf_forward_pe","yf_pbr")))
    supply_codes = jp_codes(supply,target_set)
    dated_short_codes = jp_codes(supply,target_set,lambda r:
        bool(r.get("short_interest_as_of")) and number(r.get("shares_short")))
    coverage = {
        "prices": price_coverage,
        "company_targets": {"covered_count": len(jp_codes(targets,target_set)),
                            "missing_codes": sorted(target_set-jp_codes(targets,target_set))},
        "fundamentals_primary": {
            "covered_count": len(primary_codes),
            "missing_codes": sorted(target_set-primary_codes),
            "filed_dates": dated_strings(primary,"filed_date"),
            "note": "Filing observations, not a guarantee for latest period or complete statements"},
        "company_valuation": {
            "covered_count": len(valuation_codes),
            "missing_codes": sorted(target_set-valuation_codes),
            "retrieved_at": dated_strings(valuations,"fetched_at"),
            "note": "Secondary valuation and own price timestamp; never substitute as verified session close"},
        "supply_demand": {
            "target_rows_count": len(supply_codes),
            "missing_codes": sorted(target_set-supply_codes),
            "dated_short_interest_count": len(dated_short_codes),
            "missing_dated_short_interest_codes": sorted(target_set-dated_short_codes),
            "price_as_of": dated_strings(supply,"price_as_of"),
            "note": "Short-interest is not Japanese exchange margin balance; missing margin remains unverified"},
        "jpx_margin": margin_coverage(objects["jpx_margin_raw"], objects["jpx_source_index"], target_set, now),
        "corporate_actions": corporate_action_evidence(events,target_set,current,historical,actions),
        "events": {"matched_company_count":len(jp_codes(events,target_set)),
                   "event_rows": len(events), "completeness": "unverified",
                   "source_health": [{k:h.get(k) for k in ("source","status","records","fetched_at","source_tier")}
                                     for h in source_health],
                   "note": "Zero matches or transport success do not establish no disclosures"},
        "screening": {"rows":len(objects["screening"] or []),
                      "generated_at":quality.get("generated_at_utc"),
                      "price_timestamp_status":quality.get("price_timestamp_status","unverified"),
                      "run_status":quality.get("run_status","unknown"),
                      "note":"Research ranking only; price_date may be missing"},
        "market_regime": {"generated_at":regime.get("generated_at_utc"),
                          "date_jst":regime.get("date_jst"),
                          "data_status":regime.get("data_status","unknown"),
                          "note":"Component timestamps and proxy labels remain in source"},
    }
    # Keep historical source references when an input disappears or becomes
    # malformed. A previously readable file is not necessarily decision-quality.
    last_available = {}
    prior_refs = previous.get("sources", {})
    prior_last = previous.get("last_available_sources", {})
    for key, ref in refs.items():
        if ref["status"] == "available":
            continue
        for oldref in (prior_refs.get(key), prior_last.get(key)):
            if (isinstance(oldref,dict) and oldref.get("path")==PATHS[key]
                    and HASH.fullmatch(str(oldref.get("commit","")))
                    and re.fullmatch(r"[a-f0-9]{64}",str(oldref.get("sha256","")))):
                last_available[key]=dict(oldref,status="historical_reference_only")
                break

    # One version ID for the underlying evidence, not a time-based pseudo refresh.
    identity = {"evidence_contract_revision":4,"expected_jpx_session":str(day),
                "hashes":{k:v.get("sha256",v["status"]) for k,v in refs.items()},
                "retained":{c:(h["source_ref"]["sha256"],h["quote"]["price_date"])
                            for c,h in historical.items()}}
    snapshot_id = hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()[:24]
    return {"schema_version":SCHEMA_VERSION,"snapshot_id":snapshot_id,
            "generated_at_jst":now.isoformat(),"source_commit":source_commit,
            "expected_jpx_session":str(day),"scope":"public research evidence only; no private portfolio",
            "status":"complete_price_only" if not missing else "partial_price_evidence",
            "sources":refs,"last_available_sources":last_available,"coverage":coverage,"research_codes":sorted(target),
            "price_observations":current,
            "last_successful_price":{c:h for c,h in historical.items() if c not in current},
            "consumer_contract":{
                "use": "PF analysis, independent watch, dot: same snapshot_id and immutable source commit",
                "dates":"Respect actual observation dates, not generated_at; current prior session before close",
                "price":"Use price_observations for completed JP research prices; not executable quote",
                "other":"Read allowlisted pinned files and coverage; missing is unknown, not adverse or zero",
                "corporate_actions":"Use comparison_assessment for returns/volume ratios; raw quote unchanged. Verify effective/ex-right dates, ratio, separate entitlement and broker execution; no automatic holdings or P&L changes from a price discontinuity or news title.",
                "private":"Join latest authorized Drive originals/decision ledgers locally; never publish holdings or user-specific analysis",
                "interpretation":"Independent analysis; no trade or portfolio allocation instruction",
            }}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--source-commit",required=True)
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    out=args.output or args.root/OUTPUT
    try:
        previous=json.loads(out.read_text(encoding="utf-8"))
    except (OSError,ValueError):
        previous={}
    value=build(args.root,args.source_commit,previous=previous)
    if previous.get("snapshot_id")==value["snapshot_id"]:
        print("Unchanged public evidence:",value["snapshot_id"])
        return
    out.parent.mkdir(parents=True,exist_ok=True)
    tmp=out.with_suffix(".tmp")
    tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    tmp.replace(out)
    print("Shared evidence:",value["snapshot_id"],value["coverage"]["prices"])


if __name__=="__main__":
    main()
