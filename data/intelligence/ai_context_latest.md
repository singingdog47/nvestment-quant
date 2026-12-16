# AI Decision Context — Investment Quant v1.6

Generated quality score: **0.838** / actionable=True

## Market Regime v1.5
{
  "version": "1.5.3",
  "engine_version": "1.5.3",
  "generated_at": "2026-12-16T17:58:53+00:00",
  "generated_at_utc": "2026-12-16T17:58:53+00:00",
  "date_jst": "2026-12-17",
  "data_status": "ok",
  "regime_label": "DEFENSIVE",
  "regime_score": 35.07,
  "confidence": 1.0,
  "actionable": true,
  "actionability": {
    "minimum_confidence": 0.6,
    "critical_market_series_available": 3,
    "critical_market_series_expected": 3,
    "missing_core_context": [],
    "reasons": []
  },
  "overheated_flag": false,
  "stress_flag": false,
  "thin_liquidity_flag": true,
  "treasury_volatility_shock_flag": false,
  "sq_execution_caution_flag": false,
  "regime_flags": [
    "THIN_LIQUIDITY"
  ],
  "components": {
    "trend": 1.1273010167227566,
    "stress": 68.52000040054321,
    "participation": 32.56811594202899,
    "liquidity": 32.239239966626684,
    "positioning": 62.495955222488874
  },
  "evidence": {
    "trend_series": 4,
    "vix": 24.059999465942383,
    "hy_oas": 3.91,
    "ig_oas": 1.03,
    "treasury_volatility_proxy": 84.754,
    "treasury_volatility_percentile_rank": 0.746,
    "treasury_volatility_stress_score": 44.05,
    "treasury_volatility_as_of_date": "2026-12-15",
    "treasury_volatility_status": "ok",
    "treasury_volatility_is_ice_move": false,
    "breadth_n": 9510,
    "breadth_status": "ok",
    "breadth_source_as_of_utc": "2026-12-16T17:58:51.415663+00:00",
    "nfci": -0.433,
    "volume_ratio20_mean": 0.4802059991656671,
    "positioning_sources": {
      "jpx_raw_healthy": 4,
      "cftc_normalized_values": 22
    },
    "component_coverage": {
      "trend": 1.0,
      "stress": 1.0,
      "participation": 1.0,
      "liquidity": 1.0,
      "positioning": 1.0
    },
    "critical_context_coverage": {
      "fred_credit_financial_conditions": 1.0,
      "available": 3,
      "expected": 3,
      "multiplier": 1.0
    },
    "base_weighted_coverage": 1.0,
    "confidence_method": "weighted subcomponent coverage x critical FRED context multiplier",
    "jpx_official_turnover_date": "2026-12-16",
    "jpx_official_turnover_million_jpy": 8548703.0,
    "jpx_official_turnover_status": "ok"
  },
  "execution_overlay": {
    "sq": {
      "version": "1.0",
      "enabled": true,
      "active": false,
      "as_of_date": "2026-12-17",
      "next_major_sq_date": "2027-03-12",
      "days_to_sq": 85,
      "event_proximity_score": 0.0,
      "pressure_intensity_score": 0.0,
      "confidence": 0.4,
      "data_status": "partial",
      "manual_input_freshness": "missing",
      "manual_input_age_days": null,
      "execution_caution_points": 0.0,
      "caution_cap_points": 15.0,
      "execution_stance": "NORMAL",
      "directional_bias": "UNDETERMINED",
      "price_structure": {
        "spot": 58198.2109375,
        "put_wall": null,
        "call_wall": null,
        "magnet_strike": null,
        "nearest_reference_distance_pct": null
      },
      "evidence": {
        "put_call_oi_ratio": null,
        "front_futures_share": null,
        "arbitrage_balance_zscore": null,
        "nikkei_vi_percentile": null,
        "component_scores": {
          "event_proximity": 0.0,
          "option_oi_imbalance": null,
          "front_futures_concentration": null,
          "strike_pin_proximity": null,
          "arbitrage_balance_extreme": null,
          "nikkei_vi_percentile": null
        },
        "source_notes": null
      },
      "policy_effects": {
        "alter_security_ranking": false,
        "alter_fundamental_score": false,
        "alter_investment_thesis": false,
        "use_for_execution_timing_only": true
      },
      "tactics": [
        "no_sq_specific_change"
      ],
      "rule": "SQ is a short-lived market-structure overlay. Use it for staging and limit-order timing only; do not infer direction from open interest alone."
    }
  },
  "rule": "Regime is context, not a trade signal. If actionable=false, do not infer missing market facts.",
  "execution_rule": "SQ may alter staging, patience, and limit-order execution only. It must not alter security ranking, fundamental score, or investment thesis.",
  "source_priority": "official/public primary > internal v1.3 data > free secondary market feed > model inference"
}

