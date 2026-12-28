# Contributing
Open a focused issue with reproducible steps, environment, expected and actual output. Never include private data or credentials. For pull requests, add tests for behavior changes, update docs, run `python -m unittest discover -s tests -v`, and describe limitations. Use respectful, specific feedback. By contributing, you agree to license contributions under MIT. Maintainers review public claims and brand changes before release.

## Beginner-friendly contribution ideas

These are suggestions, not assigned issues or a claim that a bug already exists:

- Add another synthetic brief and compare EN/FA brand-book exports using the documented CLI example.
- Improve a Persian tutorial sentence or add an accessible screenshot description without changing the product's actual capabilities.
- Add a small regression test for a documented token or RTL-lint edge case and show the expected and actual output.
- Verify one installation guide on a supported agent host and document its exact version and limitations without using private project data.

Use the [bug report template](.github/ISSUE_TEMPLATE/bug_report.md) or [feature request template](.github/ISSUE_TEMPLATE/feature_request.md); start by checking existing issues. The [repository map](docs/REPOSITORY_LAYOUT.md) documents paths that must not be moved casually.

## Reproducible feedback

Before opening a report, search existing issues and identify the exact release, operating system or host, expected behavior and actual result. Prefer a disposable example and synthetic or otherwise authorized data. Remove secrets, personal paths and identifying details. Preserve the project's license and notices; public availability alone does not grant rights to third-party materials or proprietary source. Check the [release-readiness checklist](RELEASE_CHECKLIST.md) and follow [security reporting instructions](SECURITY.md) for vulnerabilities.
