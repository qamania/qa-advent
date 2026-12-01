# Requirements review — RET-01

Scope covers RET-AC-01 through RET-AC-03 and synthetic order `QA-1001` in the [supplied story](input.md).

## Handling fee treatment is undefined for a partial return

**Evidence.** RET-AC-02 says, “Before confirmation, show the refund amount for the selected quantity. The original order includes a handling fee charged once per order.” It leaves open whether the original handling fee changes the refund on a partial return.

**Impact.** For one mug, refunding the item price gives EUR 20.00. If the full original fee is refunded with the first return, the preview shows EUR 24.00. QA can check that the preview and history match, and needs the fee rule to check whether the amount in RET-AC-02 and RET-AC-03 is correct.

**Question for the product owner.** When a customer returns one item, how should we account for the original handling fee in the refund, and what amount should the preview show for one mug from `QA-1001`?
