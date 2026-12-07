# Live diagnostics (2026-12-07T15:26:55Z)

- **ml**: 877 settled, calibration error 0.063, log loss 0.6142 (market 0.5952), Brier drift +0.0114
- **spread**: 959 settled, calibration error 0.069, log loss 0.7020 (market 0.6928), Brier drift -0.0078
- **total**: 964 settled, calibration error 0.080, log loss 0.7057 (market 0.6923), Brier drift +0.0130
- **prop**: 95493 settled, calibration error 0.028, log loss 0.4898 (market 0.6750), Brier drift +0.0390

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.011 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.039 between halves

## Probation
- ml: calibration error 0.063
- spread: calibration error 0.069
- total: calibration error 0.080
