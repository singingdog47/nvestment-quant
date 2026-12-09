# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **42.25**
- Confidence: **0.873**
- Actionable: **True**
- Data status: **ok**
- Flags: TREASURY_VOLATILITY_SHOCK

## Components
- trend: 14.011285824854046
- stress: 68.48750034332275
- participation: 40.16740037071362
- liquidity: 42.63240506772969
- positioning: 64.95997720333634

## SQ execution overlay
- Active: **True**
- Next major SQ: **2026-12-11**
- Days to SQ: **1**
- Execution caution: **3.21/15.0**
- Confidence: **0.25**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **MILD_CAUTION**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 20.729999542236328,
  "hy_oas": 3.6,
  "ig_oas": 0.95,
  "treasury_volatility_proxy": 106.951,
  "treasury_volatility_percentile_rank": 0.9762,
  "treasury_volatility_stress_score": 26.79,
  "treasury_volatility_as_of_date": "2026-12-09",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9515,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-09T22:29:23.285529+00:00",
  "nfci": null,
  "volume_ratio20_mean": 0.8526481013545938,
  "positioning_sources": {
    "jpx_raw_healthy": 4,
    "cftc_normalized_values": 22
  },
  "component_coverage": {
    "trend": 1.0,
    "stress": 1.0,
    "participation": 1.0,
    "liquidity": 0.8,
    "positioning": 1.0
  },
  "critical_context_coverage": {
    "fred_credit_financial_conditions": 0.667,
    "available": 2,
    "expected": 3,
    "multiplier": 0.9
  },
  "base_weighted_coverage": 0.97,
  "confidence_method": "weighted subcomponent coverage x critical FRED context multiplier",
  "jpx_official_turnover_date": "2026-12-09",
  "jpx_official_turnover_million_jpy": 7391787.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.