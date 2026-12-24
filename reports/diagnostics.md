# Live diagnostics (2026-12-24T19:28:58Z)

- **ml**: 1123 settled, calibration error 0.064, log loss 0.6250 (market 0.6059), Brier drift +0.0235
- **spread**: 1225 settled, calibration error 0.081, log loss 0.7058 (market 0.6928), Brier drift +0.0017
- **total**: 1275 settled, calibration error 0.088, log loss 0.7107 (market 0.6926), Brier drift +0.0176
- **prop**: 110200 settled, calibration error 0.034, log loss 0.5191 (market 0.6750), Brier drift +0.0612

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.024 between halves
- overconfident (spread): 75% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.018 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.061 between halves

## Probation
- ml: calibration error 0.064
- spread: calibration error 0.081
- total: calibration error 0.088
