**Manual test checklist — Partial return (QA-1001)**

- [ ] RET-AC-01 — **When** QA-1001 has no previous returns and you open it and select Ceramic mug, **then** quantity offers 1 and 2, matching the two available units.
- [ ] RET-AC-01 — **When** you select Ceramic mug and set quantity with the keyboard only and a screen reader on, **then** the quantity control is reachable without a mouse, shows a visible focus, and is announced with a text name. (STRAT-A11Y-01)
- [ ] RET-AC-02 — **When** Ceramic mug is selected and you set quantity 1 without confirming, **then** Refund total shows EUR 20.00 before confirmation, because the demo stand keeps the fee with the original order. (RET-RULE-03)
- [ ] RET-AC-02 — **When** Ceramic mug quantity 1 is selected and you read Refund total with a screen reader, **then** the amount is announced as text, not only shown as colour or an icon. (STRAT-A11Y-01)
- [ ] RET-AC-03 — **When** 1 × Ceramic mug is selected, its Refund total is noted, and you click Confirm return once, **then** Return history adds exactly one entry for 1 × Ceramic mug with the same amount as the preview.
- [ ] RET-AC-03 — **When** you reach Confirm return with the keyboard only and activate it with a screen reader on, **then** the button has a visible focus and a text name, and the new Return history entry is announced as text. (STRAT-A11Y-01)

**Coverage**

- RET-AC-01 — items 1–2
- RET-AC-02 — items 3–4
- RET-AC-03 — items 5–6

**Open questions**

- RET-AC-02 — The story mentions the handling fee but does not say how it affects a partial return. The local check uses RET-RULE-03, a demo decision. Ask the product owner which amount the preview should show for one mug.
