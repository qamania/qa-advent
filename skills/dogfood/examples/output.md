# Returns exploration — sample output

This abbreviated sample is based on a browser run on 5 December 2026. A fresh run must collect its own screenshots and record its actual result. The evidence descriptions below indicate what to capture.

## Session

Target — https://qamania.github.io/qa-advent-demo/ in ordinary mode, fresh Chrome profile, 1000 × 800 initial viewport. The demo displays a test date of 1 December 2026. Goal — investigate how a previous return affects the next one.

Expected-result basis — [RET-RULE-02, RET-RULE-04 and RET-AC-01–03](https://github.com/qamania/qa-advent-demo/blob/30ee0094470d115e1cb37f8b9bc1381eac054ca0/docs/returns.md). Available units are purchased units minus confirmed returns. A confirmation records the selected quantity and the amount from the estimate.

## Exploration trail

1. The landing page offered a sample labeled QA-1003, Prior return. I opened it because it matched the goal. The order showed three purchased pens, two available, and an existing RET-0001 entry for one pen at EUR 6.00. Capture the order card and history as starting evidence.
2. The remaining quantity suggested checking the upper selectable bound. I selected Fineliner pen and inspected Quantity. Its options were 1 and 2. I selected 2 and observed a refund estimate of EUR 12.00. Capture the available options and estimate.
3. I clicked Confirm return once and waited for confirmation. The available quantity became 0, the item and confirmation controls became disabled, and the history showed RET-0002 for two pens at EUR 12.00 alongside RET-0001 for one pen at EUR 6.00. Capture the zero balance and both history entries together.

## Result

Zero defects observed in these checks. The form offered the two remaining units and recorded the same EUR 12.00 shown in the estimate. The two history entries account for all three purchased pens. The confirmation flow was repeated in another fresh profile with the same outcome.

## Limits and final state

This run covered QA-1003 through the ordinary UI. Persistence after reload, parallel tabs, and other orders were untested. Each browser profile used for confirmation ended with no pens remaining available on QA-1003. A fresh profile restores the starting sample for a repeat.
