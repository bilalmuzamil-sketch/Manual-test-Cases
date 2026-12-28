# Coverage proof for the steps taken out because of card 89 (q107)

Source: "Fast POs PRD Review", card 89, Ammar Mughamis, 28 Dec 2026: "Receive on the Purchase Orders list and on PO detail shows only to staff with Vendor and order management › Create & Edit". "There is no case to test there for staff without that right."

| Test | What was taken out | Where the behaviour is still tested |
|---|---|---|
| PR-F5-3-03 | Vendor read-only when receiving from the Purchase Orders list without Create & Edit | The screen can no longer be reached that way. The read-only Vendor stays tested from the work order in the same test |
| PR-F5-3-06 | Opening Receive Parts from Purchase Orders | Same checks, opened from the work order |
| PR-F5-3-07 | Changing the vendor from PO detail without Create & Edit | Not reachable. With the right: PR-S6-35. From Tasks and the Work Orders list: same test |
| PR-INV-073, PR-TP-A-21 | Receive offered on the list and on PO detail with Order parts only | Now checked as not offered. Receiving from the work order stays in both |
| PR-S6-86 | Return page after receiving from PO detail | Not reachable for this role. Return to the work order is tested instead |
| PR-INV-041-2 | "still listed with Receive" | Still listed; the button's absence is in PR-INV-073 |
