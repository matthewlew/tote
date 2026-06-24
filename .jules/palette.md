## 2024-06-24 - Global Focus Visible Requirement
**Learning:** Custom vanilla applications lack built-in focus indicators for standard interactive elements (buttons, inputs) when relying on CSS resets, rendering them invisible to keyboard navigation.
**Action:** Always implement a global `:focus-visible` rule targeting `button, a, input, textarea` in custom UI builds to establish baseline keyboard accessibility.
