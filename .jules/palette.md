## 2024-06-22 - Allow escaping inputs
**Learning:** The application captures global keyboard shortcuts, but disables them entirely when an input/textarea has focus. This traps keyboard users inside inputs without a standard way to exit them to resume shortcut navigation.
**Action:** Always intercept the 'Escape' key within focused INPUT or TEXTAREA elements to call e.target.blur(), allowing keyboard users to return to global shortcut navigation.
