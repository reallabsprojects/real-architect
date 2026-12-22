# Repository map and release hygiene

[Back to README](../README.md) · [Real Labs release checklist](https://github.com/reallabsprojects/reallabsprojects/blob/main/RELEASE_CHECKLIST.md)

Current source layout, checked against v0.3.3 and the public release descriptions on 2026-12-22. No historical file or tag was removed or moved.

| Path | Role | Keep / dependency |
| --- | --- | --- |
| [skills/real-architect/](../skills/real-architect/) | Installable skill source, references, templates, CLI and license | Source of truth; package from this directory. |
| [tests/](../tests/) and [.github/workflows/validate.yml](../.github/workflows/validate.yml) | Python unit tests, token/contrast/SVG/skill/DNA CI checks | The current workflow checks scripts, template and fixture paths, not the distribution ZIP. |
| [docs/](.) and [examples/](../examples/) | Installation, tutorials, QA, brand-book and interactive sample assets | Keep relative documentation paths intact. |
| [brand/](../brand/) | Official identity and reusable visual assets | Keep any links used by the README, live website and older release notes. |
| [dist/real-architect-skill.zip](../dist/real-architect-skill.zip) | Repository-bundled skill fallback | Retain: [English tutorial](tutorial/README.md), [Persian tutorial](tutorial/README.fa.md) and [historical publication guides](PUBLISH.md) reference this exact path; [tools/package_skill.py](../tools/package_skill.py) writes it. |
| [release/](../release/) | Legacy static release landing pages, style and image; archived Beta 1 checksum | Retain: public [Beta 1 release](https://github.com/reallabsprojects/real-architect/releases/tag/v0.1.0-beta.1) links the [commit-pinned checksum](https://raw.githubusercontent.com/reallabsprojects/real-architect/69cca7eee2f0bde570c60ea4dd314543e7600c28/release/RealArchitect-Beta-1-SHA256SUMS.txt). Historical landing links may also exist externally. |
| [website-media/](../website-media/) | Four localized MP4s and four poster JPGs | Retain: [index.html](../index.html) references these paths directly and switches them dynamically by language; live site media would break if moved. |
| [index.html](../index.html) | Current public website entry point | Keep site paths stable; verify all language/media links before reorganizing. |
| [release-assets/v0.3.3](https://github.com/reallabsprojects/real-architect/tree/release-assets/v0.3.3) | Separate branch for the three exact versioned v0.3.3 downloads | Keep package links commit-pinned from [Releases](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.3); do not merge binary assets into the main source tree. |

## Keep the working tree clean going forward

- New source, examples and documentation belong under their corresponding directories above, not as loose files at the root.
- Put temporary renders and test logs in a working directory outside the repository. Publish a dated QA summary rather than machine-local paths or raw private logs.
- Prefer versioned downloadable archives and matching SHA-256 files linked from Releases. Preserve the existing `dist/` fallback until its tutorials, packaging workflow and any incoming links are intentionally migrated. Never overwrite an existing tagged release archive.
- Do not relocate `release/` or `website-media/` without mapping and updating all in-repo links, generated site navigation, external legacy URLs, CI/build references and verifying the live bilingual site. The current audit covered tracked references and publicly visible release bodies, not every third-party link on the internet.
- A docs-only follow-up on main does not change the already published v0.3.3 tag or package; the [versioned release](https://github.com/reallabsprojects/real-architect/releases/tag/v0.3.3) remains the immutable source for downloads.
