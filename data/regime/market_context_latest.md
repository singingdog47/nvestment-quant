# Market Regime v1.5

- Label: **NEUTRAL**
- Score: **56.26**
- Confidence: **1.0**
- Actionable: **True**
- Data status: **ok**
- Flags: THIN_LIQUIDITY

## Components
- trend: 58.49509933362043
- stress: 79.77750022888183
- participation: 44.72264129047232
- liquidity: 25.880670935320005
- positioning: 59.422081278935224

## SQ execution overlay
- Active: **False**
- Next major SQ: **2027-03-12**
- Days to SQ: **74**
- Execution caution: **0.0/15.0**
- Confidence: **0.4**
- Data status: **partial**
- Directional bias: **UNDETERMINED**
- Execution stance: **NORMAL**
- Rule: SQ changes execution timing only; it does not change the security ranking or investment thesis.

## Evidence
{
  "trend_series": 4,
  "vix": 14.819999694824219,
  "hy_oas": 3.55,
  "ig_oas": 0.96,
  "treasury_volatility_proxy": 79.29,
  "treasury_volatility_percentile_rank": 0.6151,
  "treasury_volatility_stress_score": 53.87,
  "treasury_volatility_as_of_date": "2026-12-24",
  "treasury_volatility_status": "ok",
  "treasury_volatility_is_ice_move": false,
  "breadth_n": 9498,
  "breadth_status": "ok",
  "breadth_source_as_of_utc": "2026-12-25T14:48:58.642514+00:00",
  "nfci": -0.438,
  "volume_ratio20_mean": 0.32036677338300024,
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
  "jpx_official_turnover_date": "2026-12-25",
  "jpx_official_turnover_million_jpy": 4819125.0,
  "jpx_official_turnover_status": "ok"
}

Regime is context, not an automatic trade signal.