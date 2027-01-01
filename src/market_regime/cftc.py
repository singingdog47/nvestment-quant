from __future__ import annotations
import io, zipfile
from datetime import datetime, timezone
import pandas as pd, requests
from .common import now_iso


def _find_col(cols, needles):
    for c in cols:
        norm=str(c).lower().replace(" ","_")
        if all(n.lower() in norm for n in needles): return c
    return None


def _normalize(df, market_col):
    if df.empty: return df
    cols=list(df.columns)
    oi=_find_col(cols,["open_interest","all"])
    am_l=_find_col(cols,["asset_mgr","long"]); am_s=_find_col(cols,["asset_mgr","short"])
    lm_l=_find_col(cols,["lev_money","long"]); lm_s=_find_col(cols,["lev_money","short"])
    out=pd.DataFrame({"contract":df[market_col].astype(str)})
    date_col=next((c for c in cols if "report_date" in str(c).lower().replace(" ","_")),None)
    if date_col: out["report_date"]=df[date_col].astype(str)
    if oi:
        o=pd.to_numeric(df[oi],errors="coerce")
        out["open_interest"]=o
        if am_l and am_s:
            net=pd.to_numeric(df[am_l],errors="coerce")-pd.to_numeric(df[am_s],errors="coerce")
            out["asset_mgr_net"]=net; out["asset_mgr_net_pct_oi"]=net/o.replace(0,pd.NA)
        if lm_l and lm_s:
            net=pd.to_numeric(df[lm_l],errors="coerce")-pd.to_numeric(df[lm_s],errors="coerce")
            out["lev_money_net"]=net; out["lev_money_net_pct_oi"]=net/o.replace(0,pd.NA)
    return out


def fetch_cftc(contracts):
    fetched=now_iso(); now=datetime.now(timezone.utc)
    year=now.year
    # The new annual ZIP is not published immediately after New Year.
    # Fetch the prior year's official archive only on early-January 404.
    years=[year, year-1] if now.month == 1 and now.day <= 14 else [year]
    errors=[]
    for candidate in years:
        url=f"https://www.cftc.gov/files/dea/history/fut_fin_txt_{candidate}.zip"
        try:
            r=requests.get(url,timeout=30,headers={"User-Agent":"investment-quant/1.6"})
            r.raise_for_status()
            z=zipfile.ZipFile(io.BytesIO(r.content)); name=z.namelist()[0]
            df=pd.read_csv(z.open(name),low_memory=False)
            market_col=next((c for c in df.columns if "market_and_exchange_names" in str(c).lower().replace(" ","_")),None)
            date_col=next((c for c in df.columns if "report_date" in str(c).lower().replace(" ","_")),None)
            if not market_col or not date_col:
                raise ValueError("market or report date column not found")
            mask=pd.Series(False,index=df.index)
            for k in contracts:
                mask |= df[market_col].astype(str).str.contains(k,case=False,na=False,regex=False)
            out=df[mask].copy()
            out["_d"]=pd.to_datetime(out[date_col],errors="coerce",utc=True)
            out=out[out["_d"].notna() & (out["_d"] <= pd.Timestamp(now))]
            if out.empty:
                raise ValueError("no dated matching contracts")
            out=out.sort_values("_d").groupby(market_col,as_index=False).tail(1)
            # Exclude outdated observations from the model while retaining raw evidence.
            norm=_normalize(out,market_col)
            norm["source_url"]=url; norm["fetched_at"]=fetched
            ages=(pd.Timestamp(now)-pd.to_datetime(norm["report_date"],errors="coerce",utc=True)).dt.days
            norm["data_status"] = ages.apply(lambda age: "ok" if pd.notna(age) and 0 <= age <= 10 else "stale")
            status="ok" if (norm["data_status"]=="ok").all() and candidate==year else "partial"
            if candidate!=year:
                norm["data_status"]="stale"
            return norm,[{"source":"CFTC:COT","status":status,"records":len(norm),"fetched_at":fetched,
                          "as_of_date":str(out["_d"].max().date()),"archive_year":candidate,
                          "error":" | ".join(errors),"source_tier":"primary"}],url
        except Exception as e:
            errors.append(f"{type(e).__name__}: {e}")
            if candidate==year and len(years)>1 and getattr(getattr(e,"response",None),"status_code",None)==404:
                continue
            break
    return pd.DataFrame(),[{"source":"CFTC:COT","status":"error","records":0,"fetched_at":fetched,
                            "error":" | ".join(errors),"source_tier":"primary"}],url
