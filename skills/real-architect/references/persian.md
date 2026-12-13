# Persian (Farsi) and RTL playbook
Use with any RTL language; details below are Persian-specific.

## Structure
- Root: `lang="fa" dir="rtl"`. Use logical CSS (`margin-inline-start`, `inset-inline-end`, `text-align:start`). Run `rtl-lint` from v0.3.
- Wrap user-generated names, IDs, order codes and mixed Latin in `<bdi>` or `unicode-bidi:isolate`.

## Type
- Body line-height 1.7-1.9. Never apply letter-spacing (it breaks joining). Avoid italics and faux bold; choose real weights.
- Fonts: pick one with Persian coverage and a clear licence file (for example Vazirmatn, Estedad). Read the licence in the font's repository before bundling; do not assume a popular font is free for embedding.
- Pair with a Latin face only if metrics match; set a fallback stack ending in `system-ui, sans-serif`.

## Digits, dates, text
- Store ASCII digits and ISO 8601/UTC dates; format for display with `Intl.NumberFormat("fa-IR")` and `Intl.DateTimeFormat("fa-IR-u-ca-persian")`.
- Accept Persian (۰-۹) and Arabic-Indic (٠-٩) digits in input and normalize; use `inputmode="numeric"`.
- Normalize Arabic ي/ك to Persian ی/ک in search and comparison. Use ZWNJ (U+200C, نیم‌فاصله) in words like «می‌خواهم».
- Punctuation: ، ؛ ؟ and « ». Sort with `Intl.Collator("fa")`.
- Calendar: confirm Jalali vs Gregorian per product; week starts Saturday in Iran; confirm weekend days.

## Icons and layout
Mirror directional icons (back, forward, progress); do not mirror clocks, media controls, checkmarks, charts axes or brand marks. Phone numbers and codes stay left-to-right inside RTL text.

## Test set
Long names, mixed strings such as «سفارش #A-123», numbers with units, 320px width, 200% zoom, focus order, truncated text, empty/error states in Persian.

## Copy
Decide formal vs conversational per brand. Write natively, not word-for-word. Provide fa and en variants when asked, and mark machine-translated drafts for human review.
