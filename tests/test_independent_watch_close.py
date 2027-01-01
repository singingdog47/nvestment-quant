import datetime as dt
import csv
import pathlib
import tempfile
import unittest
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import independent_watch_close as w

JST = ZoneInfo("Asia/Tokyo")
DAY = dt.date(2026, 12, 23)
NOW = dt.datetime.combine(DAY, dt.time(16, 10), JST)


def epoch(day, hour=9, minute=0):
    return int(dt.datetime.combine(day, dt.time(hour, minute), JST).timestamp())


def fixture():
    days = [DAY - dt.timedelta(days=i) for i in reversed(range(21))]
    return {"meta": {"symbol": "285A.T", "currency": "JPY",
                     "exchangeTimezoneName": "Asia/Tokyo",
                     "regularMarketTime": epoch(DAY, 15, 30), "regularMarketPrice": 120},
            "timestamp": [epoch(d) for d in days],
            "indicators": {"quote": [{"close": list(range(100, 121)),
                                      "volume": [1000] * 20 + [2000]}]}}


class WatchTests(unittest.TestCase):
    def test_real_universe(self):
        c = w.load_codes(pathlib.Path(__file__).resolve().parents[1])
        root = pathlib.Path(__file__).resolve().parents[1]
        expected = set()
        for name in w.FILES:
            with (root / "config" / (name + ".csv")).open(encoding="utf-8-sig") as f:
                expected.update(row["code"].strip().upper() for row in csv.DictReader(f)
                                if row["market"].strip().upper() == "JP")
        self.assertEqual(set(c), expected)
        self.assertTrue(c)

    def test_union_and_invalid_code(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "config").mkdir()
            for name in w.FILES:
                (root / "config" / (name + ".csv")).write_text(
                    "market,code,ticker\nJP,285A,285A.T\nUS,AAPL,AAPL\n")
            self.assertEqual(list(w.load_codes(root)), ["285A"])
            (root / "config" / (w.FILES[0] + ".csv")).write_text(
                "market,code,ticker\nJP,285A,WRONG.T\n")
            with self.assertRaises(ValueError):
                w.load_codes(root)

    def test_current_quote(self):
        r = w.summarize(fixture(), "285A.T", DAY, NOW)
        self.assertEqual(r["status"], "dated_quote")
        self.assertEqual(r["close"], 120)
        self.assertEqual(r["volume_ratio"], 2)
        self.assertAlmostEqual(r["returns_pct"]["20"], 20)
        self.assertEqual(r["price_date"], str(DAY))

    def test_delayed_schedule_validates_previous_session_without_relabeling(self):
        later = dt.datetime.combine(DAY + dt.timedelta(days=1), dt.time(3, 5), JST)
        self.assertEqual(w.collection_session(later), DAY)
        result = w.summarize(fixture(), "285A.T", DAY, later)
        self.assertEqual(result["status"], "dated_quote")
        self.assertEqual(result["price_date"], str(DAY))
        self.assertTrue(w.valid_current(result, DAY, "285A.T"))
        self.assertIsNone(w.collection_session(later.replace(hour=9)))
        self.assertEqual(w.summarize(fixture(), "285A.T", DAY, later.replace(hour=9))["status"],
                         "close_time_unverified")
        r = fixture()
        r["meta"]["regularMarketTime"] = epoch(DAY + dt.timedelta(days=1))
        self.assertEqual(w.summarize(r, "285A.T", DAY, later)["status"], "close_time_unverified")

    def test_early_last_trade_needs_same_session_end_even_overnight(self):
        r = fixture()
        r["meta"]["regularMarketTime"] = epoch(DAY, 15, 20)
        later = dt.datetime.combine(DAY + dt.timedelta(days=1), dt.time(3), JST)
        r["meta"]["currentTradingPeriod"] = {"regular": {"end": epoch(DAY + dt.timedelta(days=1), 15, 30)}}
        self.assertEqual(w.summarize(r, "285A.T", DAY, later)["status"], "close_time_unverified")

    def test_audit_rejects_fabricated_summary_or_wrong_security(self):
        row = w.summarize(fixture(), "285A.T", DAY, NOW)
        data = w.snapshot({"285A": ["test"]}, {"285A": row}, {}, DAY, NOW)
        self.assertEqual(w.audit_coverage(data, {"285A"}, DAY), 1)
        data["quotes"]["285A"]["ticker"] = "6072.T"
        with self.assertRaises(ValueError):
            w.audit_coverage(data, {"285A"}, DAY)

    def test_session_year_end_and_holiday(self):
        self.assertIsNone(w.collection_session(dt.datetime(2026,12,31,17,tzinfo=JST)))
        self.assertEqual(w.collection_session(dt.datetime(2026,12,31,3,tzinfo=JST)),
                         dt.date(2026,12,30))

    def test_holiday_audit_targets_actual_completed_session(self):
        new_year = dt.datetime(2027, 1, 1, 17, tzinfo=JST)
        self.assertIsNone(w.collection_session(new_year))
        self.assertEqual(w.latest_completed_session(new_year), dt.date(2026,12,30))

    def test_benchmark_retention_does_not_relabel_old_day(self):
        row = w.summarize(fixture(), "285A.T", DAY, NOW)
        benchmark = dict(row, ticker="1306.T")
        prior = w.snapshot({"285A":["test"]}, {"285A":dict(row)},
                           {"topix_etf_proxy":benchmark}, DAY, NOW)
        bad = {"status":"missing_or_stale"}
        data = w.snapshot({"285A":["test"]}, {"285A":dict(row)},
                          {"topix_etf_proxy":bad}, DAY, NOW, prior)
        self.assertTrue(data["benchmark_coverage"]["topix_etf_proxy"])
        self.assertIn("retained_from", data["benchmarks"]["topix_etf_proxy"])
        no_benchmark = w.snapshot({"285A":["test"]}, {"285A":dict(prior["quotes"]["285A"])},
                                  {"topix_etf_proxy":bad}, DAY, NOW)
        self.assertNotIn("relative_to_topix_etf_proxy_pct_points", no_benchmark["quotes"]["285A"])

    def test_stale(self):
        r = fixture()
        r["timestamp"].pop()
        r["indicators"]["quote"][0]["close"].pop()
        r["indicators"]["quote"][0]["volume"].pop()
        result = w.summarize(r, "285A.T", DAY, NOW)
        self.assertEqual(result["status"], "missing_or_stale")
        self.assertNotIn("close", result)

    def test_intraday_not_close(self):
        r = fixture()
        r["meta"]["regularMarketTime"] = epoch(DAY, 15, 0)
        self.assertEqual(w.summarize(r, "285A.T", DAY, NOW)["status"],
                         "close_time_unverified")
        self.assertEqual(w.summarize(fixture(), "285A.T", DAY,
                         dt.datetime.combine(DAY, dt.time(15, 40), JST))["status"],
                         "close_time_unverified")

    def test_illiquid_session_ended(self):
        r = fixture()
        r["meta"]["regularMarketTime"] = epoch(DAY, 15, 24)
        r["meta"]["currentTradingPeriod"] = {"regular": {"end": epoch(DAY, 15, 30)}}
        v = w.summarize(r, "285A.T", DAY, NOW)
        self.assertEqual(v["status"], "dated_quote")
        self.assertTrue(v["last_trade_before_close"])
        r["meta"]["currentTradingPeriod"]["regular"]["end"] = epoch(DAY + dt.timedelta(days=1), 15, 30)
        self.assertEqual(w.summarize(r, "285A.T", DAY, NOW)["status"], "close_time_unverified")

    def test_wrong_symbol_and_mismatched_price(self):
        with self.assertRaises(ValueError):
            w.summarize(fixture(), "6072.T", DAY, NOW)
        r = fixture()
        r["meta"]["regularMarketPrice"] = 1
        self.assertEqual(w.summarize(r, "285A.T", DAY, NOW)["status"], "close_price_mismatch")

    def test_float_nan_and_missing_volume(self):
        r = fixture()
        r["indicators"]["quote"][0]["volume"][-1] = None
        v = w.summarize(r, "285A.T", DAY, NOW)
        self.assertEqual(v["status"], "dated_quote")
        self.assertIsNone(v["volume_ratio"])
        r["indicators"]["quote"][0]["close"][-1] = float("nan")
        self.assertEqual(w.summarize(r, "285A.T", DAY, NOW)["status"], "missing_or_stale")

    def test_split_block(self):
        r = fixture()
        r["events"] = {"splits": {"event": {"date": epoch(DAY)}}}
        v = w.summarize(r, "285A.T", DAY, NOW)
        self.assertEqual(v["returns_pct"], {})
        self.assertIsNone(v["volume_ratio"])
        self.assertEqual(v["split_blocked_periods"], [1, 5, 20])
        self.assertEqual(v["previous_close_comparison"], "split_crossing_not_comparable")
        self.assertIn("rights_and_other_actions_unverified", v["corporate_action_coverage"])

    def test_known_rights_event_blocks_only_crossing_periods(self):
        row = w.summarize(fixture(), "285A.T", DAY, NOW)
        event = {"code":"285A","action_type":"warrant_allotment",
                 "ex_date": str(DAY - dt.timedelta(days=3))}
        result = w.apply_public_actions(row,[event],DAY)
        self.assertEqual(result["close"],row["close"])
        self.assertEqual(result["known_action_blocked_periods"],[5,20])
        self.assertEqual(set(result["returns_pct"]),{"1"})
        self.assertIsNone(result["volume_ratio"])
        event["ex_date"] = str(DAY)
        right_day = w.apply_public_actions(row,[event],DAY)
        self.assertEqual(right_day["returns_pct"],{})
        self.assertEqual(right_day["previous_close_comparison"],"known_corporate_action_crossing_not_comparable")
        self.assertEqual(row["returns_pct"]["1"],round(100*(120/119-1),3))
        event["ex_date"] = str(DAY + dt.timedelta(days=1))
        self.assertEqual(w.apply_public_actions(row,[event],DAY)["returns_pct"],row["returns_pct"])

    def test_public_action_register_validation(self):
        root=pathlib.Path(__file__).resolve().parents[1]
        actions=w.load_public_actions(root)
        self.assertTrue(all(a["source_url"].startswith("https://") for a in actions))
        self.assertTrue(all(a["calendar_source_url"].startswith("https://") for a in actions))

    def test_no_prior_day_or_legacy_reuse(self):
        good = w.summarize(fixture(), "285A.T", DAY, NOW)
        rows = {"285A": {"status": "unavailable"}}
        for prior in ({"schema_version": 1, "expected_date": str(DAY), "quotes": {"285A": good}},
                      {"schema_version": 2, "expected_date": "2026-12-22", "quotes": {"285A": good}}):
            self.assertEqual(w.retain_same_day(dict(rows), prior, DAY)["285A"]["status"],
                             "unavailable")
        prior = {"schema_version": 2, "expected_date": str(DAY), "generated_at": NOW.isoformat(),
                 "quotes": {"285A": good}}
        result = w.retain_same_day(dict(rows), prior, DAY)["285A"]
        self.assertEqual(result["status"], "dated_quote")
        self.assertEqual(result["latest_attempt"]["status"], "unavailable")

    def test_coverage_distinguishes_price_volume_ir(self):
        good = w.summarize(fixture(), "285A.T", DAY, NOW)
        rows = {"285A": good, "6072": {"status": "unavailable"}}
        s = w.snapshot({"285A": ["independent_watchlist"], "6072": ["independent_watchlist"]},
                       rows, {}, DAY, NOW)
        self.assertEqual((s["dated_count"], s["total"], s["attempted_count"]), (1, 2, 2))
        self.assertEqual(s["missing_codes"], ["6072"])
        self.assertEqual(s["status"], "partial")
        self.assertEqual(s["ir_status"], "not_collected")
        self.assertEqual(s["credit_status"], "not_collected")


if __name__ == "__main__":
    unittest.main()
