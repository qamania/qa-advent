# Returns Desk training notes

Prompt to try: “Testing QA-1001 and the return history looks odd. I attached my notes. Can you take a look and draft a bug report?”

I opened the Day 03 training scenario in Chromium. QA-1001 had an empty return history. I selected one Ceramic mug and saw EUR 20.00 in the refund preview. I quickly double-clicked **Confirm return** and got two rows. Both were still there after I reloaded the page.

| Return ID | Item | Refund shown |
| --- | --- | --- |
| RET-0003 | 1 × Ceramic mug | EUR 20.00 |
| RET-0002 | 1 × Ceramic mug | EUR 20.00 |

The partial-return acceptance criterion, `RET-AC-03`, says that confirmation should add one history entry showing the selected item, its quantity, and the same refund amount shown in the preview.

I observed this on the local training scenario. A single click produced one row. My evidence is limited to the browser’s return history.
