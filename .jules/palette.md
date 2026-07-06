
## 2026-03-16 - Global Focus Styles and Smooth Scrolling Interference
**Learning:** Custom vanilla applications relying on CSS resets often lack built-in focus indicators for standard interactive elements, making them inaccessible to keyboard users. Additionally, when implementing keyboard navigation that scrolls an element into view, the browser's default focus behavior can interrupt the smooth scroll animation.
**Action:** Always add a global `:focus-visible` rule targeting interactive elements to establish baseline keyboard accessibility. When programmatically focusing elements alongside custom smooth scrolling, explicitly call `.focus({ preventScroll: true })` on the active element.
