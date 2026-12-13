# Accessibility checklist, WCAG 2.2 AA (v0.3)
Automated checks are a floor, not conformance.

- Contrast: text 4.5:1, large 3:1, UI components and focus indicators 3:1 against adjacent colours.
- Keyboard: every action reachable, logical order, no traps, visible focus not hidden by sticky bars (2.4.11).
- Targets: at least 24x24 CSS px (2.5.8); prefer 44px. Dragging has a non-drag alternative (2.5.7).
- Names and roles: controls have accessible names; icons that carry meaning have labels; decorative icons are hidden.
- Forms: visible labels, error text with a suggestion, no redundant re-entry (3.3.7), authentication without cognitive tests (3.3.8).
- Consistent help placement (3.2.6). Respect reduced motion. Zoom to 200% and 320px width without loss.
- Language: set `lang` per page and per foreign phrase; RTL direction per container.
- Manual: screen-reader pass on the core loop, high-contrast mode, text-spacing override.
