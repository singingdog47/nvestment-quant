# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **44.46**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: TREASURY_VOLATILITY_SHOCK

## Components
- trend: 16.214937304826876
- stress: 68.02249988555909
- participation: 36.036479444122755
- liquidity: 57.26589273602025
- positioning: 67.90888122832621

## SQ execution overlay
- Active: **False**
- Next major SQ: **2026-12-11**
- Days to SQ: **10**
- Execution caution: **0.0/15.0**
- Confidence: **0.4**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 20.84000015258789,
  "hy_oas": 3.68,
  "ig_oas": 0.97,
  "treasury_volatility_proxy": 102.281,
  "treasury_volatility_percentile_rank": 0.9722,
  "treasury_volatility_stress_score": 27.08,
  "treasury_volatility_as_of_date": "2026-11-30",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9521,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-11-30T20:16:41.751569+00:00",
  "nfci": -0.444,
  "volume_ratio20_mean": 1.1039473184005062,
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
  "jpx_official_turnover_date": "2026-12-01",
  "jpx_official_turnover_million_jpy": 8869909.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.