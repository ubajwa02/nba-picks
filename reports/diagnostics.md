# Live diagnostics (2026-12-09T04:38:29Z)

- **ml**: 891 settled, calibration error 0.059, log loss 0.6157 (market 0.5953), Brier drift +0.0156
- **spread**: 975 settled, calibration error 0.077, log loss 0.7043 (market 0.6927), Brier drift -0.0041
- **total**: 981 settled, calibration error 0.082, log loss 0.7074 (market 0.6923), Brier drift +0.0139
- **prop**: 96168 settled, calibration error 0.028, log loss 0.4911 (market 0.6750), Brier drift +0.0393

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.016 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.039 between halves

## Probation
- spread: calibration error 0.077
- total: calibration error 0.082