## Policy guardrails
{
  "regime_label": "defensive",
  "absolute_defense_cash_jpy": 500000,
  "cash_target_range": [
    0.15,
    0.18
  ],
  "max_single_stock_weight": 0.05,
  "lifestyle_bucket_max_weight": 0.05,
  "exploration_bucket_max_weight": 0.1,
  "new_capital_top_rank_only": 5,
  "decision_gate": "OPEN_FOR_ANALYSIS",
  "note": "Guardrail only. This file never places orders."
}

## Integration health
{
  "generated_at": "2026-12-16T18:00:06+00:00",
  "components": {
    "market_regime": {
      "status": "ok",
      "path": "data/regime/market_regime_latest.json",
      "age_hours": 0.01,
      "stale_limit_hours": 36
    },
    "v1_3_screening": {
      "status": "ok",
      "path": "data/screening_latest.csv",
      "age_hours": 0.02,
      "stale_limit_hours": 36
    },
    "v1_3_screening_full": {
      "status": "ok",
      "path": "data/screening_full.csv.gz",
      "age_hours": 0.02,
      "stale_limit_hours": 36
    },
    "v1_3_quality": {
      "status": "ok",
      "path": "data/quality_report.json",
      "age_hours": 0.02,
      "stale_limit_hours": 36
    },
    "v1_3_daily_report": {
      "status": "ok",
      "path": "data/daily_report.md",
      "age_hours": 0.02,
      "stale_limit_hours": 36
    },
    "fundamentals": {
      "status": "ok",
      "path": "data/fundamentals_latest.csv",
      "age_hours": 0.0,
      "stale_limit_hours": 3600
    }
  },
  "system_status": "ok"
}

## Source health
- TDnet: ok / records=0 / tier=primary
- EDINET: ok / records=11 / tier=primary
- SEC: ok / records=37 / tier=primary
- CompanyIR: ok / records=0 / tier=primary
- NewsRSS: ok / records=57 / tier=secondary
- yfinance: ok / records=40 / tier=secondary

## v1.3 Daily Quant Screen report (existing output; preserved)
# Daily Quant Report

- Data retrieved (UTC): 2026-12-16T17:58:51.415663+00:00
- Price basis: TradingView scanner close; exact exchange timestamp unavailable.
- This report is for research. A high score is not a buy signal.

## Development status

- System version: v2.13
- Status: operational; private Drive history, valuation, monthly attribution v1.1, dynamic cash/tax friction, anti-FOMO execution controls, PayPay swing research monitor, non-directional major-SQ execution timing overlay, and monitored-security supply/demand context active
- Stable fallback: stable-report-v2.6
- Rollback ready: True

## Cross-market score policy

- JP/US factor inputs are percentile-ranked within their own market.
- Cross-market score is the percentile of the completed composite within each home market; it represents relative standing, not absolute valuation equivalence.
- Orders still require market-specific fundamentals, price verification, and portfolio-fit review.

## Concentration guard

- Maximum displayed research candidates per market for Financials or Shipping: 2
- Mortgage REITs are watch-only and excluded from the research-candidate list.

## Theme distribution in unfiltered score leaders

| Market | Theme | Names in top 20 |
|---|---|---:|
| JP | Financials | 4 |
| JP | Other | 16 |
| US | Financials | 6 |
| US | Other | 9 |
| US | Shipping | 5 |

## Research candidates

