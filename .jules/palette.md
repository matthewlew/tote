## 2024-05-24 - Preserving focus context with an array stack
**Learning:** Managing focus for nested overlays and modal views requires more than just a single `lastFocus` reference, as users may navigate multiple layers deep and escape back out.
**Action:** Always push `document.activeElement` to an array-based history stack (`st.focusHistory`) before opening an overlay and pop the stack to correctly restore focus upon closing.
