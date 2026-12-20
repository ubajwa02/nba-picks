# Live diagnostics (2026-12-20T09:39:29Z)

- **ml**: 1040 settled, calibration error 0.061, log loss 0.6246 (market 0.6066), Brier drift +0.0272
- **spread**: 1137 settled, calibration error 0.090, log loss 0.7052 (market 0.6928), Brier drift -0.0044
- **total**: 1171 settled, calibration error 0.081, log loss 0.7095 (market 0.6926), Brier drift +0.0135
- **prop**: 105120 settled, calibration error 0.032, log loss 0.5095 (market 0.6750), Brier drift +0.0544

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.027 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.054 between halves

## Probation
- ml: calibration error 0.061
- spread: calibration error 0.090
- total: calibration error 0.081
