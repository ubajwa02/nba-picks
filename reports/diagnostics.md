# Live diagnostics (2026-12-13T10:23:55Z)

- **ml**: 934 settled, calibration error 0.053, log loss 0.6212 (market 0.6018), Brier drift +0.0220
- **spread**: 1023 settled, calibration error 0.077, log loss 0.7049 (market 0.6926), Brier drift +0.0007
- **total**: 1044 settled, calibration error 0.087, log loss 0.7099 (market 0.6924), Brier drift +0.0136
- **prop**: 98963 settled, calibration error 0.030, log loss 0.4973 (market 0.6750), Brier drift +0.0438

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.022 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.044 between halves

## Probation
- spread: calibration error 0.077
- total: calibration error 0.087
