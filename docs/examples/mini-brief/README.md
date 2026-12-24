# Idea → output: fictional Example Taskboard

This is a synthetic teaching example, not a released product, client project, approved identity, or an account of user research. The example uses the released **RealArchitect v0.3.3 CLI**. It starts with a human-authored brief, uses `init` to create the scaffold, records candidate inputs, then runs the actual HTML brand-book generator and contrast checker. The prototype/UI remains a proposed scope, not a generated app.

## 1. Input / ورودی

A small offline-first bilingual task board for an independent maker: choose the next action, create and review tasks; support English and Persian. The brand is practical, calm and clear. No cloud sync, no team billing and no invented performance claims.

- [Synthetic product brief](inputs/brief.json) — illustrative assumptions, acceptance test and non-goals.
- [Candidate Brand DNA](inputs/brand-dna.json) — one decision remains explicitly pending, with no user approval implied.
- [Starter light tokens](inputs/tokens.light.json) and [color-pair thresholds](inputs/contrast-pairs.json) — copied from the actual CLI scaffold.

## 2. Actual output / خروجی واقعی

| English | فارسی |
| --- | --- |
| [Generated brand book HTML](outputs/brandbook.en.html) | [برندبوک HTML تولیدشده](outputs/brandbook.fa.html) |
| ![Actual English export excerpt](outputs/brandbook.en.png) | ![بخشی از خروجی واقعی فارسی](outputs/brandbook.fa.png) |

These are cropped excerpts of the generated HTML opened locally in an isolated Chromium headless renderer on Windows (1280×1400 viewport); only margins and a partially visible lower section were cropped. They are not designed mockups. Open the complete HTML files locally to see typography, spacing and the pending decision log. The five specified opaque sRGB contrast checks passed: [actual JSON output](outputs/contrast.json). Passing these pairs is not a full accessibility audit.

## 3. Reproduce / بازتولید

From the repository root, use Python 3.10+ and a **new empty output directory**:

```sh
python skills/real-architect/scripts/architect.py init ./taskboard-example --name "Example Taskboard" --lang fa --mode quick
python skills/real-architect/scripts/architect.py brandbook docs/examples/mini-brief/inputs/brand-dna.json docs/examples/mini-brief/inputs/tokens.light.json ./taskboard-example/book.en.html --lang en
python skills/real-architect/scripts/architect.py brandbook docs/examples/mini-brief/inputs/brand-dna.json docs/examples/mini-brief/inputs/tokens.light.json ./taskboard-example/book.fa.html --lang fa
python skills/real-architect/scripts/architect.py contrast docs/examples/mini-brief/inputs/tokens.light.json docs/examples/mini-brief/inputs/contrast-pairs.json --json
```

The filled brief and Brand DNA are deliberate sample inputs, not autonomous design inferences by the CLI. This workflow was executed against tag v0.3.3, with successful token and DNA checks and 5/5 contrast checks; generated English and Persian HTML opened successfully. Agent-host activation, real user validation, all layout sizes and WCAG conformance were not tested.

## 4. Second fictional brief / نمونهٔ فرضی دوم

[Example Seed Journal / دفتر بذر نمونه](second-brief/README.md) uses the same light starter with new synthetic content. Reproduce both languages, compare the direction markup and check one contrast pair. This example is documentation, not a new design or release.
