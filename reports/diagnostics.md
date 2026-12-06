# Live diagnostics (2026-12-06T05:54:24Z)

- **ml**: 869 settled, calibration error 0.064, log loss 0.6145 (market 0.5957), Brier drift +0.0118
- **spread**: 951 settled, calibration error 0.069, log loss 0.7022 (market 0.6929), Brier drift -0.0089
- **total**: 956 settled, calibration error 0.082, log loss 0.7059 (market 0.6922), Brier drift +0.0126
- **prop**: 95118 settled, calibration error 0.028, log loss 0.4890 (market 0.6750), Brier drift +0.0380

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.012 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.038 between halves

## Probation
- ml: calibration error 0.064
- spread: calibration error 0.069
- total: calibration error 0.082
