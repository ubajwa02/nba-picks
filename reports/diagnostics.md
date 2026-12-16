# Live diagnostics (2026-12-16T15:36:21Z)

- **ml**: 963 settled, calibration error 0.053, log loss 0.6206 (market 0.6010), Brier drift +0.0253
- **spread**: 1053 settled, calibration error 0.082, log loss 0.7067 (market 0.6926), Brier drift +0.0013
- **total**: 1076 settled, calibration error 0.083, log loss 0.7092 (market 0.6925), Brier drift +0.0140
- **prop**: 100482 settled, calibration error 0.030, log loss 0.5003 (market 0.6750), Brier drift +0.0452

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.025 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.045 between halves

## Probation
- spread: calibration error 0.082
- total: calibration error 0.083
