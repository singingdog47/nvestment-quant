# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **49.16**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: TREASURY_VOLATILITY_SHOCK

## Components
- trend: 34.777314589450995
- stress: 68.9425
- participation: 38.8303416328894
- liquidity: 46.213522739424754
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
  "vix": 20.5,
  "hy_oas": 3.48,
  "ig_oas": 0.94,
  "treasury_volatility_proxy": 107.467,
  "treasury_volatility_percentile_rank": 0.9881,
  "treasury_volatility_stress_score": 25.89,
  "treasury_volatility_as_of_date": "2026-12-03",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9519,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-03T09:05:12.052534+00:00",
  "nfci": -0.407,
  "volume_ratio20_mean": 0.8341130684856187,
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