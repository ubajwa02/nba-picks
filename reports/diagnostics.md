# Live diagnostics (2026-12-14T05:33:37Z)

- **ml**: 941 settled, calibration error 0.054, log loss 0.6217 (market 0.6018), Brier drift +0.0231
- **spread**: 1030 settled, calibration error 0.080, log loss 0.7060 (market 0.6926), Brier drift +0.0016
- **total**: 1051 settled, calibration error 0.087, log loss 0.7100 (market 0.6924), Brier drift +0.0131
- **prop**: 99283 settled, calibration error 0.030, log loss 0.4978 (market 0.6750), Brier drift +0.0438

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.023 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.044 between halves

## Probation
- spread: calibration error 0.080
- total: calibration error 0.087
