# Double-clicking Confirm return adds two history entries for one mug

**Environment**

Local Returns Desk, Day 03 training scenario, Chromium.

**Preconditions**

Order `QA-1001` is open and its return history is empty.

**Steps to reproduce**

1. Select **Ceramic mug**, set quantity to **1**, and check that the refund preview shows **EUR 20.00**.
2. Quickly double-click **Confirm return**.
3. Check **Return history**, reload the page, and check the history again.

**Expected**

`RET-AC-03` calls for one history entry with the selected item, quantity, and amount from the preview. The history should show one entry for one Ceramic mug at EUR 20.00.

**Actual**

The history shows `RET-0002` and `RET-0003`, each for one Ceramic mug at EUR 20.00. Both entries persist after reload.

**Impact and severity**

Medium for this exercise. Two records make it unclear which entry reflects the intended return. The reported evidence covers the browser history.

**Evidence and retest**

The [source notes](input.md) contain both observed rows. Retest a single click and a double-click on a reset fixture, then check the history after reload.
