
## 2026-03-18 - Escape Key for Custom Modals
**Learning:** Keyboard users expect the Escape key to predictably dismiss open transient states (like expanded list items or custom modals), but they don't expect it to violently exit the entire application. When dealing with multiple layers of custom views, the handler must check the deepest state first (e.g., expanded item > detail view > full screen modal).
**Action:** Always implement a global Escape key listener for custom UI states that specifically cascades from the most localized UI state up to the broadest contextual screen, preventing default behavior to avoid unintentional navigation.
