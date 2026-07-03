## 2024-07-03 - Keyboard Accessibility Refinements
**Learning:** This vanilla app implements global arrow-key navigation natively in `index.html`. Using `.focus()` alongside `scrollIntoView()` caused jarring scrolling artifacts.
**Action:** Append `{ preventScroll: true }` to programmatic `element.focus()` calls when combined with `scrollIntoView` to provide smooth layout-preserving keyboard navigation. Also always include `:focus-visible` to vanilla CSS resets.
