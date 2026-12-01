# Live diagnostics (2026-12-01T14:07:34Z)

- **ml**: 813 settled, calibration error 0.074, log loss 0.6083 (market 0.5900), Brier drift -0.0043
- **spread**: 896 settled, calibration error 0.060, log loss 0.7002 (market 0.6929), Brier drift -0.0112
- **total**: 897 settled, calibration error 0.082, log loss 0.7076 (market 0.6922), Brier drift +0.0151
- **prop**: 92321 settled, calibration error 0.026, log loss 0.4819 (market 0.6750), Brier drift +0.0319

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
- ml: calibration error 0.074
- spread: calibration error 0.060
- total: calibration error 0.082
