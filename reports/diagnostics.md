# Live diagnostics (2026-12-26T13:57:53Z)

- **ml**: 1131 settled, calibration error 0.064, log loss 0.6260 (market 0.6067), Brier drift +0.0261
- **spread**: 1233 settled, calibration error 0.082, log loss 0.7063 (market 0.6928), Brier drift +0.0040
- **total**: 1281 settled, calibration error 0.085, log loss 0.7100 (market 0.6926), Brier drift +0.0172
- **prop**: 110633 settled, calibration error 0.034, log loss 0.5198 (market 0.6750), Brier drift +0.0621

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.026 between halves
- overconfident (spread): 75% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.017 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.062 between halves

## Probation
- ml: calibration error 0.064
- spread: calibration error 0.082
- total: calibration error 0.085
