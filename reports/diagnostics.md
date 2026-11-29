# Live diagnostics (2026-11-29T05:05:23Z)

- **ml**: 791 settled, calibration error 0.072, log loss 0.6061 (market 0.5884), Brier drift -0.0059
- **spread**: 874 settled, calibration error 0.060, log loss 0.6989 (market 0.6930), Brier drift -0.0108
- **total**: 876 settled, calibration error 0.072, log loss 0.7046 (market 0.6921), Brier drift +0.0133
- **prop**: 91104 settled, calibration error 0.026, log loss 0.4788 (market 0.6750), Brier drift +0.0296

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.030 between halves

## Probation
- ml: calibration error 0.072
- spread: calibration error 0.060
- total: calibration error 0.072
