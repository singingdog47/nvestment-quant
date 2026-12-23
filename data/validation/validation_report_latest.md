# Investment Quant Validation Report v2.1

Generated: 2026-12-23T14:57:03+00:00

This report evaluates recorded decisions ex post. It is diagnostic evidence, not a trading instruction.
Benchmark-relative metrics are preferred for judging signal quality; missing benchmark data is not imputed.

## Screening outcome by horizon

| Horizon | N | Avg return | Win rate | Benchmark N | Avg excess return | Outperform rate |
|---|---:|---:|---:|---:|---:|---:|
| 1w | 755 | -0.10% | 49.01% | 737 | -0.19% | 46.95% |
| 1m | 648 | -2.27% | 32.56% | 648 | -0.61% | 44.75% |
| 3m | 185 | -4.35% | 34.59% | 176 | 0.66% | 47.16% |

## Outcome by market regime

| Regime | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| CONSTRUCTIVE | 1m | 442 | -2.00% | 442 | -0.87% | 42.99% |
| CONSTRUCTIVE | 1w | 434 | 0.14% | 434 | -0.12% | 47.93% |
| CONSTRUCTIVE | 3m | 173 | -4.12% | 168 | 0.79% | 48.21% |
| DEFENSIVE | 1m | 39 | -3.01% | 39 | -2.71% | 35.90% |
| DEFENSIVE | 1w | 92 | 1.47% | 92 | -0.14% | 42.39% |
| NEUTRAL | 1m | 157 | -2.89% | 157 | 0.64% | 50.32% |
| NEUTRAL | 1w | 224 | -1.31% | 206 | -0.45% | 46.12% |
| NEUTRAL | 3m | 12 | -7.59% | 8 | -1.96% | 25.00% |
| RISK_ON | 1m | 10 | -1.42% | 10 | -0.27% | 70.00% |
| RISK_ON | 1w | 5 | 4.42% | 5 | 3.45% | 80.00% |

## Outcome by recommended action

| Action | Horizon | N | Avg return | Benchmark N | Avg excess | Outperform |
|---|---|---:|---:|---:|---:|---:|
| REVIEW | 1m | 618 | -2.32% | 618 | -0.55% | 44.50% |
| REVIEW | 1w | 743 | -0.17% | 725 | -0.23% | 46.07% |
| REVIEW | 3m | 167 | -3.73% | 158 | 1.31% | 46.84% |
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
