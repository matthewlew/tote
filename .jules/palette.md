## 2024-05-24 - Baseline Keyboard Accessibility
**Learning:** Custom vanilla applications relying on CSS resets often lack built-in focus indicators for standard interactive elements (like buttons and inputs), making them inaccessible to keyboard users. The native browser outline is removed by resets or overridden by app styles.
**Action:** Always add a global `:focus-visible` rule targeting interactive elements (e.g., `button:focus-visible, a:focus-visible, input:focus-visible, textarea:focus-visible`) to establish baseline keyboard accessibility.

## 2024-05-24 - Screen Reader Focus and Smooth Scrolling
**Learning:** When implementing keyboard navigation that scrolls an element into view (e.g., `scrollIntoView({ behavior: 'smooth' })`), explicitly calling `.focus()` *after* the scroll can lead to jank or the browser interrupting the smooth scroll. If called without `preventScroll: true`, the default focus behavior interrupts the animation.
**Action:** When manually managing focus with smooth scrolling, explicitly call `.focus({ preventScroll: true })` on the active element before scrolling to ensure screen readers correctly announce the focused state without the browser's default focus behavior interrupting the smooth scroll animation.

## 2024-05-24 - Escaping Input Context
**Learning:** In applications with global keyboard shortcuts (like 1-6 for tabs, or L for location), keyboard users can get trapped inside `INPUT` or `TEXTAREA` elements where global shortcuts are intentionally disabled.
**Action:** When implementing global keyboard navigation in a vanilla JS app, intercept the 'Escape' key within focused `INPUT` or `TEXTAREA` elements to call `e.target.blur()`, allowing keyboard users to escape input context and return to global shortcut navigation.
