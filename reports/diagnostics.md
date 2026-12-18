# Live diagnostics (2026-12-18T09:56:31Z)

- **ml**: 1000 settled, calibration error 0.058, log loss 0.6223 (market 0.6011), Brier drift +0.0267
- **spread**: 1091 settled, calibration error 0.088, log loss 0.7071 (market 0.6927), Brier drift +0.0012
- **total**: 1116 settled, calibration error 0.083, log loss 0.7089 (market 0.6926), Brier drift +0.0140
- **prop**: 102528 settled, calibration error 0.031, log loss 0.5045 (market 0.6750), Brier drift +0.0494

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.027 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.049 between halves

## Probation
- spread: calibration error 0.088
- total: calibration error 0.083
