**Manual test checklist — Partial return (QA-1001)**

- [ ] RET-AC-01 — Open QA-1001 with no previous returns and select Ceramic mug. Quantity offers 1 and 2, matching the two available units.
- [ ] RET-AC-02 — Select quantity 1. Before confirmation, Refund total shows the amount to be returned. On the demo stand, expect EUR 20.00 because the fee stays with the original order (RET-RULE-03). The story leaves the fee treatment open.
- [ ] RET-AC-03 — Note Refund total and click Confirm return once. Return history adds exactly one entry for 1 × Ceramic mug with the same amount as the preview.

**Coverage**

- RET-AC-01 — item 1
- RET-AC-02 — item 2
- RET-AC-03 — item 3

**Open questions**

- RET-AC-02 — The story mentions the handling fee but does not say how it affects a partial return. The local check uses RET-RULE-03, a demo decision. Ask the product owner which amount the preview should show for one mug.
