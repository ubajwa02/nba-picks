# Live diagnostics (2026-12-19T09:31:48Z)

- **ml**: 1026 settled, calibration error 0.061, log loss 0.6262 (market 0.6059), Brier drift +0.0309
- **spread**: 1120 settled, calibration error 0.086, log loss 0.7060 (market 0.6927), Brier drift -0.0018
- **total**: 1156 settled, calibration error 0.083, log loss 0.7100 (market 0.6926), Brier drift +0.0131
- **prop**: 104400 settled, calibration error 0.032, log loss 0.5082 (market 0.6750), Brier drift +0.0530

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.031 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.053 between halves

## Probation
- ml: calibration error 0.061
- spread: calibration error 0.086
- total: calibration error 0.083
