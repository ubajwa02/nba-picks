# Live diagnostics (2026-12-05T04:56:23Z)

- **ml**: 863 settled, calibration error 0.067, log loss 0.6142 (market 0.5960), Brier drift +0.0098
- **spread**: 946 settled, calibration error 0.070, log loss 0.7020 (market 0.6928), Brier drift -0.0099
- **total**: 949 settled, calibration error 0.080, log loss 0.7058 (market 0.6922), Brier drift +0.0132
- **prop**: 94737 settled, calibration error 0.028, log loss 0.4880 (market 0.6750), Brier drift +0.0374

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.037 between halves

## Probation
- ml: calibration error 0.067
- spread: calibration error 0.070
- total: calibration error 0.080
