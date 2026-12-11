# Live diagnostics (2026-12-11T14:48:27Z)

- **ml**: 920 settled, calibration error 0.055, log loss 0.6205 (market 0.6009), Brier drift +0.0205
- **spread**: 1007 settled, calibration error 0.075, log loss 0.7048 (market 0.6926), Brier drift +0.0003
- **total**: 1024 settled, calibration error 0.086, log loss 0.7098 (market 0.6924), Brier drift +0.0139
- **prop**: 98050 settled, calibration error 0.029, log loss 0.4953 (market 0.6750), Brier drift +0.0422

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.020 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.042 between halves

## Probation
- spread: calibration error 0.075
- total: calibration error 0.086
