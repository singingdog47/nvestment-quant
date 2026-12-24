from __future__ import annotations

from pathlib import Path
import pandas as pd

from .common import now_iso, SourceHealth, normalize_code

# Dedicated fundamentals are "primary/structured fundamentals".
FUNDAMENTAL_FILES = [
    "data/fundamentals_latest.csv",
    "data/intelligence/fundamentals_latest.csv",
]

# Screening contains useful fallback fields but must not be counted as a
# dedicated fundamentals feed merely because it has some valuation columns.
SCREENING_FILES = [
    "data/screening_latest.csv",
    "data/intelligence/screening_latest.csv",
]


def _read_source(p):
    try:
        return pd.read_csv(p, dtype=str)
    except Exception:
        return None


def _code_column(df):
    return next(
        (
            c
            for c in df.columns
            if str(c).lower() in ("code", "ticker", "銘柄コード", "symbol")
        ),
        None,
    )


def _normalize_code(df, code_col):
    tmp = df.copy()
    tmp["_code"] = tmp[code_col].astype(str).str.replace(r"\.T$", "", regex=True).map(normalize_code)
    return tmp


def _merge_file(base, p, suffix):
    df = _read_source(p)
    if df is None or df.empty:
        return base, None, []

    code_col = _code_column(df)
    if not code_col:
        return base, None, []

    tmp = _normalize_code(df, code_col)
    src_cols = [c for c in tmp.columns if c not in (code_col, "_code")]
    merged = base.merge(
        tmp.drop_duplicates("_code"),
        left_on="code",
        right_on="_code",
        how="left",
        suffixes=("", suffix),
    )
    return merged, p, src_cols


def _merge_existing(base):
    # 1) Primary fundamentals require traceable EDINET provenance plus an
    # actual numeric standard fact. Metadata alone must NEVER raise coverage.
    metrics = ["net_sales_jpy", "operating_income_jpy", "net_income_jpy",
               "operating_cash_flow_jpy", "assets_jpy", "liabilities_jpy"]
    for p in FUNDAMENTAL_FILES:
        if not Path(p).exists():
            continue
        merged, used, _ = _merge_file(base, p, "_fund")
        if used:
            verified = pd.Series(False, index=merged.index)
            provenance = {"source", "source_tier", "document_id", "source_url",
                          "filed_date", "currency_unit", "period_context"}
            if provenance.issubset(merged.columns):
                # Target rows already have a 'source' column (watchlist/screening).
                # The merged filing source must be read from its suffixed column.
                filing_source = "source_fund" if "source_fund" in merged.columns else "source"
                provenance_ok = (
                    merged[filing_source].eq("EDINET") & merged["source_tier"].eq("primary")
                    & merged["document_id"].notna() & merged["source_url"].notna()
                    & merged["filed_date"].notna() & merged["currency_unit"].eq("JPY")
                    & merged["period_context"].eq("CurrentYear")
                )
                available = [c for c in metrics if c in merged.columns]
                if available:
                    numeric = merged[available].apply(pd.to_numeric, errors="coerce")
                    verified = provenance_ok & numeric.notna().any(axis=1)
            merged.loc[verified, "fundamental_status"] = "ok"
            merged["fundamental_source_file"] = p
            merged["secondary_fundamental_status"] = "missing"
            merged["secondary_fundamental_source_file"] = ""
            return merged

    # 2) v1.3 screening is a fallback/reference snapshot, not primary
    # fundamentals. Keep the data, but do not inflate fundamental coverage.
    for p in SCREENING_FILES:
        if not Path(p).exists():
            continue
        merged, used, src_cols = _merge_file(base, p, "_screen")
        if used:
            available_cols = [c for c in src_cols if c in merged.columns]
            available = (
                merged[available_cols].notna().any(axis=1)
                if available_cols
                else pd.Series(False, index=merged.index)
            )
            merged.loc[available, "secondary_fundamental_status"] = "ok"
            merged["fundamental_source_file"] = ""
            merged["secondary_fundamental_source_file"] = p
            return merged

    base["fundamental_source_file"] = ""
    base["secondary_fundamental_status"] = "missing"
    base["secondary_fundamental_source_file"] = ""
    return base


