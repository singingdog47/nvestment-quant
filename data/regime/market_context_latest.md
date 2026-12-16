# Market Regime v1.5

- Label: **DEFENSIVE**
- Score: **35.07**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: THIN_LIQUIDITY

## Components
- trend: 1.1273010167227566
- stress: 68.52000040054321
- participation: 32.56811594202899
- liquidity: 32.239239966626684
- positioning: 62.495955222488874

## SQ execution overlay
- Active: **False**
- Next major SQ: **2027-03-12**
- Days to SQ: **85**
- Execution caution: **0.0/15.0**
- Confidence: **0.4**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 24.059999465942383,
  "hy_oas": 3.91,
  "ig_oas": 1.03,
  "treasury_volatility_proxy": 84.754,
  "treasury_volatility_percentile_rank": 0.746,
  "treasury_volatility_stress_score": 44.05,
  "treasury_volatility_as_of_date": "2026-12-15",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9510,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-16T17:58:51.415663+00:00",
  "nfci": -0.433,
  "volume_ratio20_mean": 0.4802059991656671,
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
  "jpx_official_turnover_date": "2026-12-16",
  "jpx_official_turnover_million_jpy": 8548703.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.