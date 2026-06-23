## 2024-06-23 - Escape Input Context for Global Shortcuts
**Learning:** Users relying on global keyboard shortcuts in single-page applications get trapped when an input or textarea receives focus, breaking global navigation loops.
**Action:** Always intercept the 'Escape' key within focused inputs to call `e.target.blur()`, allowing keyboard users to escape the input context and return to global shortcut navigation.
