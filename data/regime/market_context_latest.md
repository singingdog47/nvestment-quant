# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **46.81**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: none

## Components
- trend: 24.048686243012035
- stress: 68.3500006866455
- participation: 37.095558390351385
- liquidity: 58.39796130142137
- positioning: 63.262354574592344

## SQ execution overlay
- Active: **False**
- Next major SQ: **2027-03-12**
- Days to SQ: **84**
- Execution caution: **0.0/15.0**
- Confidence: **0.4**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 20.709999084472656,
  "hy_oas": 3.89,
  "ig_oas": 1.03,
  "treasury_volatility_proxy": 94.247,
  "treasury_volatility_percentile_rank": 0.8929,
  "treasury_volatility_stress_score": 33.04,
  "treasury_volatility_as_of_date": "2026-12-17",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9504,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-18T13:56:04.615663+00:00",
  "nfci": -0.433,
  "volume_ratio20_mean": 1.1341740325355343,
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
  "jpx_official_turnover_date": "2026-12-18",
  "jpx_official_turnover_million_jpy": 10731566.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.