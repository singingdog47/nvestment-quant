# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **48.47**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: THIN_LIQUIDITY

## Components
- trend: 35.908132553687864
- stress: 75.75249965667724
- participation: 42.10755308040376
- liquidity: 26.141588389202603
- positioning: 64.15222772573635

## SQ execution overlay
- Active: **False**
- Next major SQ: **2027-03-12**
- Days to SQ: **79**
- Execution caution: **0.0/15.0**
- Confidence: **0.4**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 17.520000457763672,
  "hy_oas": 3.65,
  "ig_oas": 0.97,
  "treasury_volatility_proxy": 82.613,
  "treasury_volatility_percentile_rank": 0.6984,
  "treasury_volatility_stress_score": 47.62,
  "treasury_volatility_as_of_date": "2026-12-21",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9501,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-22T15:01:36.316342+00:00",
  "nfci": -0.433,
  "volume_ratio20_mean": 0.32776470973006505,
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
  "jpx_official_turnover_date": "2026-12-22",
  "jpx_official_turnover_million_jpy": 7660526.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.