# Live diagnostics (2026-12-17T11:13:01Z)

- **ml**: 990 settled, calibration error 0.059, log loss 0.6213 (market 0.6012), Brier drift +0.0255
- **spread**: 1083 settled, calibration error 0.088, log loss 0.7085 (market 0.6927), Brier drift +0.0029
- **total**: 1108 settled, calibration error 0.082, log loss 0.7088 (market 0.6926), Brier drift +0.0132
- **prop**: 101930 settled, calibration error 0.030, log loss 0.5030 (market 0.6750), Brier drift +0.0477

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.026 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.048 between halves

## Probation
- spread: calibration error 0.088
- total: calibration error 0.082
