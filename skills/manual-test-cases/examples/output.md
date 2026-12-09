# Record the refund for one notebook

Source: [Notebook return](input.md), AC-1, R-1 and F-1.

### Requirements

- Reset the demo. Use eligible order N-1 with one notebook at EUR 12, order fee EUR 4, and no previous returns (F-1).

### Steps

1. Open N-1 and inspect the history.

   **Expected:** The order contains one notebook and has zero return entries (F-1).
2. Set up a return for one notebook.

   **Expected:** The demo refund is 1 × EUR 12 + EUR 0 fee refund = EUR 12 (R-1, F-1).
3. Confirm the return once.

   **Expected:** The history gains exactly one row for the notebook, quantity 1, with the same EUR 12 as the preview (AC-1, R-1).
