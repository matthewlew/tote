## 2026-06-06 - Missing Form Labels
**Learning:** Text inputs with placeholders but missing `<label>` tags are inaccessible to screen readers because placeholders are not reliable accessible names.
**Action:** When inspecting forms, if a `<label>` element is missing or not structurally linked, add an explicit `aria-label` attribute to the `<input>` or `<textarea>` to provide an accessible name for assistive technologies.
