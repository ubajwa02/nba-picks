# Live diagnostics (2026-12-27T11:23:56Z)

- **ml**: 1148 settled, calibration error 0.063, log loss 0.6252 (market 0.6067), Brier drift +0.0291
- **spread**: 1247 settled, calibration error 0.082, log loss 0.7059 (market 0.6928), Brier drift +0.0042
- **total**: 1301 settled, calibration error 0.083, log loss 0.7097 (market 0.6926), Brier drift +0.0173
- **prop**: 111471 settled, calibration error 0.034, log loss 0.5210 (market 0.6750), Brier drift +0.0633

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.029 between halves
- overconfident (spread): 75% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.017 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.063 between halves

## Probation
- ml: calibration error 0.063
- spread: calibration error 0.082
- total: calibration error 0.083
