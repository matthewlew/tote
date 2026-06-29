## 2024-06-29 - Prevent scroll on focus for custom smooth scroll navigation
**Learning:** When building custom keyboard navigation with `scrollIntoView({ behavior: 'smooth' })`, calling `focus()` first can cause the browser to abruptly jump to the element, breaking the smooth scroll animation.
**Action:** Always use `focus({ preventScroll: true })` when manually scrolling elements into view to ensure smooth visual transitions.
