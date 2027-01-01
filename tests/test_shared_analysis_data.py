import csv
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from zoneinfo import ZoneInfo
from unittest.mock import patch

from src.shared_analysis_data import build, completed_session, PATHS, margin_coverage
from src.company_intel.targets import build_targets

JST=ZoneInfo("Asia/Tokyo")
SHA1="a"*40
SHA2="b"*40
NOW=dt.datetime(2026,12,24,13,0,tzinfo=JST)


class SharedTests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory()
        self.root=Path(self.t.name)
        for path in ("config/independent_watchlist.csv","config/watchlist_master.csv","config/intelligence_watchlist.csv"):
            p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text("market,code,ticker\nJP,285A,285A.T\nJP,6072,6072.T\n")
        self.watch={"schema_version":2,"expected_date":"2026-12-23","status":"complete","quotes":{
            k:{"status":"dated_quote","ticker":k+".T","price_date":"2026-12-23",
               "market_time":"2026-12-23T15:30:00+09:00","retrieved_at":"2026-12-23T16:00:00+09:00",
               "close":100,"volume":50,"returns_pct":{"20":5}} for k in ("285A","6072")}}
        self.write("prices",self.watch)

    def tearDown(self): self.t.cleanup()

    def write(self,key,obj):
        p=self.root/PATHS[key];p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(json.dumps(obj) if isinstance(obj,dict) else obj,encoding="utf-8")

    def test_session_before_after_and_holidays(self):
        self.assertEqual(str(completed_session(NOW)),"2026-12-23")
        self.assertEqual(str(completed_session(NOW.replace(hour=16))),"2026-12-24")
        self.assertEqual(str(completed_session(dt.datetime(2026,12,27,17,tzinfo=JST))),"2026-12-25")

    def test_same_snapshot_id_no_pseudo_refresh(self):
        a=build(self.root,SHA1,NOW)
        b=build(self.root,SHA1,NOW+dt.timedelta(minutes=5),a)
        self.assertEqual(a["snapshot_id"],b["snapshot_id"])
        self.assertEqual(a["coverage"]["prices"]["current_count"],2)
        self.assertEqual(a["coverage"]["events"]["completeness"],"unverified")
        self.assertEqual(a["coverage"]["supply_demand"]["dated_short_interest_count"],0)

    def test_stale_not_current_after_close(self):
        a=build(self.root,SHA1,NOW.replace(hour=16))
        self.assertEqual(a["coverage"]["prices"]["current_count"],0)
        self.assertEqual(set(a["last_successful_price"]),{"285A","6072"})
        self.assertEqual(a["coverage"]["prices"]["state"],"missing")

    def test_last_good_retained_but_provenance_preserved(self):
        a=build(self.root,SHA1,NOW)
        self.write("prices",{"schema_version":2,"status":"no_current_quotes","quotes":{}})
        b=build(self.root,SHA2,NOW,a)
        self.assertEqual(b["coverage"]["prices"]["retained_same_session_count"],2)
        self.assertEqual(b["price_observations"]["285A"]["source_ref"]["commit"],SHA1)
        c=build(self.root,SHA2,NOW.replace(hour=17),b)
        self.assertEqual(c["coverage"]["prices"]["current_count"],0)

    def test_invalid_times_and_wrong_ticker(self):
        self.watch["quotes"]["285A"]["ticker"]="9999.T"
        self.watch["quotes"]["6072"]["market_time"]="2026-12-23T11:00:00+09:00"
        self.write("prices",self.watch)
        a=build(self.root,SHA1,NOW)
        self.assertEqual(a["coverage"]["prices"]["current_count"],0)

    def test_overnight_source_is_valid_only_for_actual_previous_session(self):
        for row in self.watch["quotes"].values():
            row["retrieved_at"] = "2026-12-24T03:35:00+09:00"
        self.write("prices", self.watch)
        a = build(self.root, SHA1, NOW)
        self.assertEqual(a["coverage"]["prices"]["current_count"], 2)
        self.assertEqual(build(self.root,SHA1,NOW.replace(hour=17))["coverage"]["prices"]["current_count"], 0)
        self.watch["quotes"]["285A"]["retrieved_at"] = "2026-12-24T09:01:00+09:00"
        self.write("prices", self.watch)
        self.assertEqual(build(self.root,SHA1,NOW)["coverage"]["prices"]["current_count"], 1)

    def test_jpx_daily_subset_requires_date_units_and_balance_breakdown(self):
        row = {"Unnamed: 6":"285A0","Unnamed: 7":"JP1234567890","Unnamed: 8":"10",
               "Unnamed: 9":"-1","Unnamed: 11":"25","Unnamed: 12":"3",
               "Unnamed: 15":"4","Unnamed: 17":"6","Unnamed: 19":"5","Unnamed: 21":"20"}
        rows=[{"1 銘柄欄:":"as of 2026/12/23 application based"},
              {"Unnamed: 22":"(Unit:1Share)"},
              {"Unnamed: 6":"コード","Unnamed: 8":"売残高 Outstanding Sales","Unnamed: 11":"買残高 Outstanding Purchases"},
              row]
        index=[{"dataset":"margin","rows":"4","fetched_at":"2026-12-24T09:00:00+09:00",
                "download_url":"https://www.jpx.co.jp/example/20261223_mtdaily.xlsx"}]
        data=margin_coverage(rows,index,{"285A","6072"},NOW)
        self.assertEqual(data["state"],"normalized_subset")
        self.assertEqual(data["target_covered_count"],1)
        self.assertEqual(data["missing_target_codes"],["6072"])
        self.assertEqual(data["observations"]["285A"]["buy_to_sell_ratio"],2.5)
        row["Unnamed: 17"]="5"
        self.assertEqual(margin_coverage(rows,index,{"285A"},NOW)["target_covered_count"],0)

    def test_credit_row_loss_and_unknown_corporate_actions(self):
        self.write("jpx_margin_raw", "code,raw\n285A,10\n")
        self.write("jpx_source_index", "dataset,rows,fetched_at,download_url\nmargin,3,2026-12-23,https://example.invalid\n")
        self.write("events", "market,code,title,event_date,source_tier\nJP,6072,Example warrant offering,2026-12-23,secondary\n")
        a=build(self.root,SHA1,NOW)
        self.assertEqual(a["coverage"]["jpx_margin"]["state"], "row_count_mismatch")
        self.assertEqual(a["coverage"]["jpx_margin"]["verified_security_balance_count"],0)
        self.assertEqual(a["coverage"]["corporate_actions"]["state"],"unverified")
        self.assertEqual(a["coverage"]["corporate_actions"]["event_candidates"][0]["code"],"6072")
        self.assertEqual(a["coverage"]["supply_demand"]["missing_dated_short_interest_codes"],["285A","6072"])

    def test_authoritative_registry_separates_raw_quote_and_comparison(self):
        self.watch["quotes"]["6072"]["previous_price_date"] = "2026-12-22"
        self.watch["quotes"]["6072"]["comparison_base_dates"] = {"20":"2026-11-25"}
        self.write("prices",self.watch)
        self.write("public_corporate_actions",
            "market,code,action_type,ex_date,effective_date,ratio_from,ratio_to,source_url,calendar_source_url\n"
            "JP,6072,warrant_allotment,2026-12-23,2026-12-24,1,1,https://example.invalid,https://example.invalid\n")
        a=build(self.root,SHA1,NOW)
        v=a["price_observations"]["6072"]
        self.assertEqual(v["quote"]["returns_pct"],{"20":5})
        self.assertEqual(v["comparison_assessment"]["returns_pct"],{})
        self.assertEqual(v["comparison_assessment"]["known_action_blocked_periods"],[1,5,20])
        self.assertEqual(a["coverage"]["prices"]["current_count"],2)
        self.assertEqual(a["coverage"]["prices"]["return_20d_count"],1)
        self.assertEqual(a["coverage"]["corporate_actions"]["comparison_blocked_codes"],["6072"])
        self.assertEqual(a["coverage"]["corporate_actions"]["state"],"unverified")

    def test_missing_file_keeps_historical_reference(self):
        self.write("market_regime",{"date_jst":"2026-12-23","data_status":"ok"})
        a=build(self.root,SHA1,NOW)
        (self.root/PATHS["market_regime"]).unlink()
        b=build(self.root,SHA2,NOW,a)
        self.assertEqual(b["sources"]["market_regime"]["status"],"missing_or_invalid")
        self.assertEqual(b["last_available_sources"]["market_regime"]["commit"],SHA1)
        self.assertEqual(b["last_available_sources"]["market_regime"]["status"],"historical_reference_only")

    def test_only_public_paths(self):
        p=self.root/".private";p.mkdir()
        (p/"account.json").write_text('{"confidential":"do-not-publish"}')
        a=build(self.root,SHA1,NOW)
        self.assertNotIn("do-not-publish",json.dumps(a))
        self.assertTrue(all(not v["path"].startswith(".private") for v in a["sources"].values()))

    def test_targets_never_drop_explicit_watch_due_to_cap(self):
        # The watch scope wins over a smaller screened-leader limit.
        import os
        old=Path.cwd()
        try:
            os.chdir(self.root)
            with patch.dict(os.environ,{"ALLOW_REPO_PORTFOLIO":"0"}):
                d=build_targets(screening_top_n=30,max_targets=1)
            self.assertEqual(set(d.code),{"285A","6072"})
            self.assertEqual(d.loc[d.code=="285A","ticker"].iloc[0],"285A.T")
        finally:
            os.chdir(old)


if __name__=="__main__":
    unittest.main()
