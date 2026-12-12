# Live diagnostics (2026-12-12T04:53:11Z)

- **ml**: 922 settled, calibration error 0.054, log loss 0.6208 (market 0.6014), Brier drift +0.0213
- **spread**: 1009 settled, calibration error 0.074, log loss 0.7046 (market 0.6926), Brier drift +0.0005
- **total**: 1027 settled, calibration error 0.087, log loss 0.7098 (market 0.6924), Brier drift +0.0140
- **prop**: 98185 settled, calibration error 0.029, log loss 0.4956 (market 0.6750), Brier drift +0.0425

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.021 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.043 between halves

## Probation
- spread: calibration error 0.074
- total: calibration error 0.087
