# Live diagnostics (2026-12-02T15:00:35Z)

- **ml**: 829 settled, calibration error 0.068, log loss 0.6137 (market 0.5950), Brier drift +0.0047
- **spread**: 913 settled, calibration error 0.062, log loss 0.7016 (market 0.6930), Brier drift -0.0116
- **total**: 914 settled, calibration error 0.080, log loss 0.7062 (market 0.6921), Brier drift +0.0142
- **prop**: 93161 settled, calibration error 0.027, log loss 0.4841 (market 0.6750), Brier drift +0.0339

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.034 between halves

## Probation
- ml: calibration error 0.068
- spread: calibration error 0.062
- total: calibration error 0.080
