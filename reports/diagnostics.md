# Live diagnostics (2026-12-28T13:37:32Z)

- **ml**: 1176 settled, calibration error 0.060, log loss 0.6239 (market 0.6077), Brier drift +0.0324
- **spread**: 1280 settled, calibration error 0.080, log loss 0.7058 (market 0.6927), Brier drift +0.0059
- **total**: 1335 settled, calibration error 0.083, log loss 0.7093 (market 0.6927), Brier drift +0.0165
- **prop**: 112900 settled, calibration error 0.034, log loss 0.5232 (market 0.6750), Brier drift +0.0649

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.032 between halves
- overconfident (spread): 67% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.016 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.065 between halves

## Probation
- ml: calibration error 0.060
- spread: calibration error 0.080
- total: calibration error 0.083
