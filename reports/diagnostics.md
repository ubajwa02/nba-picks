# Live diagnostics (2026-12-13T04:50:39Z)

- **ml**: 932 settled, calibration error 0.053, log loss 0.6209 (market 0.6019), Brier drift +0.0233
- **spread**: 1020 settled, calibration error 0.075, log loss 0.7041 (market 0.6926), Brier drift +0.0006
- **total**: 1040 settled, calibration error 0.085, log loss 0.7091 (market 0.6924), Brier drift +0.0124
- **prop**: 98761 settled, calibration error 0.030, log loss 0.4969 (market 0.6750), Brier drift +0.0436

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.023 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.012 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.044 between halves

## Probation
- spread: calibration error 0.075
- total: calibration error 0.085
