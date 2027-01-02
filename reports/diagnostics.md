# Live diagnostics (2027-01-02T10:42:04Z)

- **ml**: 1233 settled, calibration error 0.051, log loss 0.6201 (market 0.6050), Brier drift +0.0188
- **spread**: 1333 settled, calibration error 0.081, log loss 0.7049 (market 0.6925), Brier drift +0.0026
- **total**: 1392 settled, calibration error 0.083, log loss 0.7100 (market 0.6927), Brier drift +0.0161
- **prop**: 116002 settled, calibration error 0.036, log loss 0.5286 (market 0.6750), Brier drift +0.0706

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.019 between halves
- overconfident (spread): 67% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.016 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.071 between halves

## Probation
- spread: calibration error 0.081
- total: calibration error 0.083
