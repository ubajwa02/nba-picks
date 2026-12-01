# Live diagnostics (2026-12-01T04:31:30Z)

- **ml**: 810 settled, calibration error 0.073, log loss 0.6082 (market 0.5899), Brier drift -0.0044
- **spread**: 894 settled, calibration error 0.061, log loss 0.7002 (market 0.6930), Brier drift -0.0113
- **total**: 894 settled, calibration error 0.080, log loss 0.7071 (market 0.6921), Brier drift +0.0148
- **prop**: 92203 settled, calibration error 0.026, log loss 0.4816 (market 0.6750), Brier drift +0.0316

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.015 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.032 between halves

## Probation
- ml: calibration error 0.073
- spread: calibration error 0.061
- total: calibration error 0.080
