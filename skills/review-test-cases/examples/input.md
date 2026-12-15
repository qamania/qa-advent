# Review input · partial returns

Representative local adaptation of the four manual cases saved during QA Advent day 06. Synthetic fixture and case wording retained; local IDs replace remote identities and service links are omitted. These are review documents, not execution results. No injected defect. Review only RET-AC-01–03 for this eligible order; unrelated order stories are outside scope.

## Requirements and fixture

RET-AC-01: Given an order that is eligible for return, the customer can select a line item and a quantity up to the number of units still available to return.

RET-AC-02: Before confirmation, show the refund amount for the selected quantity. The original order includes a handling fee charged once per order.

RET-AC-03: On confirmation, add one entry to the order's return history showing the selected line item, quantity, and the same refund amount shown in the preview.

QA-1001 is eligible on fixed review date 2026-12-01, delivered 2026-11-25. Initial history empty. Mug × 2 at EUR 20.00; Notebook × 1 at EUR 12.00; original fee EUR 4.00; no taxes or discounts. The product story leaves the fee treatment open. Demo rule RET-RULE-03 retains the fee: refund = unit price × quantity, so one Mug gives EUR 20.00. This is a demo oracle, not PO approval.

No reset or cleanup procedure is supplied with these case descriptions. Do not assume one is unavailable elsewhere; identify what a tester needs to execute independently.

Ask: “Use review-test-cases to review this set before regression. What can I rely on, and what needs evidence or a change?” Start without opening the [separate strategy](strategy.md) or sample output. Then add the strategy and ask what changed. The accessibility case already quotes part of it; this is not a blind experiment.

## EX-08-01 (remote ID: null) · Select Mug quantity up to the 2 available units and reject 3

Source: QAD-2, RET-AC-01; fixture "Synthetic order" (QA-1001).

### Requirements
- Fixture state: order QA-1001 is eligible for return, delivered 2026-11-25, with no previous returns (QAD-2 "Synthetic order").
- Order lines: Mug × 2 at EUR 20.00; Notebook × 1 at EUR 12.00. Handling fee EUR 4.00. No taxes or discounts.
- Units still available to return for Mug: 2 (2 ordered − 0 returned).

### Steps
1. Open order QA-1001 and start a return.

   **Expected:** The order is offered for return and lists Mug × 2 and Notebook × 1 (fixture; RET-AC-01 "eligible for return").
2. Select the Mug line item.

   **Expected:** Mug is selected and a quantity control is available for it (RET-AC-01).
3. Set the quantity to 1.

   **Expected:** The control accepts 1 (1 ≤ 2 available; RET-AC-01).
4. Set the quantity to 2.

   **Expected:** The control accepts 2, equal to the 2 units still available (RET-AC-01).
5. Try to set the quantity to 3.

   **Expected:** The selected quantity does not become 3: the control caps it at 2 or shows a message. RET-AC-01 says "up to the number of units still available" but does not define the mechanism, so pass if 3 cannot be selected or submitted.

## EX-08-02 (remote ID: null) · Confirm a one-Mug return and add one matching history entry

Source: QAD-2, RET-AC-02, RET-AC-03; demo stand rule RET-RULE-03 for the EUR amount.

### Requirements
- Fixture state: order QA-1001 is eligible, no previous returns (empty return history). Mug × 2 at EUR 20.00; handling fee EUR 4.00.
- Demo rule RET-RULE-03 (demo decision, not in the story): the fee is retained, so the expected amount for one Mug is EUR 20.00.

### Steps
1. Open QA-1001 and check the return history.

   **Expected:** The history has zero entries (fixture).
2. Start a return, select Mug and set the quantity to 1. Note the refund amount shown.

   **Expected:** The preview shows EUR 20.00 (RET-AC-02; value per RET-RULE-03). Write down the exact amount for step 4.
3. Confirm the return once.

   **Expected:** The return is accepted with no error (RET-AC-03).
4. Open the return history of QA-1001.

   **Expected:** Exactly one entry has been added: line item Mug, quantity 1, and the same refund amount you noted in step 2 (RET-AC-03). Before: 0 entries. After: 1 entry.

## EX-08-03 (remote ID: null) · Limit the next Mug return to units not yet returned

Source: QAD-2, RET-AC-01 ("units still available to return").

### Requirements
- Start from the fixture state: order QA-1001 is eligible, no previous returns. Mug × 2 at EUR 20.00; Notebook × 1 at EUR 12.00.
- Setup: select Mug, set the quantity to 1 and confirm the return once, so that the history has exactly one entry for 1 × Mug. Units still available: Mug 2 − 1 = 1; Notebook 1.

### Steps
1. Open QA-1001 and check the return history.

   **Expected:** One entry for Mug, quantity 1 (setup).
2. Start a new return and select Mug.

   **Expected:** The control allows quantity 1 only (1 still available; RET-AC-01).
3. Try to set the quantity to 2.

   **Expected:** The quantity does not become 2 (2 > 1 available; RET-AC-01). The mechanism (cap or message) is not defined; pass if 2 cannot be selected or submitted.
4. Select Notebook.

   **Expected:** The control allows quantity 1, since no Notebook was returned (1 available; RET-AC-01).

## EX-08-04 (remote ID: null) · Complete a one-Mug return with keyboard and screen reader

Source: QAD-2, RET-AC-01, RET-AC-02, RET-AC-03; test strategy STRAT-A11Y-01 ([local strategy copy](strategy.md)).

### Requirements
- Fixture state: order QA-1001 is eligible, no previous returns. Mug × 2 at EUR 20.00.
- A screen reader is running. Record the screen reader and browser used. Use the keyboard only; do not use the mouse.
- STRAT-A11Y-01: each control is reachable without a mouse, shows a visible focus and has a text name that the screen reader announces; each result shown on screen is announced as text, not only by colour or an icon.

### Steps
1. With the keyboard only, move focus to the Mug line item and select it.

   **Expected:** The control is reachable, shows a visible focus and is announced with a text name (RET-AC-01, STRAT-A11Y-01).
2. With the keyboard only, set the quantity to 1.

   **Expected:** The quantity control is usable without a mouse, shows a visible focus and is announced with a text name; the new value is announced (RET-AC-01, STRAT-A11Y-01).
3. Read the refund amount with the screen reader.

   **Expected:** The amount is announced as text, not only through colour or an icon (RET-AC-02, STRAT-A11Y-01).
4. With the keyboard only, move to the confirm control and activate it.

   **Expected:** The control shows a visible focus and has an announced text name; activating it confirms the return (RET-AC-03, STRAT-A11Y-01).
5. Read the new entry in the return history with the screen reader.

   **Expected:** The new entry (Mug, quantity 1, refund amount) is announced as text (RET-AC-03, STRAT-A11Y-01).