| Market | Mkt Rank | Ticker | Name | Theme | Raw score | Cross-mkt pct | Daily change |
|---|---:|---|---|---|---:|---:|---|
| JP | 1 | 575A.T | MAEZAWA Holdings CO.,LTD. | Other | 79.8 | 100.0 | unchanged |
| JP | 2 | 4595.T | MIZUHO MEDY CO.,LTD. | Other | 75.1 | 99.9 | unchanged |
| JP | 3 | 6196.T | Strike Group Co.,Ltd. | Other | 74.1 | 99.9 | unchanged |
| JP | 4 | 6750.T | ELECOM CO.,LTD. | Other | 73.5 | 99.8 | unchanged |
| JP | 5 | 8624.T | Ichiyoshi Securities Co.,Ltd. | Financials | 72.2 | 99.8 | unchanged |
| JP | 6 | 8704.T | TRADERS HOLDINGS CO.,LTD. | Other | 72.2 | 99.7 | unchanged |
| JP | 7 | 8622.T | Mito Securities Co.,Ltd. | Financials | 71.8 | 99.7 | unchanged |
| JP | 8 | 6927.T | Helios Techno Holding Co.,Ltd. | Other | 71.4 | 99.6 | unchanged |
| JP | 9 | 1873.T | NIHON HOUSE HOLDINGS CO.,LTD. | Other | 71.3 | 99.6 | unchanged |
| JP | 10 | 4771.T | F&M CO.,LTD. | Other | 71.1 | 99.5 | unchanged |
| US | 1 | LTC | LTC Properties, Inc. Common Stock | Other | 84.1 | 100.0 | unchanged |
| US | 2 | CARE | Carter Bankshares, Inc. - Common Stock | Financials | 82.7 | 100.0 | unchanged |
| US | 3 | STNG | Scorpio Tankers Inc. Common Shares | Shipping | 81.6 | 99.9 | unchanged |
| US | 4 | DHT | DHT Holdings, Inc. | Shipping | 81.2 | 99.9 | unchanged |
| US | 5 | NHI | National Health Investors, Inc. Common Stock | Other | 80.3 | 99.9 | unchanged |
| US | 9 | MCHB | Mechanics Bancorp - Class A Common Stock | Financials | 79.6 | 99.8 | new_entry |
| US | 10 | TRMD | TORM plc - Class A Common Stock | Other | 79.5 | 99.7 | unchanged |
| US | 12 | MRP | Millrose Properties, Inc. Class A Common Stock | Other | 79.0 | 99.7 | unchanged |
| US | 13 | TEN | Tsakos Energy Navigation Ltd Common Shares | Other | 78.9 | 99.6 | unchanged |
| US | 14 | CMBT | CMB.TECH NV Ordinary Shares | Other | 78.5 | 99.6 | unchanged |

## Required manual checks before an order

1. Verify the current executable price with the broker.
2. Check the latest earnings release, guidance, and material disclosures.
3. Do not add a second name with the same economic driver without reducing another position.

## Earnings-calendar status

No official cross-market earnings-calendar source is connected. Earnings-date alerts are intentionally marked unavailable rather than guessed.


