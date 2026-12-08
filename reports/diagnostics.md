# Live diagnostics (2026-12-08T10:05:57Z)

- **ml**: 889 settled, calibration error 0.058, log loss 0.6159 (market 0.5957), Brier drift +0.0152
- **spread**: 973 settled, calibration error 0.076, log loss 0.7040 (market 0.6927), Brier drift -0.0045
- **total**: 978 settled, calibration error 0.084, log loss 0.7076 (market 0.6923), Brier drift +0.0142
- **prop**: 96013 settled, calibration error 0.028, log loss 0.4908 (market 0.6750), Brier drift +0.0392

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.015 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.039 between halves

## Probation
- spread: calibration error 0.076
- total: calibration error 0.084
