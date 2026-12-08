# Installation and compatibility
Copy the entire `skills/real-architect` folder, not only SKILL.md. Keep its folder name. Example project-scoped paths (create directories if missing):

| Host | Destination / method | Status |
|---|---|---|
| Codex | `.agents/skills/real-architect/` | Documented format; not executed here |
| Claude Code | `.claude/skills/real-architect/` | Documented format; not executed here |
| Gemini CLI | `.gemini/skills/real-architect/` | Documented format; not executed here |
| Cursor | Use supported Agent Skills workflow for your installed version | Not executed here |
| ChatGPT | Supported desktop skill workflow if available; otherwise add SKILL.md and relevant references to a Project and ask assistant to follow them | Not executed here |

From repository root, e.g. for Codex on macOS/Linux: `mkdir -p .agents/skills && cp -R skills/real-architect .agents/skills/`. For a different project, use its absolute path. Windows PowerShell: `New-Item -ItemType Directory -Force .agents/skills; Copy-Item skills/real-architect .agents/skills/ -Recurse`. Do not overwrite an existing skill without review. Restart/reload host if required, and request a small design task. For Claude web use its skill upload feature only when available; zip the skill folder including LICENSE. For Gemini web, use manual instructions if skill import is unavailable. The CLI is optional and requires Python 3.10+; no pip dependencies.

Official references: https://agentskills.io/specification ; https://developers.openai.com/codex/skills/ ; https://code.claude.com/docs/en/skills ; https://geminicli.com/docs/cli/skills/ ; https://cursor.com/docs/context/skills . Host features and account entitlements may vary.
