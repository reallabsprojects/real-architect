# RealArchitect Beta 1 · Product & Brand Architect

## Learn RealArchitect
[English illustrated learning path](docs/tutorial/README.md) · [راهنمای فارسی](docs/tutorial/README.fa.md)

![RealArchitect](brand/cover.svg)

**From idea to identity. From identity to experience.** An open-source Agent Skill by Real Labs for product strategy, brand design, UX, visual systems, developer handoff and release planning.

> **RealArchitect Beta 1** (`v0.1.0-beta.1`) — Graphite Nexus public-beta candidate. Local validation is available; cross-agent behavior, trademark clearance and production readiness are not certified.

[فارسی](README.fa.md) · [Install](docs/INSTALL.md) · [Examples](examples/fieldnote/README.md) · [QA](docs/QA.md) · [Roadmap](docs/ROADMAP.md)

[![Version](https://img.shields.io/badge/Version-Beta_1-4F82FF)](https://github.com/reallabsprojects/real-architect/releases/tag/v0.1.0-beta.1)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Validate](https://github.com/reallabsprojects/real-architect/actions/workflows/validate.yml/badge.svg)](https://github.com/reallabsprojects/real-architect/actions)


[![Download](https://img.shields.io/badge/Download-RealArchitect_Beta_1-4F82FF?style=for-the-badge)](https://github.com/reallabsprojects/real-architect/releases/tag/v0.1.0-beta.1)

[English](README.md) | [فارسی](README.fa.md)


## What you get
One portable skill with seven focused reference modules, Brand DNA / decision logging, token templates, a Python CLI for a restricted token/SVG subset, contrast checks, an offline interactive demo, and evaluation cases. The skill instructs an AI agent; it is not a standalone AI model, hosted SaaS, or automatic Figma plugin.

## Quick start
Copy `skills/real-architect/` into a supported agent's skill directory (see installation guide). In a text-only assistant, supply SKILL.md and relevant references manually. Try: “Design a bilingual offline-first task manager, define MVP, brand DNA and RTL states; create a prototype and report tests.”

```sh
python skills/real-architect/scripts/architect.py --help
python -m unittest discover -s tests -v
```

Open `examples/fieldnote/index.html` locally. No network or API key required for the demo or CLI. See [limitations](docs/QA.md) before relying on output.

## Contribute
Submit reproducible issues with anonymized examples and expected/actual results. Read CONTRIBUTING.md. Code and original assets are under MIT; no third-party font files bundled. Real Labs name and marks are not licensed as trademarks by MIT.

Sources: [Agent Skills](https://agentskills.io/specification), [DTCG](https://www.designtokens.org/TR/2025.10/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

[Graphite Nexus brand guidelines](brand/GUIDELINES.md) · [فارسی](brand/GUIDELINES.fa.md)

## Credits

**Concept & design:** Amir Mirbagheri  
**Parent brand and project publisher:** Real Labs  

RealArchitect is a Real Labs project. See [CREDITS.md](CREDITS.md) for attribution and trademark notes.

[Step-by-step publishing guide](docs/PUBLISH.md) · [فارسی](docs/PUBLISH.fa.md)
