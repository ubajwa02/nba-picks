# Live diagnostics (2026-12-29T12:58:43Z)

- **ml**: 1183 settled, calibration error 0.059, log loss 0.6237 (market 0.6081), Brier drift +0.0301
- **spread**: 1286 settled, calibration error 0.078, log loss 0.7047 (market 0.6927), Brier drift +0.0043
- **total**: 1340 settled, calibration error 0.083, log loss 0.7095 (market 0.6926), Brier drift +0.0162
- **prop**: 113299 settled, calibration error 0.034, log loss 0.5239 (market 0.6750), Brier drift +0.0659

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.030 between halves
- overconfident (spread): 67% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.016 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.066 between halves

## Probation
- spread: calibration error 0.078
- total: calibration error 0.083
