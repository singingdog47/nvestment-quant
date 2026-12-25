# AI Decision Context — Investment Quant v1.6

Generated quality score: **0.669** / actionable=False

## Market Regime v1.5
{
  "version": "1.5.3",
  "engine_version": "1.5.3",
  "generated_at": "2026-12-25T14:49:00+00:00",
  "generated_at_utc": "2026-12-25T14:49:00+00:00",
  "date_jst": "2026-12-25",
  "data_status": "ok",
  "regime_label": "NEUTRAL",
  "regime_score": 57.22,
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
    "trend": 61.19196511834816,
    "stress": 79.77750022888183,
    "participation": 44.72264129047232,
    "liquidity": 26.85166278568113,
    "positioning": 59.422081278935224
  },
  "evidence": {
    "trend_series": 4,
    "vix": 14.819999694824219,
    "hy_oas": 3.55,
    "ig_oas": 0.96,
    "treasury_volatility_proxy": 79.29,
    "treasury_volatility_percentile_rank": 0.6151,
    "treasury_volatility_stress_score": 53.87,
    "treasury_volatility_as_of_date": "2026-12-24",
    "treasury_volatility_status": "ok",
    "treasury_volatility_is_ice_move": false,
    "breadth_n": 9498,
    "breadth_status": "ok",
    "breadth_source_as_of_utc": "2026-12-25T14:48:58.642514+00:00",
    "nfci": -0.438,
    "volume_ratio20_mean": 0.3446415696420282,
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
    "jpx_official_turnover_date": "2026-12-25",
    "jpx_official_turnover_million_jpy": 4819125.0,
    "jpx_official_turnover_status": "ok"
  },
  "execution_overlay": {
    "sq": {
      "version": "1.0",
      "enabled": true,
      "active": false,
      "as_of_date": "2026-12-25",
      "next_major_sq_date": "2027-03-12",
      "days_to_sq": 77,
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
        "spot": 60245.0390625,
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
  "regime_label": "neutral",
  "absolute_defense_cash_jpy": 500000,
  "cash_target_range": [
    0.15,
    0.18
  ],
  "max_single_stock_weight": 0.05,
  "lifestyle_bucket_max_weight": 0.05,
  "exploration_bucket_max_weight": 0.1,
  "new_capital_top_rank_only": 5,
  "decision_gate": "BLOCK_DATA_QUALITY",
  "note": "Guardrail only. This file never places orders."
}

## Integration health
{
  "generated_at": "2026-12-25T14:50:02+00:00",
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
- TDnet: not_implemented / records=0 / tier=primary / Authorised TDnet feed not configured; disclosure coverage unverified
- EDINET: ok / records=14 / tier=primary
- SEC: ok / records=31 / tier=primary
- CompanyIR: missing / records=0 / tier=primary / official pages checked=0/62; not full disclosure coverage | 
- NewsRSS: ok / records=60 / tier=secondary
- yfinance: ok / records=79 / tier=secondary

## v1.3 Daily Quant Screen report (existing output; preserved)
# Daily Quant Report

- Data retrieved (UTC): 2026-12-25T14:48:58.642514+00:00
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
| JP | Financials | 6 |
| JP | Other | 14 |
| US | Financials | 4 |
| US | Other | 10 |
| US | Shipping | 6 |

## Research candidates

| Market | Mkt Rank | Ticker | Name | Theme | Raw score | Cross-mkt pct | Daily change |
|---|---:|---|---|---|---:|---:|---|
| JP | 1 | 575A.T | MAEZAWA Holdings CO.,LTD. | Other | 80.0 | 100.0 | unchanged |
| JP | 2 | 8622.T | Mito Securities Co.,Ltd. | Financials | 74.5 | 99.9 | unchanged |
| JP | 3 | 6196.T | Strike Group Co.,Ltd. | Other | 74.2 | 99.9 | unchanged |
| JP | 4 | 4595.T | MIZUHO MEDY CO.,LTD. | Other | 74.1 | 99.8 | unchanged |
| JP | 5 | 6750.T | ELECOM CO.,LTD. | Other | 73.8 | 99.8 | unchanged |
| JP | 6 | 8624.T | Ichiyoshi Securities Co.,Ltd. | Financials | 73.7 | 99.7 | unchanged |
| JP | 7 | 8704.T | TRADERS HOLDINGS CO.,LTD. | Other | 73.7 | 99.7 | unchanged |
| JP | 9 | 6927.T | Helios Techno Holding Co.,Ltd. | Other | 72.6 | 99.6 | unchanged |
| JP | 10 | 3252.T | JINUSHI Co.,Ltd. | Other | 72.4 | 99.5 | unchanged |
| JP | 11 | 8707.T | IwaiCosmo Holdings,Inc. | Other | 71.5 | 99.5 | unchanged |
| US | 1 | LTC | LTC Properties, Inc. Common Stock | Other | 84.0 | 100.0 | unchanged |
| US | 2 | DHT | DHT Holdings, Inc. | Shipping | 82.7 | 100.0 | unchanged |
| US | 3 | STNG | Scorpio Tankers Inc. Common Shares | Shipping | 82.6 | 99.9 | unchanged |
| US | 5 | CARE | Carter Bankshares, Inc. - Common Stock | Financials | 81.9 | 99.9 | unchanged |
| US | 7 | TRMD | TORM plc - Class A Common Stock | Other | 80.9 | 99.8 | unchanged |
| US | 9 | TEN | Tsakos Energy Navigation Ltd Common Shares | Other | 80.4 | 99.8 | unchanged |
| US | 10 | NHI | National Health Investors, Inc. Common Stock | Other | 80.2 | 99.7 | unchanged |
| US | 11 | CMBT | CMB.TECH NV Ordinary Shares | Other | 78.9 | 99.7 | unchanged |
| US | 12 | MCHB | Mechanics Bancorp - Class A Common Stock | Financials | 78.6 | 99.7 | unchanged |
| US | 13 | MRP | Millrose Properties, Inc. Class A Common Stock | Other | 78.6 | 99.6 | unchanged |

## Required manual checks before an order

1. Verify the current executable price with the broker.
2. Check the latest earnings release, guidance, and material disclosures.
3. Do not add a second name with the same economic driver without reducing another position.

## Earnings-calendar status

No official cross-market earnings-calendar source is connected. Earnings-date alerts are intentionally marked unavailable rather than guessed.


## Critical / high company events
- [CRITICAL] 8377 ほくほくフィナンシャルグループ | Thu, 24 Dec 2026 | mna | ほくほくフィナンシャルグループ[8377]：連結子会社による孫会社の吸収合併に関するお知らせ 2026年12月24日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞 | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiakFVX3lxTE5aeUN2aGRDYnZqSWZNNmgyNDZtdElSaHdOSkkyUXhjNUQwSVpvdGJFbWw5emVLd2JkTUtjTVhsNXJCTzBqSDRwWS1TdXlXbXoyVWdUN3Iwbm1sQjNUSHJQRFJVRXhldnpSUHc?oc=5
- [CRITICAL] 3635 コーエーテクモホールディングス | Tue, 15 Dec 2026 | financing | コーエーテクモホールディングス[3635]：ストック・オプション（第13回新株予約権）の発行内容確定に関するお知らせ 2026年12月15日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞 | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiakFVX3lxTFBLR09scUdJdVhzazl5UVFWbW9uVzdrMVNPQy1qNFlINjFwOFltOXdQNnhla2VwYXJhaUt3NjQwMl9pUkJjRGExLWVMd3dxeWZFSUVvVlhGUS1xVVAxRWxyMXRrZHIyUVJybGc?oc=5
- [CRITICAL] 8622 水戸証券 | Tue, 28 Apr 2026 | earnings | 水戸証券[8622]：2026年３月期決算短信〔日本基準〕(非連結) 2026年4月28日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞 | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiakFVX3lxTFB2UWpSZ2ZPQk5zd0k2Y0lfMzZuZUx3TTVLT2kxY000UElhaEc2MmViNEc2Zl9SZ2hIYVVHTmtfSTd3Uk9DVmdmM050WlJhcUFpVktoYjk2c1FSM3VmcWV5bklLQXg4OFFVX2c?oc=5
- [HIGH] CARE Carter Bankshares, Inc. - Common Stock | 2026-11-12 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1829576/000182957626000100/care-20261109.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-11-12 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426007622/p15153820_6-k.htm
- [HIGH] CMBT CMB.TECH NV Ordinary Shares | 2026-11-12 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1604481/000091957426007620/p15153826_6-k.htm
- [HIGH] HAFN Hafnia Limited Common Shares | 2026-11-12 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1815779/000114036126043212/ef20085414_6k.htm
- [HIGH] NHI National Health Investors, Inc. Common Stock | 2026-11-13 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/877860/000087786026000230/nhi-20261109.htm
- [HIGH] CNQ Canadian Natural Resources Limited Common Stock | 2026-11-16 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1017413/000101741326000054/a11162026advantageacqcover.htm
- [HIGH] CMBT CMB.TECH NV Ordinary Shares | 2026-11-17 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1604481/000091957426008175/p15156436_6-k.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-11-18 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426008184/p15157214_6-k.htm
- [HIGH] SBLK Star Bulk Carriers Corp. - Common Shares | 2026-11-18 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1386716/000095015726001277/form6-k.htm
- [HIGH] HAFN Hafnia Limited Common Shares | 2026-11-18 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1815779/000114036126044586/ef20085731_6k.htm
- [HIGH] TEN Tsakos Energy Navigation Ltd Common Shares | 2026-11-20 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1166663/000119312526470357/d138948d6k.htm
- [HIGH] TEN Tsakos Energy Navigation Ltd Common Shares | 2026-11-20 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1166663/000119312526470281/d140309d6k.htm
- [HIGH] MCHB Mechanics Bancorp - Class A Common Stock | 2026-11-20 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1518715/000151871526000076/hmst-20261119.htm
- [HIGH] FRO Frontline Plc Ordinary Shares | 2026-11-20 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/913290/000091957426008221/p15160196_6-k.htm
- [HIGH] SU Suncor Energy  Inc. Common Stock | 2026-11-23 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/311337/000110465926131149/tm2630499d1_6k.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-11-24 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426008240/p15165454_6-k.htm
- [HIGH] CMBT CMB.TECH NV Ordinary Shares | 2026-11-24 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1604481/000091957426008238/p15165084_6-k.htm
- [HIGH] HAFN Hafnia Limited Common Shares | 2026-11-25 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1815779/000114036126045564/ef20086574_6-k.htm
- [HIGH] SBLK Star Bulk Carriers Corp. - Common Shares | 2026-11-30 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1386716/000095015726001298/form6-k.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-12-01 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426008317/p15170042_6-k.htm
- [HIGH] STNG Scorpio Tankers Inc. Common Shares | 2026-12-02 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1483934/000162828026076750/stng6k-12022026.htm
- [HIGH] SU Suncor Energy  Inc. Common Stock | 2026-12-02 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/311337/000110465926133868/tm2627015d3_6k.htm
- [HIGH] DHT DHT Holdings, Inc. | 2026-12-08 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1331284/000095015726001330/form6k.htm
- [HIGH] FRO Frontline Plc Ordinary Shares | 2026-12-09 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/913290/000091957426008405/p15180599_6-k.htm
- [HIGH] HAFN Hafnia Limited Common Shares | 2026-12-09 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1815779/000114036126047440/ef20087356_6k.htm
- [HIGH] IMPP Imperial Petroleum Inc. - Common Shares | 2026-12-11 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1876581/000119312526493900/d201294d6k.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-12-16 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426008490/p15185288_6-k.htm
- [HIGH] HAFN Hafnia Limited Common Shares | 2026-12-16 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1815779/000114036126048276/ef20087829_6k.htm
- [HIGH] HAFN Hafnia Limited Common Shares | 2026-12-17 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1815779/000114036126048395/ef20087911_6k.htm
- [HIGH] TRMD TORM plc - Class A Common Stock | 2026-12-18 | filing | SEC 6-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/1655891/000091957426008512/p15187020_6-k.htm
- [HIGH] 8473 SBI Holdings,Inc. | 2026-12-21 | filing | 訂正発行登録書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZP90
- [HIGH] 5132 pluszero,Inc. | 2026-12-21 | filing | 臨時報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZP84
- [HIGH] 3563 FOOD & LIFE COMPANIES | 2026-12-21 | filing | 有価証券報告書－第12期(2025/10/01－2026/09/30) | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZP7S
- [HIGH] 3563 FOOD & LIFE COMPANIES | 2026-12-21 | filing | 確認書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZP7Z
- [HIGH] 3563 FOOD & LIFE COMPANIES | 2026-12-21 | filing | 内部統制報告書－第12期(2025/10/01－2026/09/30) | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZP80
- [HIGH] 8473 SBI Holdings,Inc. | 2026-12-21 | filing | 変更報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZOKM
- [HIGH] 6965 浜松ホトニクス | 2026-12-22 | filing | 臨時報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZPV3
- [HIGH] 6072 ERTH Group Co.,Ltd. | 2026-12-22 | filing | 訂正有価証券届出書（参照方式） | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZPU7
- [HIGH] MRP Millrose Properties, Inc. Class A Common Stock | 2026-12-22 | filing | SEC 8-K filing | SEC EDGAR (primary) | status=ok | https://www.sec.gov/Archives/edgar/data/2017206/000119312526506922/ck0002017206-20261222.htm
- [HIGH] 8766 東京海上ホールディングス | 2026-12-23 | filing | 臨時報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZQ2F
- [HIGH] 3563 FOOD & LIFE COMPANIES | 2026-12-23 | filing | 臨時報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZQ0G
- [HIGH] 3563 FOOD & LIFE COMPANIES | 2026-12-23 | filing | 臨時報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZQ8X
- [HIGH] 3563 FOOD & LIFE COMPANIES | 2026-12-23 | filing | 訂正発行登録書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZQ3R
- [HIGH] 6196 Strike Group Co.,Ltd. | 2026-12-24 | filing | 臨時報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZQKT
- [HIGH] 1967 YAMATO CORPORATION | 2026-12-24 | filing | 臨時報告書 | EDINET (primary) | status=ok | https://disclosure2.edinet-fsa.go.jp/WEEK0010.aspx?docID=S100ZQKN
- [HIGH] 8766 東京海上ホールディングス | Sun, 06 Dec 2026 | dividend | 5年前「東京海上ホールディングス株」を“130万円分”購入したら「評価額600万円」に！「株価は横ばいでも配当をもらえれば」のはずが、配当も“2.5倍”で「年14万5300円」…なぜ株価4～5倍に？「保険会社の特性」も確認（ファイナンシャルフィールド） - Yahoo!ニュース | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMif0FVX3lxTFBBbmVkblRmU3BKeHZzX0pPSm1qb0NiN0s4ZWlGSWtHMWgxdUhMYWVVekRXQXVuSjBPdEY0Yl9hWFNuM0huY2I2QnFPaUtWeHYwU2Z4QlYwdGcyVEFCbFYyYTRhZ293N2NRcGVjVjhJeFFETmE3QW5NV2RkU1RjZTQ?oc=5
- [HIGH] 3099 三越伊勢丹ホールディングス | Thu, 12 Nov 2026 | dividend | (株)三越伊勢丹ホールディングス【3099】：配当情報 - Yahoo!ファイナンス | Google News RSS (secondary) | status=unverified | https://news.google.com/rss/articles/CBMiXkFVX3lxTFBrUllPOGcyWnJkM2NJNDhVRzlNZXc3T1ZtZlphMHJBMTBmVjdhUWxNcExZb1BRWTM3M1hPWkpXMXBEaWpNT25BTTRRdHFWSTBkTU1HTDhVSGtsOUdxYnc?oc=5

## Mandatory AI rules
- Primary source > secondary news > model inference.
- A secondary RSS item is a detection signal, never sufficient evidence for a trade.
- If a material fact is missing/stale, write 判断不能 or データ未取得.
- Distinguish price date, event date, filing date, and fetched_at.
- Market Regime is context, not an automatic buy/sell signal.
- v1.3 screening score is candidate ranking, not a trade recommendation.
- Evaluate portfolio impact and alternatives including 何もしない before buy/sell.
- Do not infer the user's private positions from the public GitHub repository. Private portfolio data must be joined from the user's Drive/account data separately.