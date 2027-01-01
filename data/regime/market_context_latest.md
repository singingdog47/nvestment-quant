# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **53.41**
- Confidence: **0.838**
- Actionable: **True**
- Data status: **ok**
- Flags: none

## Components
- trend: 38.61951106423939
- stress: 85.49666613260905
- participation: 41.55825299105587
- liquidity: 45.341426508015196
- positioning: None

## SQ execution overlay
- Active: **False**
- Next major SQ: **2027-03-12**
- Days to SQ: **70**
- Execution caution: **0.0/15.0**
- Confidence: **0.4**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 17.690000534057617,
  "hy_oas": 3.56,
  "ig_oas": 0.96,
  "treasury_volatility_proxy": 61.237,
  "treasury_volatility_percentile_rank": 0.1905,
  "treasury_volatility_stress_score": null,
  "treasury_volatility_as_of_date": "2026-12-30",
  "treasury_volatility_status": "stale",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9493,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-31T15:19:28.877351+00:00",
  "nfci": -0.458,
  "volume_ratio20_mean": 0.8033856627003798,
  "positioning_sources": {
    "jpx_raw_healthy": 4,
    "cftc_normalized_values": 0
  },
  "component_coverage": {
    "trend": 1.0,
    "stress": 0.75,
    "participation": 1.0,
    "liquidity": 1.0,
    "positioning": 0.0
  },
  "critical_context_coverage": {
    "fred_credit_financial_conditions": 1.0,
    "available": 3,
    "expected": 3,
    "multiplier": 1.0
  },
  "base_weighted_coverage": 0.838,
  "confidence_method": "weighted subcomponent coverage x critical FRED context multiplier",
  "jpx_official_turnover_date": "2026-12-30",
  "jpx_official_turnover_million_jpy": 6670083.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.