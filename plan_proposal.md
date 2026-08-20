1. **Fix focus jumping for items on custom scroll**
   - In `index.html`, instances where `.focus()` is called alongside `.scrollIntoView({ behavior: 'smooth' })`, change to `.focus({ preventScroll: true })`. This occurs in list item navigation and neighborhood item navigation.

2. **Add Escape key logic to close expanded items/views**
   - Add a condition inside the `keydown` listener to listen for the `Escape` key (`e.key === 'Escape'`).
   - If `st.screen === 's-app'`:
     - If `st.tab === 'list'` and `st.openId !== null`, call `toggleItem(st.openId)`.
     - If `st.tab === 'explore'` and the `exploreDetail` view is visible, call `closeCollection()`.
   - If `st.screen === 's-nbhd'`, switch back to the location screen (`showScreen('s-location')`).

3. **Verify functionality**
   - Run a short background server.
   - Using a playwright test, check if focusing works correctly and doesn't jump.
   - Validate if `Escape` properly closes expanded cards and exits the neighborhood list.

4. **Complete pre-commit steps**
   - Complete pre-commit steps to ensure proper testing, verification, review, and reflection are done.

5. **Submit changes**
   - Submit the PR as `🎨 Palette: Escape key and focus jumping`.