## Critical / high company events
- [CRITICAL] 6701 NEC | 2026-12-15 | mna | 公開買付報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZO3N
- [CRITICAL] 8377 ほくほくフィナンシャルグループ | Sun, 06 Dec 2026 | guidance | ほくほくフィナンシャルグループ（8377）、資金利益の拡大で中間純利益は設立来の最高益 通期業績予想を上方修正 - ログミーFinance | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiUkFVX3lxTE1Fel9EaDJnOEtQd09vMHdCV1pKVkZBTmlzZTMtNlY2aVU4TDNMNG1hcEhNRGFqYnRRVlRtNnBVQTVOaU9hWHNZdDVyZktGQlpRRmc?oc=5
- [CRITICAL] 2585 ライフドリンク カンパニー | Thu, 12 Nov 2026 | earnings | ライフドリンクカンパニー[2585]：2027年３月期 第２四半期(中間期)決算短信 [日本基準] (連結) 2026年11月12日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞 | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiakFVX3lxTFBTdU95Um5fRWdPNHZNdkwzeWpQbUdnSzdQVDUwM1ZCbXVwOUItc29oTDdZTVppMUE1R2o3S2JadnBaS1p0THFsaHctV2VRZVMtYXRrdUdzTTgwWkd3N1JVR1VsWVZVOC11Q3c?oc=5
- [CRITICAL] 3635 コーエーテクモホールディングス | Tue, 15 Dec 2026 | financing | コーエーテクモホールディングス[3635]：ストック・オプション（第13回新株予約権）の発行内容確定に関するお知らせ 2026年12月15日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞 | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiakFVX3lxTFBLR09scUdJdVhzazl5UVFWbW9uVzdrMVNPQy1qNFlINjFwOFltOXdQNnhla2VwYXJhaUt3NjQwMl9pUkJjRGExLWVMd3dxeWZFSUVvVlhGUS1xVVAxRWxyMXRrZHIyUVJybGc?oc=5
- [CRITICAL] 4063 信越化学工業 | Tue, 27 Oct 2026 | earnings | 信越化学工業[4063]：2027年３月期 第２四半期（中間期）決算短信〔日本基準〕（連結） 2026年10月27日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞 | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiakFVX3lxTE1KcDR4STR3TU1xeG02UW10bGtTVjVjQ2Qzbmw3ZkFIQWhadTdhRFI4aTFHYXR0bVlyYmFmc0R0SXgySE01WGNyenJPT0hVNTIxZGtDcVJaSmF3UzViVDNuZkdNTmJCUWQ0dkE?oc=5
- [CRITICAL] 8377 ほくほくフィナンシャルグループ | Wed, 29 Jul 2026 | earnings | ほくほくフィナンシャルグループ[8377]：2027年3月期 第1四半期決算短信〔日本基準〕（連結） 2026年7月29日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞 | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiakFVX3lxTE1GMWtCNGVHX01TRDB3UW05NWhHSHo5TjZNYWhyQ1BSVERtTkczRXVMMk9lb0Y3MkozaHZiYWlHdDZUX1ZjcDc1LWNnWHBPQzJFd0FqWDFpSUtHRS1TYk1KQ21CTnhtRTRIS1E?oc=5
- [HIGH] LTC LTC Properties, Inc. Common Stock | 2026-11-03 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/887905/000110465926122146/ltc-20260930x10q.htm
- [HIGH] LTC LTC Properties, Inc. Common Stock | 2026-11-03 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/887905/000110465926122029/ltc-20261103x8k.htm
- [HIGH] CARE Carter Bankshares, Inc. - Common Stock | 2026-11-03 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1829576/000182957626000094/care-20261103.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-11-03 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426007363/p15146295_6-k.htm
- [HIGH] RDN Radian Group Inc. Common Stock | 2026-11-03 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/890926/000119312526445390/d136707d8k.htm
- [HIGH] MRP Millrose Properties, Inc. Class A Common Stock | 2026-11-04 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/2017206/000119312526447297/ck0002017206-20260930.htm
- [HIGH] SD SandRidge Energy, Inc. Common Stock | 2026-11-04 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1349436/000162828026070276/sd-20261103.htm
- [HIGH] CARE Carter Bankshares, Inc. - Common Stock | 2026-11-05 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1829576/000182957626000097/care-20260930.htm
- [HIGH] SD SandRidge Energy, Inc. Common Stock | 2026-11-05 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1349436/000162828026071179/sd-20260930.htm
- [HIGH] IRWD Ironwood Pharmaceuticals, Inc. - Class A Common Stock | 2026-11-05 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1446847/000110465926123319/irwd-20260930x10q.htm
- [HIGH] IRWD Ironwood Pharmaceuticals, Inc. - Class A Common Stock | 2026-11-05 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1446847/000110465926123029/tm2629044d1_8k.htm
- [HIGH] RDN Radian Group Inc. Common Stock | 2026-11-05 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/890926/000119312526448639/rdn-20261104.htm
- [HIGH] MCHB Mechanics Bancorp - Class A Common Stock | 2026-11-06 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1518715/000151871526000073/mchb-20260930.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-11-06 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426007482/p15147800_6-k.htm
- [HIGH] RDN Radian Group Inc. Common Stock | 2026-11-06 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/890926/000119312526451985/rdn-20260930.htm
- [HIGH] DHT DHT Holdings, Inc. | 2026-11-09 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1331284/000114036126042813/ef20080524_ex99-1.htm
- [HIGH] NHI National Health Investors, Inc. Common Stock | 2026-11-09 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/877860/000087786026000226/nhi-20261109.htm
- [HIGH] NHI National Health Investors, Inc. Common Stock | 2026-11-09 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/877860/000087786026000223/nhi-20261109.htm
- [HIGH] NHI National Health Investors, Inc. Common Stock | 2026-11-09 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/877860/000087786026000222/nhi-20261109.htm
- [HIGH] NHI National Health Investors, Inc. Common Stock | 2026-11-09 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/877860/000087786026000221/nhi-20260930.htm
- [HIGH] RDN Radian Group Inc. Common Stock | 2026-11-10 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/890926/000119312526455690/d139362d8k.htm
- [HIGH] CARE Carter Bankshares, Inc. - Common Stock | 2026-11-12 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1829576/000182957626000100/care-20261109.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-11-12 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426007622/p15153820_6-k.htm
- [HIGH] CMBT CMB.TECH NV Ordinary Shares | 2026-11-12 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1604481/000091957426007620/p15153826_6-k.htm
- [HIGH] GHXI Gores Holdings XI, Inc. - Class A Ordinary Shares | 2026-11-12 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/2086438/000119312526458672/ck0002086438-20260930.htm
- [HIGH] NHI National Health Investors, Inc. Common Stock | 2026-11-13 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/877860/000087786026000230/nhi-20261109.htm
- [HIGH] ARCI Archimedes Tech SPAC Partners III Co. - Ordinary Share | 2026-11-16 | earnings | SEC 10-Q filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/2083910/000121390026120675/ea0310832-10q_archimedes3.htm
- [HIGH] CMBT CMB.TECH NV Ordinary Shares | 2026-11-17 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1604481/000091957426008175/p15156436_6-k.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-11-18 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426008184/p15157214_6-k.htm
- [HIGH] MCHB Mechanics Bancorp - Class A Common Stock | 2026-11-20 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1518715/000151871526000076/hmst-20261119.htm
- [HIGH] TEN Tsakos Energy Navigation Ltd Common Shares | 2026-11-20 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1166663/000119312526470357/d138948d6k.htm
- [HIGH] TEN Tsakos Energy Navigation Ltd Common Shares | 2026-11-20 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1166663/000119312526470281/d140309d6k.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-11-24 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426008240/p15165454_6-k.htm
- [HIGH] CMBT CMB.TECH NV Ordinary Shares | 2026-11-24 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1604481/000091957426008238/p15165084_6-k.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-12-01 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426008317/p15170042_6-k.htm
- [HIGH] STNG Scorpio Tankers Inc. Common Shares | 2026-12-02 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1483934/000162828026076750/stng6k-12022026.htm
- [HIGH] DHT DHT Holdings, Inc. | 2026-12-08 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1331284/000095015726001330/form6k.htm
- [HIGH] 8766 東京海上ホールディングス | 2026-12-10 | filing | 自己株券買付状況報告書（法２４条の６第１項に基づくもの） | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZMZ2
- [HIGH] 3099 三越伊勢丹ホールディングス | 2026-12-14 | filing | 自己株券買付状況報告書（法２４条の６第１項に基づくもの） | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZN8B
- [HIGH] 1873 NIHON HOUSE HOLDINGS CO.,LTD. | 2026-12-14 | filing | 半期報告書－第59期(2026/05/01－2027/04/30) | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZNLL
- [HIGH] 1873 NIHON HOUSE HOLDINGS CO.,LTD. | 2026-12-14 | filing | 確認書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZN8Q
- [HIGH] 6701 NEC | 2026-12-15 | filing | 変更報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZNVI
- [HIGH] 6701 NEC | 2026-12-15 | filing | 自己株券買付状況報告書（法２４条の６第１項に基づくもの） | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZO3D
- [HIGH] 3635 コーエーテクモホールディングス | 2026-12-15 | filing | 訂正臨時報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZNY3

## Mandatory AI rules
- Primary source > secondary news > model inference.
- A secondary RSS item is a detection signal, never sufficient evidence for a trade.
- If a material fact is missing/stale, write 判断不能 or データ未取得.
- Distinguish price date, event date, filing date, and fetched_at.
- Market Regime is context, not an automatic buy/sell signal.
- v1.3 screening score is candidate ranking, not a trade recommendation.
- Evaluate portfolio impact and alternatives including 何もしない before buy/sell.
- Do not infer the user's private positions from the public GitHub repository. Private portfolio data must be joined from the user's Drive/account data separately.