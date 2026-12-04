# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **45.38**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: THIN_LIQUIDITY, TREASURY_VOLATILITY_SHOCK

## Components
- trend: 31.2743154712607
- stress: 68.96249988555908
- participation: 38.467106787120684
- liquidity: 28.47870573152067
- positioning: 67.90888122832621

## SQ execution overlay
- Active: **True**
- Next major SQ: **2026-12-11**
- Days to SQ: **6**
- Execution caution: **0.54/15.0**
- Confidence: **0.25**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 20.59000015258789,
  "hy_oas": 3.48,
  "ig_oas": 0.93,
  "treasury_volatility_proxy": 107.467,
  "treasury_volatility_percentile_rank": 0.9881,
  "treasury_volatility_stress_score": 25.89,
  "treasury_volatility_as_of_date": "2026-12-03",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9517,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-04T15:59:24.959816+00:00",
  "nfci": -0.407,
  "volume_ratio20_mean": 0.39074264328801667,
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
  "jpx_official_turnover_date": "2026-12-04",
  "jpx_official_turnover_million_jpy": 11697427.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.