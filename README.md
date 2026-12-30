# RealArchitect Systems · Product & Brand Architect

[Project website](https://reallabsprojects.github.io/real-architect/) · [RC2 prerelease](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.4-rc.2) · [Skill ZIP](https://github.com/reallabsprojects/real-architect/releases/download/v0.3.4-rc.2/RealArchitect-0.3.4-rc.2-Skill.zip) · [Source ZIP](https://github.com/reallabsprojects/real-architect/releases/download/v0.3.4-rc.2/RealArchitect-0.3.4-rc.2-Source.zip) · [SHA-256](https://github.com/reallabsprojects/real-architect/releases/download/v0.3.4-rc.2/RealArchitect-0.3.4-rc.2-SHA256SUMS.txt)

Verify the selected archive before use. Local CLI validation does not certify native host activation.

## From a brief to a real output

**Idea:** an offline-first bilingual task board. **Output:** the released v0.3.3 CLI scaffold, candidate Brand DNA, generated English/Persian HTML brand books and five passing contrast-pair checks.

[Read the complete reproducible example →](docs/examples/mini-brief/README.md) · [Generated English HTML](docs/examples/mini-brief/outputs/brandbook.en.html) · [خروجی فارسی](docs/examples/mini-brief/outputs/brandbook.fa.html)

<a href="docs/examples/mini-brief/README.md"><img src="docs/examples/mini-brief/outputs/brandbook.en.png" width="600" alt="Actual CLI-generated Example Taskboard brand book excerpt: candidate identity, tone and color swatches"></a>

*Actual HTML export from a fictional brief, not an app screenshot or an approved design.*

**New:** [Second fictional brief and bilingual exports](docs/examples/mini-brief/second-brief/README.md) (Seed Journal).

## Learn RealArchitect
[English illustrated learning path](docs/tutorial/README.md) · [راهنمای فارسی](docs/tutorial/README.fa.md)

![RealArchitect](brand/cover.svg)

**From idea to identity. From identity to experience.** An open-source Agent Skill by Real Labs for product strategy, brand design, UX, visual systems, developer handoff and release planning.

> **RealArchitect Systems** (`v0.3.4-rc.2` preview) — adds a second reproducible bilingual teaching brief, with generated HTML, contrast JSON and regression tests; the CLI behavior is unchanged. Local validation is available; cross-agent behavior, trademark clearance and production readiness are not certified.

[فارسی](README.fa.md) · [Install](docs/INSTALL.md) · [Examples](examples/fieldnote/README.md) · [QA](docs/QA.md) · [Roadmap](docs/ROADMAP.md) · [Repository layout](docs/REPOSITORY_LAYOUT.md)

[![Source candidate](https://img.shields.io/badge/Source-0.3.4--rc.2_preview-4F82FF)](CHANGELOG.md)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Validate](https://github.com/reallabsprojects/real-architect/actions/workflows/validate.yml/badge.svg)](https://github.com/reallabsprojects/real-architect/actions)

[![Download latest preview](https://img.shields.io/badge/Download-Preview_0.3.4--rc.2-4F82FF?style=for-the-badge)](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.4-rc.2)

Latest downloadable preview: **[v0.3.4-rc.2](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.4-rc.2)**. [v0.3.3 Rendered Contrast](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.3) and [v0.3.2 Readable Swatches](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.2) remain available. See release notes for changes and test scope; activation on other hosts remains unverified. [v0.3.1 Brand Book](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.1) and [v0.3.0 Systems](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.0) remain available.

[English](README.md) | [فارسی](README.fa.md)

## What you get
One portable skill with eleven focused reference modules, Brand DNA / decision logging, token templates, a Python CLI for a restricted token/SVG subset, contrast checks, an offline interactive demo, and evaluation cases. The skill instructs an AI agent; it is not a standalone AI model, hosted SaaS, or automatic Figma plugin.

## Quick start
Copy `skills/real-architect/` into a supported agent's skill directory (see installation guide). In a text-only assistant, supply SKILL.md and relevant references manually. Try: “Design a bilingual offline-first task manager, define MVP, brand DNA and RTL states; create a prototype and report tests.”

```sh
python skills/real-architect/scripts/architect.py init ./example-project --name "Example project" --lang en
python skills/real-architect/scripts/architect.py doctor ./example-project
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

![Real Labs parent brand](brand/real-labs-34b-07.png)

Designed by Amir Mirbagheri · A Real Labs project. Systems adds HTML brand books, RTL pattern checks and icon-manifest validation.

[Release readiness checklist / چک‌لیست انتشار و وضعیت آزمون‌ها](RELEASE_CHECKLIST.md)

## Start exploring in about 60 seconds

Open examples/fieldnote/index.html locally; with Python prepared, try the documented doctor on a new disposable example.

This is a short orientation, not an installation-time promise. Prepare documented prerequisites before running local examples. See the [release readiness checklist](RELEASE_CHECKLIST.md) for known limits and exact version evidence.

[Roadmap and feedback priorities](docs/ROADMAP.md) · [راهنمای فارسی](README.fa.md)

**Feedback:** Share anonymized brief or a contrast/RTL mismatch. [Issues](https://github.com/reallabsprojects/real-architect/issues). Use SECURITY for vulnerability reports; no private data.
