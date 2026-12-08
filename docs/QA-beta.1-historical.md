# QA · v0.1.0-beta.1
Environment: Python 3.13, Linux container, Chromium via Playwright. Scope: local artifacts, not host-model evaluation.

| Check | Result | Evidence |
|---|---|---|
| Unit tests | PASS (16) | `python -m unittest discover -s tests -v` |
| YAML manifest parse | PASS | PyYAML parse, name and description checks |
| Restricted tokens | PASS | 10 tokens, alias/cycle/invalid input tests |
| Contrast | PASS (3 declared pairs) | 17.23:1, 8.03:1, 6.95:1; minimum 4.5:1 |
| SVG checks | PASS | 13 sample icon files; restricted geometry/attributes only |
| Demo browser DOM | PASS (limited) | Chromium set_content, inlined CSS, mocked localStorage; add, literal input, completion, filter, search, RTL, light theme, confirmed delete, mobile overflow, no page errors |
| Actual file navigation/storage | NOT RUN | browser navigation blocked by environment policy; no claim of persistence across real reloads |
| Edit flow, screen reader, full keyboard path, full WCAG | NOT RUN | manual validation needed |
| Cross-agent smoke/eval runs, GitHub Actions | NOT RUN | requires actual hosts/accounts; eval cases and CI provided |
| Trademark/name clearance and third-party rights review | NOT RUN | name/mark provisional |

Known limits: DTCG subset only; not a full spec conformance test or SVG sanitizer. CLI exports CSS and verifies locked-field diffs; agent applies design decisions. Brand lock check does not authorize changes. Fieldnote is a fictional local prototype, not a production app. Beta only; do not claim stable release or platform certification.
