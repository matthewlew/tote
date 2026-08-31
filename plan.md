1. Add Escape key shortcut to close open list items, explore detail views, and neighborhood screens.
   - When `Escape` is pressed:
     - Check if an item is open (`st.openId !== null`). If so, toggle it closed (`toggleItem(st.openId)`).
     - Otherwise, check if the explore detail is open (`!document.getElementById('exploreDetail').hidden`). If so, close it (`closeCollection()`).
     - Otherwise, check if the neighborhood screen is open (`st.screen === 's-nbhd'`). If so, return to location screen (`showScreen('s-location')`).
2. Add Escape key logic in `document.addEventListener('keydown')` in `index.html`.
3. Ensure no modifier keys (`Ctrl`, `Meta`) are active when handling standard shortcuts (like `L` for location) to not break browser shortcuts.
4. Update `index.html` `document.addEventListener('keydown', ...)` logic.
