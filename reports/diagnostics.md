# Live diagnostics (2026-12-21T18:13:09Z)

- **ml**: 1066 settled, calibration error 0.061, log loss 0.6227 (market 0.6047), Brier drift +0.0255
- **spread**: 1168 settled, calibration error 0.084, log loss 0.7040 (market 0.6929), Brier drift -0.0076
- **total**: 1204 settled, calibration error 0.088, log loss 0.7114 (market 0.6925), Brier drift +0.0184
- **prop**: 106647 settled, calibration error 0.033, log loss 0.5127 (market 0.6750), Brier drift +0.0573

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.026 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.018 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.057 between halves

## Probation
- ml: calibration error 0.061
- spread: calibration error 0.084
- total: calibration error 0.088
