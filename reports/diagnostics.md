# Live diagnostics (2026-12-30T12:11:26Z)

- **ml**: 1203 settled, calibration error 0.053, log loss 0.6224 (market 0.6063), Brier drift +0.0244
- **spread**: 1303 settled, calibration error 0.081, log loss 0.7052 (market 0.6926), Brier drift +0.0041
- **total**: 1363 settled, calibration error 0.080, log loss 0.7088 (market 0.6927), Brier drift +0.0152
- **prop**: 114314 settled, calibration error 0.034, log loss 0.5255 (market 0.6750), Brier drift +0.0669

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.024 between halves
- overconfident (spread): 67% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.015 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.067 between halves

## Probation
- spread: calibration error 0.081
- total: calibration error 0.080
