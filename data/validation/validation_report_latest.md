# Investment Quant Validation Report v2.1

Generated: 2026-12-12T00:34:30+00:00

This report evaluates recorded decisions ex post. It is diagnostic evidence, not a trading instruction.
Benchmark-relative metrics are preferred for judging signal quality; missing benchmark data is not imputed.

## Screening outcome by horizon

| Horizon | N | Avg return | Win rate | Benchmark N | Avg excess return | Outperform rate |
|---|---:|---:|---:|---:|---:|---:|
| 1w | 709 | -0.18% | 48.80% | 691 | -0.26% | 46.02% |
| 1m | 613 | -2.23% | 31.81% | 613 | -0.47% | 45.35% |
| 3m | 123 | -3.17% | 40.65% | 114 | 1.63% | 49.12% |

## Outcome by market regime

| Regime | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| CONSTRUCTIVE | 1m | 442 | -2.00% | 442 | -0.87% | 42.99% |
| CONSTRUCTIVE | 1w | 434 | 0.14% | 434 | -0.12% | 47.93% |
| CONSTRUCTIVE | 3m | 119 | -3.11% | 114 | 1.63% | 49.12% |
| DEFENSIVE | 1m | 4 | -3.83% | 4 | 0.41% | 50.00% |
| DEFENSIVE | 1w | 74 | 0.51% | 74 | -0.33% | 40.54% |
| NEUTRAL | 1m | 157 | -2.89% | 157 | 0.64% | 50.32% |
| NEUTRAL | 1w | 196 | -1.24% | 178 | -0.67% | 42.70% |
| NEUTRAL | 3m | 4 | -4.88% | 0 | n/a | n/a |
| RISK_ON | 1m | 10 | -1.42% | 10 | -0.27% | 70.00% |
| RISK_ON | 1w | 5 | 4.42% | 5 | 3.45% | 80.00% |

## Outcome by recommended action

| Action | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| REVIEW | 1m | 583 | -2.28% | 583 | -0.40% | 45.11% |
| REVIEW | 1w | 697 | -0.25% | 679 | -0.30% | 45.07% |
| REVIEW | 3m | 105 | -2.00% | 96 | 2.88% | 48.96% |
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
