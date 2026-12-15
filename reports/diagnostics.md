# Live diagnostics (2026-12-15T16:43:26Z)

- **ml**: 960 settled, calibration error 0.053, log loss 0.6210 (market 0.6014), Brier drift +0.0258
- **spread**: 1050 settled, calibration error 0.080, log loss 0.7056 (market 0.6926), Brier drift +0.0008
- **total**: 1072 settled, calibration error 0.085, log loss 0.7098 (market 0.6925), Brier drift +0.0143
- **prop**: 100235 settled, calibration error 0.030, log loss 0.4999 (market 0.6750), Brier drift +0.0449

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.026 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.045 between halves

## Probation
- spread: calibration error 0.080
- total: calibration error 0.085
