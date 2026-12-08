# Fieldnote — fictional example
A task manager designed to demonstrate RealArchitect artifacts; no user research or production claims. Open `index.html` in a browser. No CDN, external fonts, API or server. It supports add, edit, confirm-delete, completion, search, filters, EN/FA layout, light/dark, and browser persistence. Example SVG icons are separate assets, not wired to the demo UI. System fonts vary by OS. Local storage is not encrypted or synced. The fictional name is not trademark-cleared.

## Brief
Audience: busy individuals who want a calm task list. Hypothesis: minimal input and optional completion help reduce friction. MVP: add, edit, complete, filter, search, delete; defer sharing, reminders, cloud sync. Primary measure: task completion workflow success in moderated testing (not measured).

## Brand DNA
Calm, precise, non-judgmental; use Nexus Blue and neutral surfaces with semantic tokens; no streak punishment. Text labels remain visible. Light/dark and RTL preserve the same hierarchy. The reference palette is an example, not mandatory for other products.

## State matrix
| Flow | Default | Edge | Recovery |
|---|---|---|---|
| Add | Text input | whitespace, long task | trim, max 120 |
| Delete | explicit action | accidental click | confirmation |
| Search | all tasks | empty | clear search/filter |
| Persistence | localStorage | inaccessible/corrupt | session warning/defaults |
| Direction | English LTR | Persian RTL, mixed text | logical layout, dir=auto task text |

## Handoff
`tokens.css` is generated from the sample DTCG-style JSON; light overrides are demo-specific. `icons/` is a separate 24x24 stroke library. Accessibility checks are incomplete; test with screen readers and keyboards before use in production.
