# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **43.38**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: THIN_LIQUIDITY, TREASURY_VOLATILITY_SHOCK

## Components
- trend: 23.438744915243362
- stress: 68.0574993133545
- participation: 40.48267470158767
- liquidity: 31.599225316731197
- positioning: 64.95997720333634

## SQ execution overlay
- Active: **True**
- Next major SQ: **2026-12-11**
- Days to SQ: **2**
- Execution caution: **2.68/15.0**
- Confidence: **0.25**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 21.540000915527344,
  "hy_oas": 3.63,
  "ig_oas": 0.96,
  "treasury_volatility_proxy": 103.74,
  "treasury_volatility_percentile_rank": 0.9563,
  "treasury_volatility_stress_score": 28.27,
  "treasury_volatility_as_of_date": "2026-12-07",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9514,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-08T19:33:21.776763+00:00",
  "nfci": -0.407,
  "volume_ratio20_mean": 0.4687556329182799,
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
  "jpx_official_turnover_date": "2026-12-08",
  "jpx_official_turnover_million_jpy": 8365336.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.