# Live diagnostics (2026-12-05T16:51:34Z)

- **ml**: 865 settled, calibration error 0.067, log loss 0.6136 (market 0.5952), Brier drift +0.0095
- **spread**: 948 settled, calibration error 0.069, log loss 0.7019 (market 0.6928), Brier drift -0.0093
- **total**: 951 settled, calibration error 0.081, log loss 0.7058 (market 0.6922), Brier drift +0.0129
- **prop**: 94895 settled, calibration error 0.028, log loss 0.4885 (market 0.6750), Brier drift +0.0377

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.038 between halves

## Probation
- ml: calibration error 0.067
- spread: calibration error 0.069
- total: calibration error 0.081
