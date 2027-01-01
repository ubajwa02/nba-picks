# Live diagnostics (2027-01-01T20:47:01Z)

- **ml**: 1223 settled, calibration error 0.051, log loss 0.6217 (market 0.6050), Brier drift +0.0213
- **spread**: 1324 settled, calibration error 0.081, log loss 0.7056 (market 0.6926), Brier drift +0.0038
- **total**: 1382 settled, calibration error 0.083, log loss 0.7100 (market 0.6927), Brier drift +0.0162
- **prop**: 115421 settled, calibration error 0.035, log loss 0.5274 (market 0.6750), Brier drift +0.0692

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.021 between halves
- overconfident (spread): 67% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.016 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.069 between halves

## Probation
- spread: calibration error 0.081
- total: calibration error 0.083
