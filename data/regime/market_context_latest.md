# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **45.73**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: TREASURY_VOLATILITY_SHOCK

## Components
- trend: 19.06397186863456
- stress: 67.93250051498413
- participation: 40.16740037071362
- liquidity: 56.66692239899462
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
  "vix": 21.469999313354492,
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
  "nfci": -0.422,
  "volume_ratio20_mean": 1.0928230599748656,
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