def _yf_fallback(df, max_targets=40):
    try:
        import yfinance as yf
    except Exception as e:
        return df, SourceHealth(
            "yfinance", "missing", now_iso(), 0, str(e), "secondary"
        )

    rows = 0
    errors = []
    # Supply/demand context is required even when a primary fundamentals feed
    # is available, so inspect every monitored target (within the configured
    # cap).  Keep the supply fields separate from the fundamental status gate:
    # a float-share observation must never inflate fundamental coverage.
    # All explicit public watchlist rows; limit only additional screening rows.
    if "source" in df.columns:
        required=df[df["source"].isin(["watchlist","portfolio"])]
        optional=df[~df.index.isin(required.index)].head(max(0,max_targets-len(required)))
        wanted=pd.concat([required,optional])
    else:
        wanted=df.head(max_targets)

    for idx, r in wanted.iterrows():
        ticker = str(r.get("ticker", "")).strip()
        if not ticker:
            continue
        try:
            info = yf.Ticker(ticker).info or {}
            fundamental_fields = {
                "yf_price": info.get("currentPrice")
                or info.get("regularMarketPrice"),
                "yf_market_cap": info.get("marketCap"),
                "yf_trailing_pe": info.get("trailingPE"),
                "yf_forward_pe": info.get("forwardPE"),
                "yf_pbr": info.get("priceToBook"),
                "yf_roe": info.get("returnOnEquity"),
                "yf_profit_margin": info.get("profitMargins"),
                "yf_revenue_growth": info.get("revenueGrowth"),
                "yf_earnings_growth": info.get("earningsGrowth"),
                "yf_dividend_yield": info.get("dividendYield"),
                "yf_beta": info.get("beta"),
            }
            supply_fields = {
                "yf_shares_outstanding": info.get("sharesOutstanding"),
                "yf_float_shares": info.get("floatShares"),
                "yf_held_percent_insiders": info.get("heldPercentInsiders"),
                "yf_held_percent_institutions": info.get("heldPercentInstitutions"),
                "yf_shares_short": info.get("sharesShort"),
                "yf_shares_short_prior_month": info.get("sharesShortPriorMonth"),
                "yf_short_percent_float": info.get("shortPercentOfFloat"),
                "yf_short_ratio_days": info.get("shortRatio"),
                "yf_short_interest_date": info.get("dateShortInterest"),
                "yf_average_volume": info.get("averageVolume"),
                "yf_regular_market_volume": info.get("regularMarketVolume"),
                "yf_regular_market_change_pct": info.get("regularMarketChangePercent"),
                "yf_regular_market_time": info.get("regularMarketTime"),
            }
            fields = {**fundamental_fields, **supply_fields}
            for k, v in fields.items():
                df.loc[idx, k] = v

            if any(v is not None for k,v in fundamental_fields.items() if k != "yf_price"):
                df.loc[idx, "secondary_snapshot_status"] = "ok"
                df.loc[idx, "secondary_snapshot_source"] = "yfinance"
            if any(v is not None for v in supply_fields.values()):
                df.loc[idx, "supply_demand_source_status"] = "ok"
                df.loc[idx, "supply_demand_source"] = "yfinance"

            if any(v is not None for v in fields.values()):
                rows += 1
        except Exception as e:
            errors.append(f"{ticker}:{type(e).__name__}")

    status = "ok" if not errors else ("partial" if rows else "error")
    return df, SourceHealth(
        "yfinance",
        status,
        now_iso(),
        rows,
        " | ".join(errors)[:1000],
        "secondary",
    )


def build_snapshot(targets, yfinance_enabled=True, yfinance_max_targets=40):
    base = targets.copy()
    base["fetched_at"] = now_iso()
    base["fundamental_status"] = "missing"
    base["secondary_snapshot_status"] = "missing"
    base["secondary_snapshot_source"] = ""
    base["supply_demand_source_status"] = "missing"
    base["supply_demand_source"] = ""
    base["secondary_fundamental_status"] = "missing"
    base["secondary_fundamental_source_file"] = ""

    merged = _merge_existing(base)

    if yfinance_enabled:
        return _yf_fallback(merged, yfinance_max_targets)

    return merged, SourceHealth(
        "yfinance", "disabled", now_iso(), 0, "", "secondary"
    )
