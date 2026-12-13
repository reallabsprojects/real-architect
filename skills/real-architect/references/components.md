# Component specification method (v0.3)
Goal: components specified once, reused everywhere.

1. Inventory the screens in `state-matrix.csv`; list repeated UI pieces (button, field, card, list row, toast, dialog, nav).
2. For each, fill `assets/templates/component-spec.md`: purpose, anatomy, variants, states, tokens used, behaviour, accessibility (role, name, keyboard), RTL notes, content rules, do/don't.
3. Use semantic tokens only; no raw hex in specs.
4. Minimum targets: 44px touch size by default (WCAG 2.2 AA floor is 24px; say which you use).
5. Add a "don't build" note for anything that duplicates another component.
6. Cross-check: every state in the matrix maps to a component state.
