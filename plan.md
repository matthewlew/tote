1. **Optimize DOM updates in `renderList` by using `DocumentFragment`:**
   - Modify the `renderList` function in `index.html`.
   - Instead of appending each `li` directly to the active `listEl` within the `forEach` loop, create a `document.createDocumentFragment()`.
   - Append each newly created `li` element to the `DocumentFragment` inside the loop.
   - Finally, append the entire `DocumentFragment` to the `listEl` outside the loop.
   - This prevents expensive layout thrashing and reflows by updating the DOM in a single operation.
   - Include inline documentation (a comment) inside `renderList` explaining the "Bolt Optimization" as required by the Boundaries/Journal.

2. **Verify the optimization:**
   - Use `git diff index.html` to confirm the code matches exactly.

3. **Run the full test suite:**
   - Execute the validation commands to ensure everything is functional and no errors were introduced:
     - `node test.js`
     - `python3 test_bg.py`
     - `python3 test_empty_state.py`
     - `python3 verify.py`
     - `python3 verify_expand.py`
     - `python3 verify_keypress.py`
     - `python3 verify_mobile.py`
   - Make sure to manage the local server effectively (start before tests, close when done).

4. **Complete pre-commit steps to ensure proper testing, verification, review, and reflection are done.**
   - Run `pre_commit_instructions` tool and complete everything.

5. **Submit the PR:**
   - Create a Pull Request formatted according to Bolt's persona instructions.
   - Title: `⚡ Bolt: [performance improvement]`
   - Branch: `bolt-dom-batching`
   - Description must contain a single-sentence inline string matching `💡 What: ... 🎯 Why: ... 📊 Impact: ... 🔬 Measurement: ...`
