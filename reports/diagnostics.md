# Live diagnostics (2026-12-09T14:17:02Z)

- **ml**: 893 settled, calibration error 0.060, log loss 0.6155 (market 0.5946), Brier drift +0.0153
- **spread**: 978 settled, calibration error 0.079, log loss 0.7057 (market 0.6927), Brier drift -0.0027
- **total**: 985 settled, calibration error 0.084, log loss 0.7085 (market 0.6924), Brier drift +0.0147
- **prop**: 96348 settled, calibration error 0.028, log loss 0.4915 (market 0.6750), Brier drift +0.0397

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.015 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.015 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.040 between halves

## Probation
- spread: calibration error 0.079
- total: calibration error 0.084
