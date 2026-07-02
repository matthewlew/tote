## 2024-05-24 - Smooth Scroll Interrupted by Focus
**Learning:** In custom list views using keyboard navigation, calling `nextEl.focus()` immediately before `nextEl.scrollIntoView({ behavior: 'smooth' })` causes the browser's native focus jump to interrupt the smooth scroll animation.
**Action:** Always call `focus({ preventScroll: true })` when combining programmatic focus with smooth scrolling.
