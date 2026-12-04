# Live diagnostics (2026-12-04T16:48:44Z)

- **ml**: 861 settled, calibration error 0.067, log loss 0.6144 (market 0.5957), Brier drift +0.0097
- **spread**: 944 settled, calibration error 0.071, log loss 0.7024 (market 0.6929), Brier drift -0.0101
- **total**: 947 settled, calibration error 0.082, log loss 0.7059 (market 0.6922), Brier drift +0.0134
- **prop**: 94622 settled, calibration error 0.028, log loss 0.4879 (market 0.6750), Brier drift +0.0371

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.013 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.037 between halves

## Probation
- ml: calibration error 0.067
- spread: calibration error 0.071
- total: calibration error 0.082
