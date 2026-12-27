# RealArchitect support and recovery

RealArchitect is an agent skill plus a Python validation CLI. The CLI and static demonstration work without an AI host; host activation is a separate verification.

- [Install and compatibility](INSTALL.md) describes the supported folder layout and current host limitations. Copy the complete skill folder, not only SKILL.md; avoid replacing an existing skill blindly.
- If a validation command fails, read the reported token/schema/SVG error, confirm Python 3.10+ and the expected JSON or SVG input, and run on a new synthetic example before applying changes to a real brand. See [QA](QA.md) and [repository layout](REPOSITORY_LAYOUT.md).
- Contrast checks cover the documented color pairs and token format; they do not certify entire product accessibility. Review actual UI keyboard, focus, text and contrast independently.
- Recovery: keep a copy of original brand DNA, tokens, decision log and project-local skill folder before changes. Generate into a new directory first and compare outputs. Restore the reviewed backup if the new output differs unexpectedly; verify using the documented doctor and validation commands. Actual host rollback remains unverified.
- For a reproducible bug, report exact version, Python/OS, command, sanitized fixture and output; use [CONTRIBUTING](../CONTRIBUTING.md). Sensitive findings belong in [SECURITY](../SECURITY.md).
