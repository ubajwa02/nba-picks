# Live diagnostics (2026-12-11T05:32:12Z)

- **ml**: 916 settled, calibration error 0.057, log loss 0.6170 (market 0.5985), Brier drift +0.0169
- **spread**: 1002 settled, calibration error 0.073, log loss 0.7041 (market 0.6926), Brier drift -0.0018
- **total**: 1015 settled, calibration error 0.088, log loss 0.7099 (market 0.6923), Brier drift +0.0139
- **prop**: 97661 settled, calibration error 0.029, log loss 0.4945 (market 0.6750), Brier drift +0.0416

## Findings
- overconfident (ml): live log loss is worse than the de-vigged market
- slow_adapt (ml): Brier worsened by 0.017 between halves
- overconfident (spread): 62% of populated bins are more extreme than outcomes
- overconfident (spread): live log loss is worse than the de-vigged market
- overconfident (total): 86% of populated bins are more extreme than outcomes
- overconfident (total): live log loss is worse than the de-vigged market
- slow_adapt (total): Brier worsened by 0.014 between halves
- overconfident (prop): 100% of populated bins are more extreme than outcomes
- slow_adapt (prop): Brier worsened by 0.042 between halves

## Probation
- spread: calibration error 0.073
- total: calibration error 0.088
