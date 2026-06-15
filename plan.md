1. **Add `role="tablist"` to `.import-mode-tabs`**
   - Make the container of the mode toggle buttons a tablist.
2. **Add `role="tab"` and `aria-selected` to `.import-mode-btn`**
   - The initial active button gets `aria-selected="true"`.
   - The inactive button gets `aria-selected="false"`.
3. **Update `aria-selected` in JS `initImport`**
   - Toggle `aria-selected` on `.import-mode-btn` clicks to ensure correct ARIA states.
4. **Complete pre-commit steps**
   - Complete pre-commit steps to ensure proper testing, verification, review, and reflection are done.
5. **Submit PR**
