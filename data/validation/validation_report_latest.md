# Investment Quant Validation Report v2.1

Generated: 2026-12-04T16:01:01+00:00

This report evaluates recorded decisions ex post. It is diagnostic evidence, not a trading instruction.
Benchmark-relative metrics are preferred for judging signal quality; missing benchmark data is not imputed.

## Screening outcome by horizon

| Horizon | N | Avg return | Win rate | Benchmark N | Avg excess return | Outperform rate |
|---|---:|---:|---:|---:|---:|---:|
| 1w | 673 | -0.24% | 48.14% | 673 | -0.36% | 45.17% |
| 1m | 601 | -2.24% | 31.78% | 601 | -0.48% | 45.42% |
| 3m | 89 | -3.40% | 43.82% | 89 | 1.25% | 47.19% |

## Outcome by market regime

| Regime | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| CONSTRUCTIVE | 1m | 442 | -2.00% | 442 | -0.87% | 42.99% |
| CONSTRUCTIVE | 1w | 434 | 0.14% | 434 | -0.12% | 47.93% |
| CONSTRUCTIVE | 3m | 89 | -3.40% | 89 | 1.25% | 47.19% |
| DEFENSIVE | 1w | 64 | 0.67% | 64 | -0.60% | 37.50% |
| NEUTRAL | 1m | 149 | -2.98% | 149 | 0.65% | 51.01% |
| NEUTRAL | 1w | 170 | -1.69% | 170 | -1.00% | 40.00% |
| RISK_ON | 1m | 10 | -1.42% | 10 | -0.27% | 70.00% |
| RISK_ON | 1w | 5 | 4.42% | 5 | 3.45% | 80.00% |

## Outcome by recommended action

| Action | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| REVIEW | 1m | 571 | -2.28% | 571 | -0.41% | 45.18% |
| REVIEW | 1w | 661 | -0.32% | 661 | -0.40% | 44.18% |
| REVIEW | 3m | 71 | -1.72% | 71 | 2.85% | 46.48% |
| WAIT_DATA_QUALITY | 1m | 30 | -1.31% | 30 | -1.81% | 50.00% |
| WAIT_DATA_QUALITY | 1w | 12 | 4.05% | 12 | 1.98% | 100.00% |
| WAIT_DATA_QUALITY | 3m | 18 | -10.02% | 18 | -5.03% | 50.00% |

## Interpretation guardrails

- Japanese equities use 1306.T as the TOPIX-linked benchmark proxy; explicit US markets use SPY.
- Unknown markets are left without benchmark attribution rather than guessed.
- Do not change factor weights automatically from small samples.
- Separate model error from data-quality failure and regime misclassification.
- Promote a model change only after an explicit human review and version bump.
- Human brokerage actions remain private and are joined by decision_id outside the public repository.
