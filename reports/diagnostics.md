# Live diagnostics (2026-12-02T04:37:36Z)

- **ml**: 825 settled, calibration error 0.071, log loss 0.6123 (market 0.5932), Brier drift +0.0040
- **spread**: 908 settled, calibration error 0.063, log loss 0.7019 (market 0.6930), Brier drift -0.0109
- **total**: 908 settled, calibration error 0.083, log loss 0.7071 (market 0.6921), Brier drift +0.0146
- **prop**: 92884 settled, calibration error 0.027, log loss 0.4833 (market 0.6750), Brier drift +0.0332

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.015 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.033 between halves

## Probation
- ml: calibration error 0.071
- spread: calibration error 0.063
- total: calibration error 0.083
