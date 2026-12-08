# RealArchitect — Learning path
[فارسی](README.fa.md) · [Project home](../../README.md)

![RealArchitect workflow](images/workflow-en.png)

**v0.1.0-beta.1 · Graphite Nexus 1.1 · MIT** — A reusable Agent Skill by Real Labs, not a standalone AI or automatic Figma plugin. Start with a fictional, non-sensitive project.

## 01 / Download and inspect
Download the skill ZIP from Releases (once published) or use the [bundled skill ZIP](../../dist/real-architect-skill.zip). Extract and keep `real-architect/` intact. Check `SKILL.md`, `references/`, `assets/templates/` and `scripts/architect.py`. Review instructions and scripts before enabling or running them.

![Installation map](images/install-en.png)

## 02 / Install or use as instructions
Copy the entire `skills/real-architect` folder from the repository into your target project's destination. Restart/reload the host if needed. Avoid overwriting an existing skill without review.

| Host | Destination or procedure | Invocation |
|---|---|---|
| Codex | `.agents/skills/real-architect/` | `$real-architect` or ask by name |
| Claude Code | `.claude/skills/real-architect/` | `/real-architect` |
| Gemini CLI | `.gemini/skills/real-architect/` | `/skills reload`, `/skills list`, ask by name |
| Cursor | `.cursor/skills/real-architect/` in supporting versions | Ask Agent to use the skill |
| Claude web | Customize → Skills → create/upload a skill ZIP, if available | Ask Claude to use RealArchitect |
| ChatGPT | Upload ZIP through Skills if available; otherwise create a Project, paste `SKILL.md` into instructions and add relevant references as sources | Ask to use RealArchitect |
| Gemini web | Add `SKILL.md` and relevant references to a Gem or conversation | Ask to follow those instructions |

Project and Gem approaches are instruction-based fallbacks, not native skill installations. Feature access, approval dialogs and UI labels vary. No cross-host installation test has been performed for this beta. See [official links](#official-documentation).

From the repository root, for a Codex project on macOS/Linux:
```sh
mkdir -p .agents/skills
cp -R skills/real-architect .agents/skills/
```
Windows PowerShell (from repository root):
```powershell
New-Item -ItemType Directory -Force .agents/skills
Copy-Item skills/real-architect .agents/skills/ -Recurse
```
Adapt paths for a different target project. Skip copying if the destination contains a version you want to preserve.

## 03 / First prompt: product architecture
```text
Use RealArchitect. Design Fieldnote, a fictional offline-first bilingual task manager for busy individuals. Define the problem, assumptions, MVP, excluded features, user flows and acceptance criteria. Do not invent research or claim any test was run. Save the brief in a new output folder if files are supported.
```
Expected: a brief, focused MVP, state matrix and marked assumptions. This is a suggested exercise, not a recorded agent output. If the host ignores the skill, explicitly ask it to read `SKILL.md` and the product and UX references.

## 04 / Establish the brand and handoff
```text
Continue with RealArchitect. Offer three distinct visual directions for Fieldnote. After I select one, record approved decisions in brand-dna.json; create semantic color and typography tokens, component states, SVG icon rules, and RTL/LTR guidance. Do not reuse RealArchitect's identity unless requested.
```
Approve one direction before locking decisions. Use [templates](../../skills/real-architect/assets/templates/) for structure. Keep approved DNA and the decision log with your project and pass them to later sessions. This is file-based continuity, not automatic cross-assistant memory.

## 05 / Try the real example
Open [Fieldnote](../../examples/fieldnote/index.html) from your downloaded checkout in a browser. GitHub's file viewer displays source, not a running app. No API key or external CDN needed.

![English Fieldnote browser render](images/fieldnote-en.png)

1. Add `Prepare release checklist` and mark it complete.
2. Use search and filters; try editing or deleting a dummy task.
3. Switch to Persian and Light; verify right-to-left layout.
4. Reload locally to check whether your browser retains the data; do not enter sensitive data.

![Completed task](images/fieldnote-completed.png)

![Persian mobile browser render](images/fieldnote-fa.png)

These are fresh browser renders of shipped HTML/CSS (CSS inlined for this environment). Add/complete, language and theme were exercised. Navigation is restricted here and real persistence was not verified. The storage warning is genuine. Fieldnote is a fictional example, not a production app or recorded AI generation.

## 06 / Validate and iterate
Optional: Python 3.10+; no pip packages required. Run from repository root:
```sh
python skills/real-architect/scripts/architect.py --help
python skills/real-architect/scripts/architect.py skill skills/real-architect/SKILL.md
python skills/real-architect/scripts/architect.py tokens skills/real-architect/assets/templates/tokens.json
python skills/real-architect/scripts/architect.py dna skills/real-architect/assets/templates/brand-dna.json
python skills/real-architect/scripts/architect.py contrast skills/real-architect/assets/templates/tokens.json skills/real-architect/assets/templates/contrast-pairs.json
python -m unittest discover -s tests -v
```
![Local validation results](images/validation.png)

See the [actual validation log](validation-log.txt). The expected error during `test_css_no_overwrite` confirms overwrite protection; the suite passes. Checks cover a restricted token/SVG subset, not full accessibility, trademark rights, production readiness or agent quality. Use your own artifact paths. Ask the assistant to separate passed, failed, blocked and not-run tests. For CSS use `css INPUT OUTPUT` with a new output file; for DNA differences use `compare OLD NEW`.

## 07 / Prepare a release
```text
Use RealArchitect to audit approved brand DNA, product scope, accessibility and prototype. Prepare release notes, QA report, handoff and channel-specific launch copy. Flag assumptions, rights, security and untested behavior. Do not publish anything.
```
Review public material, remove private data and preserve license notices when redistributing. MIT does not grant trademark rights. Report anonymized, reproducible issues.

## Troubleshooting
- Skill not found: check nesting, frontmatter, host support and restart/reload.
- No generated files: the host may lack file tools; ask for labeled text instead.
- Python not found: install Python 3.10+ or request manual checks.
- Demo loses data: use a trusted local browser origin; private browsing/file URLs may restrict storage. It is not a cloud backup.
- Inconsistent brand: supply approved DNA and decision log next time.

## Official documentation
- [Agent Skills](https://agentskills.io/specification)
- [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Claude Code](https://code.claude.com/docs/en/skills)
- [Codex](https://developers.openai.com/codex/skills/) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [Cursor](https://cursor.com/docs/skills)

[Motion video covers / کاور ویدیوها](media/README.md)

**Concept & design:** Amir Mirbagheri · **Real Labs**
