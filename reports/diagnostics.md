# Live diagnostics (2026-12-22T14:48:25Z)

- **ml**: 1079 settled, calibration error 0.062, log loss 0.6226 (market 0.6046), Brier drift +0.0254
- **spread**: 1183 settled, calibration error 0.079, log loss 0.7043 (market 0.6928), Brier drift -0.0056
- **total**: 1224 settled, calibration error 0.086, log loss 0.7107 (market 0.6926), Brier drift +0.0182
- **prop**: 107661 settled, calibration error 0.033, log loss 0.5145 (market 0.6750), Brier drift +0.0586

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.025 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.018 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.059 between halves

## Probation
- ml: calibration error 0.062
- spread: calibration error 0.079
- total: calibration error 0.086
