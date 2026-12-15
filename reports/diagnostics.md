# Live diagnostics (2026-12-15T07:10:44Z)

- **ml**: 958 settled, calibration error 0.054, log loss 0.6218 (market 0.6020), Brier drift +0.0266
- **spread**: 1048 settled, calibration error 0.081, log loss 0.7060 (market 0.6926), Brier drift +0.0019
- **total**: 1069 settled, calibration error 0.083, log loss 0.7088 (market 0.6925), Brier drift +0.0123
- **prop**: 100135 settled, calibration error 0.030, log loss 0.4996 (market 0.6750), Brier drift +0.0448

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.027 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.012 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.045 between halves

## Probation
- spread: calibration error 0.081
- total: calibration error 0.083
