# Second fictional brief: Example Seed Journal / دفتر بذر نمونه

A small offline sowing-date journal for home gardeners. This is a different fictional product from the taskboard. No private data, user research, real metrics or approved identity is implied. The supplied [brief](inputs/brief.json) and [candidate Brand DNA](inputs/brand-dna.json) are authored teaching inputs; the v0.3.3 CLI generates the HTML, not the product or its brand strategy. The included taskboard's [light token starter](../inputs/tokens.light.json) is reused unchanged.

نمونهٔ دوم فقط برای تمرین است: دفتر محلی ثبت تاریخ کاشت برای باغبان خانگی. داده، پژوهش، برند تأییدشده یا محصول واقعی در کار نیست.

## Exact reproduction / بازتولید

From the repository root, choose a new, empty output directory (Python 3.10+):

```sh
python skills/real-architect/scripts/architect.py init ./seed-journal-example --name "Example Seed Journal" --lang fa --mode quick
python skills/real-architect/scripts/architect.py brandbook docs/examples/mini-brief/second-brief/inputs/brand-dna.json docs/examples/mini-brief/inputs/tokens.light.json ./seed-journal-example/book.en.html --lang en
python skills/real-architect/scripts/architect.py brandbook docs/examples/mini-brief/second-brief/inputs/brand-dna.json docs/examples/mini-brief/inputs/tokens.light.json ./seed-journal-example/book.fa.html --lang fa
python skills/real-architect/scripts/architect.py contrast docs/examples/mini-brief/inputs/tokens.light.json docs/examples/mini-brief/second-brief/inputs/contrast-pairs.json --json > ./seed-journal-example/contrast.json
python skills/real-architect/scripts/architect.py rtl-lint ./seed-journal-example/book.en.html
python skills/real-architect/scripts/architect.py rtl-lint ./seed-journal-example/book.fa.html
python -m unittest discover -s tests -v
```

Expected output: `seed-journal-example/book.en.html`, `book.fa.html`, and `contrast.json` inside that directory, plus the scaffold from `init`. The checked-in exports are [English HTML](outputs/brandbook.en.html), [فارسی HTML](outputs/brandbook.fa.html) and [contrast JSON](outputs/contrast.json). There is no network, API key or font download in this example.

## Actual comparison

| Check | English | فارسی |
| --- | --- | --- |
| Root direction | `lang="en" dir="ltr"` | `lang="fa" dir="rtl"` |
| Document title suffix | Brand book | راهنمای هویت برند |
| Candidate decision | pending | در انتظار تأیید |
| Version isolation | `bdi dir="ltr"` | `bdi dir="ltr"` |
| Shared tokens and swatches | identical | identical |

The [single opaque sRGB pair](inputs/contrast-pairs.json) is `color.text` (#14171f) on `color.surface` (#fafafa). The CLI reports **17.16548:1** versus a configured minimum of **4.5:1**, passing. Both generated HTML files pass the RTL pattern check with zero findings. A regression test reruns the actual CLI and checks both outputs, swatches, candidate decisions and contrast JSON.

Limitations: the CLI localizes its own labels, not free-form input; this example supplies deliberate bilingual input. Root direction markup and the static RTL pattern check are not visual rendering or screen-reader verification. Fonts depend on the local environment (no font files bundled). Only one pair was selected for this exercise; this is not a complete accessibility, legal, product, host-activation or usability audit. No release tags or executable CLI behavior are changed.
