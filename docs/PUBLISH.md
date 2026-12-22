# Publish RealArchitect — step by step

> **Historical Beta 1 guide.** The tag and commands below document the original publication process, not the next release. For current packaging, use the [repository map](REPOSITORY_LAYOUT.md), [release checklist](https://github.com/reallabsprojects/reallabsprojects/blob/main/RELEASE_CHECKLIST.md) and the existing [versioned releases](https://github.com/reallabsprojects/real-architect/releases). Never reuse an existing tag.

[فارسی](PUBLISH.fa.md) · [Home](../README.md)

This is the first public-beta candidate (`v0.1.0-beta.1`). Confirm designer attribution, rights, owner and repository visibility before publishing. No repository has been created.

## GitHub Desktop (Windows / macOS)

1. Extract the repository ZIP. Locate the folder containing README.md, skills/ and .github/ at its root.
2. Install [GitHub Desktop](https://desktop.github.com/) and sign in to the correct Real Labs owner account.
3. File → Add local repository. If it is not a Git repository, use the offered create-repository option in that folder. Ensure the files are at the root, not nested in an extra directory.
4. Inspect Changes for sensitive data. Commit to main with `feat: initial RealArchitect public beta`.
5. Select Publish repository. Name: `real-architect`. Description: `Open-source Agent Skill for product and brand architecture by Real Labs.` Select the correct owner; uncheck Keep this code private only if public visibility is intended. If the repository already exists, clone and review changes on a separate branch instead.
6. Publish and open View on GitHub; inspect README, credits, skills and docs.
7. Verify the validate workflow in Actions. Fix failures before releasing.
8. Add topics: agent-skills, product-design, design-tokens, branding, ux, rtl. Optionally upload brand/cover.png in Settings → General → Social preview.
9. Releases → Draft a new release. Create tag `v0.1.0-beta.1` on main. Title: `RealArchitect Beta 1`. Paste docs/RELEASE-NOTES.md; attach dist/real-architect-skill.zip; mark as pre-release. Review the draft.
10. Publish release, open the real URL in a signed-out browser and test the download. Only then publish social content using that URL.

## CLI alternative

Install Git and [GitHub CLI](https://cli.github.com/). From the extracted root:

```bash
python -m unittest discover -s tests -v
python tools/package_skill.py
gh auth login
gh auth status
git init -b main
git add .
git commit -m "feat: initial RealArchitect public beta"
```

Replace YOUR_OWNER with the verified Real Labs account or organization. Do not create a repository over an existing one.

```bash
gh repo create YOUR_OWNER/real-architect --public --source=. --remote=origin --push
gh run list --repo YOUR_OWNER/real-architect
```

After successful Actions and manual verification:

```bash
gh release create v0.1.0-beta.1 dist/real-architect-skill.zip --repo YOUR_OWNER/real-architect --target main --prerelease --title "RealArchitect Beta 1" --notes-file docs/RELEASE-NOTES.md
gh release view v0.1.0-beta.1 --repo YOUR_OWNER/real-architect
```

Never paste access tokens or passwords into chat. GitHub connection capabilities depend on granted permissions.

Official references: [GitHub Desktop](https://docs.github.com/en/desktop/overview/creating-your-first-repository-using-github-desktop), [import local code](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github), [releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository).
