# Returns Desk · Sample regression scope

The patch changes the euro display in `money()` from `EUR 20.00` to `€20.00` for the same integer-cent input. The supplied call sites show that the change reaches the order card, refund estimate, confirmation message and history.

| Priority | Check and expected result | Reason |
| --- | --- | --- |
| **Must retest** | Open a fresh `QA-1001`, select one Ceramic mug and verify **Refund total €20.00** and **Processing fee refund €0.00**. Confirm once and check that **Return history** contains one entry for **1 × Ceramic mug** at **€20.00**. | `renderQuote()` and `renderHistory()` both call `money()`. The estimate uses `RET-AC-02` and `RET-RULE-03`. `RET-AC-03` requires the same amount in history after confirmation. |
| **Should retest** | Open `QA-1003` and check that the existing `RET-0001` shows **€6.00** without creating a return. | `renderHistory()` also formats amounts from existing records. The first check creates a new record. |
| **Can sample** | In `QA-1001`, check the mug unit price **€20.00** and order fee **€4.00**. During the first check, spot-check the confirmation message for **€20.00**. | These are additional calls to `money()`. The amount match between estimate and history takes priority in the critical flow. |
| **Defer** | Defer a full API regression run for this patch. Revisit if the currency contract, stored amounts or refund calculation also change. | The patch modifies the UI formatter and leaves the API and refund calculation outside the diff. |

One return of one mug is the minimal first pass. Add a value with nonzero cents if the demo is extended beyond the current whole-euro fixtures. Existing coverage for the changed display needs a review of the test suite.

## With only the diff

The patch confirms that `money()` formats EUR as currency in `en-IE`. The diff does not show callers or tests. If the estimate and confirmation views use it, compare the amounts shown before and after confirmation first. Confirm which views actually call the helper, then read the rule for which amounts must match. Until then, the affected screens and retest order are provisional.

## Execution evidence

In the episode’s local Chrome probe, **Refund total** showed **€20.00** before confirmation and history showed **€20.00** in one entry, `RET-0002`. This was a browser check of the first row on the training patch. The remaining rows are planned checks.
