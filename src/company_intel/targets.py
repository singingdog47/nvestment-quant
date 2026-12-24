from __future__ import annotations
import os, re
from pathlib import Path
import pandas as pd
from .common import normalize_code

PRIVATE_CANDIDATES = [
    "config/portfolio.csv", "data/portfolio_latest.csv", "data/portfolio_snapshot_latest.csv"
]

def _read_csv(path):
    try: return pd.read_csv(path, dtype=str, low_memory=False)
    except Exception: return pd.DataFrame()

def _canonical(df: pd.DataFrame, source: str, default_priority="normal") -> pd.DataFrame:
    cols=["market","code","ticker","name","priority","source"]
    if df.empty: return pd.DataFrame(columns=cols)
    ren={}
    for c in df.columns:
        lc=str(c).strip().lower()
        if lc in ("銘柄コード","code","security_code"): ren[c]="code"
        elif lc in ("ticker","symbol","銘柄コード・ティッカー"): ren[c]="ticker"
        elif lc in ("銘柄名","銘柄","name","company"): ren[c]="name"
        elif lc in ("market","市場"): ren[c]="market"
        elif lc in ("priority","watch_priority"): ren[c]="priority"
    df=df.rename(columns=ren).copy()
    if "code" not in df and "ticker" in df:
        df["code"]=df["ticker"].astype(str).str.replace(r"\.T$","",regex=True)
    if "ticker" not in df and "code" in df:
        df["ticker"]=df["code"]
    if "code" not in df: return pd.DataFrame(columns=cols)
    df["code"]=df["code"].map(normalize_code)
    if "market" not in df:
        df["market"]=df["code"].map(lambda x:"JP" if str(x).isdigit() else "US")
    df["market"]=df["market"].astype(str).str.upper().replace({"JAPAN":"JP","USA":"US","UNITED STATES":"US"})
    if "ticker" not in df: df["ticker"]=df["code"]
    # Four-character JPX codes can contain letters (e.g. 285A).
    df["code"]=df.apply(lambda r: re.sub(r"\.T$", "", str(r["code"]).upper()) if r["market"]=="JP" else str(r["code"]), axis=1)
    df["ticker"]=df.apply(lambda r: f"{r['code']}.T" if r["market"]=="JP" and re.fullmatch(r"[0-9][0-9A-Z]{3}",str(r["code"])) else str(r["ticker"]),axis=1)
    if "name" not in df: df["name"]=""
    if "priority" not in df: df["priority"]=default_priority
    df["source"]=source
    return df[cols]

def build_targets(screening_top_n=30, max_targets=80) -> pd.DataFrame:
    pieces=[]
    # v1.3 intentionally keeps portfolio quantities/costs out of the public repo.
    # Private repository portfolio files are read only when explicitly allowed.
    if os.getenv("ALLOW_REPO_PORTFOLIO","0")=="1":
        for p in PRIVATE_CANDIDATES:
            if Path(p).exists():
                x=_canonical(_read_csv(p),"portfolio","critical")
                if not x.empty: pieces.append(x)
    # Public research lists are the same three inputs as the close collector.
    # Keep watchlist metadata on overlapping codes; screened leaders are additive,
    # never allowed to displace explicitly monitored tickers.
    for watchlist_path in ("config/watchlist_master.csv",
                           "config/intelligence_watchlist.csv",
                           "config/independent_watchlist.csv"):
        if Path(watchlist_path).exists():
            w = _read_csv(watchlist_path)
            x=_canonical(w,"watchlist","normal")
            if not x.empty: pieces.append(x)
    rank={"critical":0,"high":1,"normal":2,"low":3}
    cols=["market","code","ticker","name","priority","source"]
    base=pd.concat(pieces,ignore_index=True) if pieces else pd.DataFrame(columns=cols)
    base["_r"]=base["priority"].astype(str).str.lower().map(rank).fillna(2)
    # Preserve all explicitly monitored codes, regardless of screening cap.
    base=base.sort_values("_r",kind="stable").drop_duplicates(["market","code"],keep="first")
    leaders=pd.DataFrame(columns=cols)
    for p in ["data/screening_latest.csv","data/screening_full.csv.gz"]:
        if Path(p).exists():
            leaders=_canonical(_read_csv(p).head(screening_top_n),"screening","normal")
            break
    # Enrich watchlist code-only entries using existing public universe labels,
    # but do not make the full-universe rows new targets.
    if len(base):
        empty=base["name"].fillna("").astype(str).str.strip().eq("")
        if empty.any():
            name_frames=[]
            for path in ("data/screening_latest.csv","data/screening_full.csv.gz"):
                if Path(path).exists():
                    d=_canonical(_read_csv(path),"screening","normal")
                    if len(d): name_frames.append(d)
            if name_frames:
                lookup=pd.concat(name_frames,ignore_index=True)
                lookup=lookup[lookup["name"].fillna("").astype(str).str.strip().ne("")]
                by_key={(r["market"],r["code"]):r["name"] for _,r in lookup.drop_duplicates(["market","code"]).iterrows()}
                base.loc[empty,"name"]=base.loc[empty].apply(
                    lambda r:by_key.get((r["market"],r["code"]),r["ticker"]),axis=1)
            else:
                base.loc[empty,"name"]=base.loc[empty,"ticker"]
    keys=set(zip(base["market"],base["code"]))
    leaders=leaders[~leaders.apply(lambda r:(r["market"],r["code"]) in keys,axis=1)] if len(leaders) else leaders
    leaders=leaders.drop_duplicates(["market","code"]).head(max(0,max_targets-len(base)))
    # The only cap applies to additional screened leaders, not the public watch universe.
    return pd.concat([base.drop(columns="_r"),leaders],ignore_index=True)[cols]
