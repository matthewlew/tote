1. **Refactor `renderList` to use `DocumentFragment`:**
   - Update `renderList` in `index.html` to append list items to a `DocumentFragment` inside the loop, and then append the fragment to `listEl` outside the loop.
   - This improves performance by reducing the number of reflows from O(N) to O(1).
2. **Refactor `renderCollectionDetail` to use `DocumentFragment`:**
   - Update `renderCollectionDetail` to similarly use a `DocumentFragment` for rendering the list of places within a collection.
3. **Refactor `renderNeighborhoods` to use `DocumentFragment`:**
   - Update `renderNeighborhoods` to use a `DocumentFragment` for the neighborhoods list.
4. **Refactor `renderExploreIndex` to use `DocumentFragment`:**
   - Update `renderExploreIndex` to use a `DocumentFragment` for the collections index list.
5. **Run test suite and format/lint checks:**
   - Ensure a background server is running, run tests (`node test.js && python3 test_bg.py && python3 test_empty_state.py && python3 verify.py && python3 verify_expand.py && python3 verify_keypress.py && python3 verify_mobile.py`). Clean up server afterwards.
6. **Complete pre-commit steps to ensure proper testing, verification, review, and reflection are done.**
7. **Submit pull request:**
   - Create a PR with the required Bolt format ("⚡ Bolt: [performance improvement]").
