# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **53.99**
- Confidence: **0.938**
- Actionable: **True**
- Data status: **ok**
- Flags: none

## Components
- trend: 40.14258487467066
- stress: 85.33333424886068
- participation: 38.8303416328894
- liquidity: 40.376423955806494
- positioning: 67.90888122832621

## SQ execution overlay
- Active: **False**
- Next major SQ: **2026-12-11**
- Days to SQ: **7**
- Execution caution: **0.0/15.0**
- Confidence: **0.4**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 18.459999084472656,
  "hy_oas": 3.48,
  "ig_oas": 0.94,
  "treasury_volatility_proxy": 102.281,
  "treasury_volatility_percentile_rank": 0.9722,
  "treasury_volatility_stress_score": null,
  "treasury_volatility_as_of_date": "2026-11-30",
  "treasury_volatility_status": "stale",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9519,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-03T09:05:12.052534+00:00",
  "nfci": -0.407,
  "volume_ratio20_mean": 0.6881855988951624,
  "positioning_sources": {
    "jpx_raw_healthy": 4,
    "cftc_normalized_values": 22
  },
  "component_coverage": {
    "trend": 1.0,
    "stress": 0.75,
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
  "base_weighted_coverage": 0.938,
  "confidence_method": "weighted subcomponent coverage x critical FRED context multiplier",
  "jpx_official_turnover_date": "2026-12-03",
  "jpx_official_turnover_million_jpy": 9295052.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.