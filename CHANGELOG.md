# Changelog

## RealArchitect 0.3.4-rc.2 — Cross-version regression check (pre-release)
- Compare floating-point contrast ratios with eight-decimal tolerance while checking all other fields exactly. Python 3.10 and 3.12 can differ by one final floating-point digit; the CLI, fixture and pass threshold are unchanged.
- فارسی: اصلاح دقت عددی آزمون بازتولید بین پایتون ۳٫۱۰ و ۳٫۱۲، بدون تغییر ابزار یا آستانهٔ کنتراست. نسخهٔ RC1 دست‌نخورده است.

## RealArchitect 0.3.4-rc.1 — Second Bilingual Brief (pre-release)
- Add fictional Seed Journal brief, candidate Brand DNA, reproducible English/Persian HTML exports and one contrast-pair report.
- Add two explicit offline regression tests for export equality, direction, localized pending states, swatches and contrast. CLI behavior is unchanged.
- Synchronize prerelease labels and download pointers; retain all prior tags and release assets.
- فارسی: نمونهٔ آموزشی «دفتر بذر»، خروجی دوزبانه و گزارش کنتراست، دو آزمون بازتولید؛ بدون تغییر رفتار ابزار. پیش‌انتشار.

## RealArchitect 0.3.3 — Rendered Contrast (pre-release)
- Integrate the released v0.3.1/v0.3.2 code and regression tests into a candidate based on the current main. Preserve newer documentation and public links.
- Validate opaque contrast using the actual 8-bit colors emitted by the CSS export; never report a raw token ratio as a pass when its rendered pair fails.
- Flag case-insensitive CSS RTL properties and skip symlinked files while recursively linting.
- فارسی: سنجش کنتراست با رنگ واقعی CSS و بررسی ویژگی‌های راست‌چین مستقل از بزرگی حروف. این نسخه پیش‌انتشار است.

## RealArchitect 0.3.2 — Readable Swatches (pre-release)
- Choose the higher-contrast black or white label for each opaque swatch using its displayed 8-bit sRGB color. Mid-tone swatches no longer show low-contrast labels. This check covers the swatch labels, not the entire exported page.
- فارسی: برچسب نمونه‌رنگ‌های مات با توجه به رنگ واقعی نمایش‌داده‌شده، خودکار سیاه یا سفید می‌شود تا خواناتر باشد.

## RealArchitect 0.3.1 — Brand Book (pre-release)
- Localize the Persian export title, decision-table headings and states, and footer. Keep version numerals LTR in RTL layout.
- Display a decision as approved only if its JSON `approved` value is boolean `true`; text values such as `"false"` remain pending.
- فارسی: عنوان، وضعیت تصمیم و توضیح پایانی در خروجی برندبوک فارسی تکمیل شد. تأیید تصمیم فقط با مقدار بولی واقعی ثبت می‌شود.

## RealArchitect 0.3.0 — Systems (pre-release)
- Add offline HTML brand-book generation and default Persian RTL wording.
- Check directional CSS/HTML patterns and validate the icon-to-file manifest.
- Refresh the EN/FA website and parent Real Labs 34B–07 mark with creator credit. The RealArchitect mark remains unchanged.

## RealArchitect 0.2.0 — Foundation (pre-release)

- Scaffold a new project with `init`: workload modes, RTL/LTR defaults, neutral brief, Brand DNA, state matrix, and light/dark tokens.
- Check missing required files and unfilled placeholders with `doctor --strict`. This checks file completeness, not product or release readiness.
- Add eight starter icons with an icon manifest, Persian RTL guidance and a fictional Sabz Market reference project.
- Retain Beta 4 JSON contrast output, CSS quoting and numeric validation, as well as the existing Fieldnote walkthrough.

## RealArchitect 0.1.0-beta.4
- Add versioned contrast JSON for CI and automated handoff checks.
- Quote concrete font families in generated CSS and preserve generic fallbacks.
- Give readable validation errors for out-of-range numeric values.

## RealArchitect Beta 1 — public release candidate (`v0.1.0-beta.1`)
- Public-facing version reset before first publication; includes all changes from internal Beta.3.
- No functionality rolled back. Updated release instructions and rebuilt standalone skill archive.

## Unpublished internal development history
The versions below were internal candidates, not public GitHub release tags.
### Internal 0.1.0-beta.3 — Graphite Nexus 1.1
- Replace defective detached central fold with the approved continuous mark.
- Rebuild all branded covers, logo variants, and launch assets.
- Preserve the palette and skill behavior.

### Internal 0.1.0-beta.2 — Graphite Nexus
- Apply approved Graphite Nexus identity, update tokens and demo theme.
- Add reusable logo variants, guidelines and launch assets.
- No agent workflow feature changes.

### Internal 0.1.0-beta.1 — candidate
- Introduce modular Agent Skill, product and brand workflows, RTL/accessibility guidance.
- Add restricted token/CSS/contrast and brand/ SVG validation CLI.
- Add offline bilingual task demo, evaluation prompts, launch kit and CI workflow.
- Cross-agent and real user evaluation remain pending.
