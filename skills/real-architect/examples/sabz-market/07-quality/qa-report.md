# QA report - Sabz Market
Version: example 0.2.0
Environment: RealArchitect CLI 0.2.0, Python 3 sandbox; no browser

| Check | Command or method | Expected | Observed | Status |
|---|---|---|---|---|
| Tokens valid (light, dark) | architect.py tokens | pass | pass | Pass |
| Contrast light | architect.py contrast | 5 pairs pass | 5 lines PASS | Pass |
| Contrast dark | architect.py contrast | 5 pairs pass | 5 lines PASS | Pass |
| Core loop | manual in browser | completes | not run | Not run |
| Screen reader | manual | labels and order correct | not run | Not run |
| Real-device RTL | manual | no clipping | not run | Not run |

Critical blockers: none known; core loop untested. Evidence coverage: static checks only. Release decision: example only, not for release.
