## 2024-05-18 - Keyboard Navigation with Smooth Scrolling
**Learning:** When implementing keyboard navigation that scrolls an element into view (e.g., `scrollIntoView({ behavior: 'smooth' })`), the browser's default focus behavior can interrupt the smooth scroll animation if `.focus()` is called normally.
**Action:** Explicitly call `.focus({ preventScroll: true })` on the active element before scrolling to ensure screen readers correctly announce the focused state without breaking the smooth scroll animation.
