## 2024-05-18 - Keyboard accessibility and navigation
**Learning:** Custom vanilla applications relying on CSS resets often lack built-in focus indicators for standard interactive elements (like buttons and inputs), making them inaccessible to keyboard users. When elements scroll into view, default browser focus can interrupt smooth scrolling.
**Action:** Always add a global `:focus-visible` rule targeting interactive elements. When scrolling focused elements, explicitly call `.focus({ preventScroll: true })`. Also intercept 'Escape' key to allow users to exit input focus.
