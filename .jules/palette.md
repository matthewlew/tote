## 2024-05-24 - Baseline Focus & Smooth Scrolling
**Learning:** Custom CSS resets often strip default focus indicators, making elements inaccessible to keyboard users. Furthermore, calling `.focus()` before `.scrollIntoView` interrupts the smooth scrolling animation with the browser's default focus behavior.
**Action:** Always include a global `:focus-visible` rule targeting interactive elements. When manually focusing an element to be scrolled into view, use `.focus({ preventScroll: true })`.
