from datetime import datetime, timezone
import io
import zipfile
from types import SimpleNamespace
import pandas as pd
import requests
from market_regime import cftc, treasury_volatility
from market_regime.scoring import score_regime

class JanFirst(datetime):
    @classmethod
    def now(cls, tz=None):
        return cls(2027,1,1, tzinfo=timezone.utc)

def missing_archive():
    r=requests.Response()
    r.status_code=404
    return requests.HTTPError("not published", response=r)

def test_cftc_prior_year_on_404_is_dated_and_excluded_from_score(monkeypatch):
    monkeypatch.setattr(cftc,"datetime",JanFirst)
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,"w") as z:
        z.writestr("report.txt","Market_and_Exchange_Names,Report_Date_as_YYYY-MM-DD,Open_Interest_All,Asset_Mgr_Positions_Long_All,Asset_Mgr_Positions_Short_All\nTEST,2026-12-29,100,70,30\n")
    called=[]
    class Good:
        content=buf.getvalue()
        def raise_for_status(self): pass
    def get(url, **kwargs):
        called.append(url)
        if "2027" in url: raise missing_archive()
        return Good()
    monkeypatch.setattr(cftc.requests,"get",get)
    frame,health,url=cftc.fetch_cftc(["TEST"])
    assert len(called)==2 and len(frame)==1 and "2026" in url
    assert frame.iloc[0]["report_date"]=="2026-12-29"
    assert frame.iloc[0]["data_status"]=="stale"
    assert health[0]["archive_year"]==2026
    components, evidence, *_=score_regime(pd.DataFrame(),pd.DataFrame(),{},[],frame,{"positioning":1.0})
    assert components["positioning"] is None

def test_treasury_prior_year_on_404_is_dated_not_scored(monkeypatch):
    monkeypatch.setattr(treasury_volatility,"datetime",JanFirst)
    frame=pd.DataFrame({"date":pd.bdate_range("2026-01-01", periods=60),
                        "2Y":[4+i*0.001 for i in range(60)],
                        "5Y":[4+i*0.001 for i in range(60)],
                        "10Y":[4+i*0.001 for i in range(60)],
                        "30Y":[4+i*0.001 for i in range(60)]})
    def get(year):
        if year==2027: raise missing_archive()
        return SimpleNamespace(content=b"fixture",url="https://example.invalid/2026")
    monkeypatch.setattr(treasury_volatility,"_get_with_retry",get)
    monkeypatch.setattr(treasury_volatility,"parse_treasury_xml",lambda _:frame)
    result,history,health=treasury_volatility.fetch_treasury_volatility({})
    assert result["data_status"]=="stale"
    assert result["as_of_date"].startswith("2026")
    assert health[0]["status"]=="stale"
    assert not history.empty
