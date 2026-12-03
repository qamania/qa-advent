## Summary

Double-clicking Confirm return adds two history entries for one mug

## Description

**PRECONDITIONS**

- Order `QA-1001` is open and its return history is empty.

**STEPS**

1. Select **Ceramic mug**, set quantity to **1**, and check that the refund preview shows **EUR 20.00**.
2. Quickly double-click **Confirm return**.
3. Check **Return history**, reload the page, and check the history again.

**EXPECTED RESULT**

`RET-AC-03` calls for one history entry with the selected item, quantity, and amount from the preview. The history should show one entry for one Ceramic mug at EUR 20.00.

**ACTUAL RESULT**

The history shows `RET-0002` and `RET-0003`, each for one Ceramic mug at EUR 20.00. Both entries persist after reload. Two records make it unclear which entry reflects the intended return.

**ENV**

Local Returns Desk, Day 03 training scenario, Chromium.

**ADDITIONAL EVIDENCE**

- [Source notes](input.md) with both observed rows from the browser history.

## Issue management system fields

**Severity** Medium
