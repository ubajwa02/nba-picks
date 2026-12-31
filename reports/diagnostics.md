# Live diagnostics (2026-12-31T15:04:24Z)

- **ml**: 1216 settled, calibration error 0.053, log loss 0.6222 (market 0.6056), Brier drift +0.0221
- **spread**: 1317 settled, calibration error 0.082, log loss 0.7060 (market 0.6926), Brier drift +0.0038
- **total**: 1375 settled, calibration error 0.084, log loss 0.7102 (market 0.6926), Brier drift +0.0165
- **prop**: 115087 settled, calibration error 0.035, log loss 0.5270 (market 0.6750), Brier drift +0.0686

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.022 between halves
- overconfident (spread): 67% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.017 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.069 between halves

## Probation
- spread: calibration error 0.082
- total: calibration error 0.084
