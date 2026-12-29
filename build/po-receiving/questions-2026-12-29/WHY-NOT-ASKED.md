# PO and Receiving: nine questions checked on 29 Dec 2026, two sent to Ammar
Sent (page "PO and Receiving questions", https://claude.ai/artifact/VKwNWJD1Hv52TvJ2nmcQE7, 10:51 UTC): 157 duplicate hold and "Not A Separate Vendor Invoice" at the other location; 158 one stock part with some costs known. Direct message to Ammar 10:51 UTC (ts 1798541488.921649).

Not sent, already settled. "Seen" = seen on staging v26.52.4 on 29 Dec 2026 with throwaway records (vendor and customer "PR-LOOK …", P2-3496, P2-3498, S2-77193).
| Question | Settled by | Test text corrected in TMS on 29 Dec (tenth list, `tms-2026-12-29b/`) |
|---|---|---|
| Order Details Complete: hidden or grey, and does the window close | PRD S3-R25 and S4-R18, and the design: not shown until the PO has a saved part, grey while an added part is unsaved, the window closes after it | 10006853, 10006844 |
| Where a reversal's lines and total show | "As today" (S11-R21). Seen: Reverse undoes the invoice; no reversal document, the job is Complete again with Create Invoice | 10007149 |
| Does completing a part sale order its never-ordered parts | PRD S8-R17 (part sales keep today's flow) and "Fast POs PRD Review" 116. Seen: P2-3498 set to Complete through the app's own request with a never-ordered part, no PO was made | none (10008670 is right) |
| Message for a negative cost, and for an inactive part | "Today's own message". Seen for the cost: "Cost cannot be negative." Inactive part: code only (PartError.php:20), already in 10007348 | 10008366 |
| Does the search text on Tasks stay when the tab changes | Design: it stays (ticks clear, groups close, as the PRD says) | none; new test PR-N10-1-01 |
| Payment method for $0.00, where a credit is applied | "As today". Seen: the credit is ticked on Unpaid Invoices next to the invoice; "Make Payment" stays grey at $0.00 until a payment method is chosen | 10008242, 10007283, 10007613, 10008759, 10008777, 10008790 |
| Can Freight Item be cleared | Design: "Not set (uses the Fee Item)" can be chosen again, and the Freight line then goes out as the Fee Item | 10008791 |
