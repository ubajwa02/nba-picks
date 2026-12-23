# Live diagnostics (2026-12-23T11:47:14Z)

- **ml**: 1086 settled, calibration error 0.063, log loss 0.6236 (market 0.6048), Brier drift +0.0228
- **spread**: 1191 settled, calibration error 0.081, log loss 0.7052 (market 0.6929), Brier drift -0.0038
- **total**: 1233 settled, calibration error 0.085, log loss 0.7102 (market 0.6926), Brier drift +0.0177
- **prop**: 108150 settled, calibration error 0.033, log loss 0.5153 (market 0.6750), Brier drift +0.0594

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.023 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.018 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.059 between halves

## Probation
- ml: calibration error 0.063
- spread: calibration error 0.081
- total: calibration error 0.085
