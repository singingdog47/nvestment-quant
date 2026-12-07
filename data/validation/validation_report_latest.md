# Investment Quant Validation Report v2.1

Generated: 2026-12-07T20:49:50+00:00

This report evaluates recorded decisions ex post. It is diagnostic evidence, not a trading instruction.
Benchmark-relative metrics are preferred for judging signal quality; missing benchmark data is not imputed.

## Screening outcome by horizon

| Horizon | N | Avg return | Win rate | Benchmark N | Avg excess return | Outperform rate |
|---|---:|---:|---:|---:|---:|---:|
| 1w | 678 | -0.24% | 48.08% | 678 | -0.35% | 45.28% |
| 1m | 613 | -2.23% | 31.81% | 613 | -0.47% | 45.35% |
| 3m | 94 | -3.12% | 43.62% | 94 | 1.59% | 47.87% |

## Outcome by market regime

| Regime | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| CONSTRUCTIVE | 1m | 442 | -2.00% | 442 | -0.87% | 42.99% |
| CONSTRUCTIVE | 1w | 434 | 0.14% | 434 | -0.12% | 47.93% |
| CONSTRUCTIVE | 3m | 94 | -3.12% | 94 | 1.59% | 47.87% |
| DEFENSIVE | 1m | 4 | -3.83% | 4 | 0.41% | 50.00% |
| DEFENSIVE | 1w | 69 | 0.58% | 69 | -0.48% | 39.13% |
| NEUTRAL | 1m | 157 | -2.89% | 157 | 0.64% | 50.32% |
| NEUTRAL | 1w | 170 | -1.69% | 170 | -1.00% | 40.00% |
| RISK_ON | 1m | 10 | -1.42% | 10 | -0.27% | 70.00% |
| RISK_ON | 1w | 5 | 4.42% | 5 | 3.45% | 80.00% |

## Outcome by recommended action

| Action | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| REVIEW | 1m | 583 | -2.28% | 583 | -0.40% | 45.11% |
| REVIEW | 1w | 666 | -0.32% | 666 | -0.39% | 44.29% |
| REVIEW | 3m | 76 | -1.48% | 76 | 3.16% | 47.37% |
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
