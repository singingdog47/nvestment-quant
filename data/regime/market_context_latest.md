# Market Regime v1.5

- Label: **DEFENSIVE**
- Score: **39.95**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: TREASURY_VOLATILITY_SHOCK

## Components
- trend: 7.0099613207001985
- stress: 65.22750034332276
- participation: 37.09154113557358
- liquidity: 50.87176969816769
- positioning: 64.95997720333634

## SQ execution overlay
- Active: **True**
- Next major SQ: **2026-12-11**
- Days to SQ: **0**
- Execution caution: **3.75/15.0**
- Confidence: **0.25**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **MILD_CAUTION**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 26.229999542236328,
  "hy_oas": 3.65,
  "ig_oas": 0.95,
  "treasury_volatility_proxy": 96.592,
  "treasury_volatility_percentile_rank": 0.9206,
  "treasury_volatility_stress_score": 30.95,
  "treasury_volatility_as_of_date": "2026-12-10",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9514,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-11T00:14:38.496655+00:00",
  "nfci": -0.422,
  "volume_ratio20_mean": 0.9479442424541923,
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
  "jpx_official_turnover_date": "2026-12-10",
  "jpx_official_turnover_million_jpy": 8205165.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.