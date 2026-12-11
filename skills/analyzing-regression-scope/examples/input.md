# Returns Desk · Review a shared price formatter

Give the agent this file and [the diff](returns-currency-diff.txt). Ask it to use `analyzing-regression-scope`.

> Look at this diff. What should I retest first in the returns flow, and why?

## Change and intent

[QA Advent demo PR #1](https://github.com/qamania/qa-advent-demo/pull/1/files) proposes displaying euro amounts as `€20.00` instead of `EUR 20.00`, keeping the amount and two decimal digits. The attached patch comes from the demo PR. The critical flow is previewing and confirming a partial return.

## Code context

In [src/ui/main.ts at the demo commit](https://github.com/qamania/qa-advent-demo/blob/c009ed992c7f3bbe7e83af883aac4e0279fd655b/src/ui/main.ts), the same `money()` helper appears in these paths.

| Caller | Values displayed |
| --- | --- |
| `renderOrder()` | Item unit price and order processing fee |
| `renderQuote()` | Merchandise, processing fee refund and refund total |
| `confirmReturn()` | Refunded amount in the confirmation message |
| `renderHistory()` | Refunded amount in a confirmed return record |

## Rules and fixtures

- `RET-AC-02` requires showing the refund amount before confirmation.
- `RET-AC-03` requires one history entry for the selected item and quantity, with the same refund amount shown before confirmation.
- `RET-RULE-03` keeps the original order’s EUR 4.00 fee and refunds the item price times quantity. In a fresh `QA-1001`, two mugs are available at EUR 20.00 each and the return history is empty.
- `QA-1003` starts with return `RET-0001` for one pen at EUR 6.00. [Returns rules and fixtures](https://github.com/qamania/qa-advent-demo/blob/c009ed992c7f3bbe7e83af883aac4e0279fd655b/docs/returns.md)

For a diff-only comparison, give the agent only [the patch](returns-currency-diff.txt) and the question above. Use a chat without the demo repository in its workspace so the missing context is meaningful. Compare the output with the [sample analysis](output.md) after the run.
