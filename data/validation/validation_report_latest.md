# Investment Quant Validation Report v2.1

Generated: 2026-12-25T14:50:09+00:00

This report evaluates recorded decisions ex post. It is diagnostic evidence, not a trading instruction.
Benchmark-relative metrics are preferred for judging signal quality; missing benchmark data is not imputed.

## Screening outcome by horizon

| Horizon | N | Avg return | Win rate | Benchmark N | Avg excess return | Outperform rate |
|---|---:|---:|---:|---:|---:|---:|
| 1w | 781 | 0.02% | 50.06% | 763 | -0.15% | 47.05% |
| 1m | 663 | -2.11% | 33.79% | 663 | -0.57% | 45.10% |
| 3m | 199 | -4.36% | 34.67% | 190 | 0.58% | 47.37% |

## Outcome by market regime

| Regime | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| CONSTRUCTIVE | 1m | 442 | -2.00% | 442 | -0.87% | 42.99% |
| CONSTRUCTIVE | 1w | 434 | 0.14% | 434 | -0.12% | 47.93% |
| CONSTRUCTIVE | 3m | 182 | -4.10% | 177 | 0.76% | 48.59% |
| DEFENSIVE | 1m | 54 | -0.89% | 54 | -1.75% | 42.59% |
| DEFENSIVE | 1w | 118 | 1.95% | 118 | 0.09% | 44.07% |
| NEUTRAL | 1m | 157 | -2.89% | 157 | 0.64% | 50.32% |
| NEUTRAL | 1w | 224 | -1.31% | 206 | -0.45% | 46.12% |
| NEUTRAL | 3m | 12 | -7.59% | 8 | -1.96% | 25.00% |
| RISK_ON | 1m | 10 | -1.42% | 10 | -0.27% | 70.00% |
| RISK_ON | 1w | 5 | 4.42% | 5 | 3.45% | 80.00% |
| RISK_ON | 3m | 5 | -5.97% | 5 | -2.00% | 40.00% |

## Outcome by recommended action

| Action | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| REVIEW | 1m | 633 | -2.15% | 633 | -0.52% | 44.87% |
| REVIEW | 1w | 769 | -0.04% | 751 | -0.19% | 46.21% |
| REVIEW | 3m | 181 | -3.79% | 172 | 1.16% | 47.09% |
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
