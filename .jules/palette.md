## 2024-05-24 - Input Trapping in Global Shortcut Contexts
**Learning:** This application implements global single-key shortcuts (like '1'-'6' for categories or 'L' for location). When users tab into an input field or textarea, they become trapped because their keypresses are consumed by the input context, effectively breaking out of the app's global shortcut navigation model.
**Action:** Always intercept the 'Escape' key within focused `INPUT` or `TEXTAREA` elements to call `e.target.blur()`. This restores focus to the `body`, cleanly exiting the input context and re-enabling global shortcut navigation for keyboard users without requiring them to tab forward through the rest of the document.

## 2024-05-24 - Smooth Scroll Focus Interpolation
**Learning:** When pairing programmatic `.focus()` with `.scrollIntoView({ behavior: 'smooth' })` for keyboard-driven list navigation, the browser's default behavior tries to instantly jump the viewport to the newly focused element. This conflicts directly with the smooth scroll animation, causing jank, stuttering, or skipped frames that disrupt the UX.
**Action:** Always pass `{ preventScroll: true }` to the `.focus()` call when it immediately precedes a smooth scroll operation. This delegates the viewport positioning entirely to `scrollIntoView`, ensuring a fluid animation while still correctly updating the active element for screen readers.

## 2024-05-24 - CSS Reset Accessibility Regression
**Learning:** The application uses a strict CSS reset that implicitly strips the native browser focus indicators from standard interactive elements (buttons, links, inputs). This creates a critical WCAG violation for keyboard-only users who cannot see what element has focus outside of custom list rows.
**Action:** Re-establish a global baseline for keyboard accessibility by adding a dedicated `:focus-visible` rule targeting all standard interactive elements (`button:focus-visible, a:focus-visible, input:focus-visible, textarea:focus-visible`). This ensures that any new interactive component added to the app will have a focus state by default.
