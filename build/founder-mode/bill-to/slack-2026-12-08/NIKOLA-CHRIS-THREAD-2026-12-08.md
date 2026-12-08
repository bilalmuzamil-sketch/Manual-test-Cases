# Bill To: Nikola Milosevic's questions and Chris Ward's answers (#fs-bill-to-ship-to, 8 Dec 2026)

Read 8 Dec 2026 with the Slack search tool (read-only), and pasted by the QA lead the same day. Channel C0CMD090CSH.
Question: Nikola Milosevic, ts 1796674112.367179 (2026-12-08 00:08 +04). Answer: Chris Ward, ts 1796675233.346709 (2026-12-08 00:27 +04).
Bill To PRD page 1003585538 last modified 2026-12-07T20:35Z (after v24 of 2 Dec).

1. Making a payer internal (S15-R4 does not cover a customer that becomes internal after it was picked). Built (A): refuse with
   "<Name> is the Bill To for other customers or open work orders. Remove it as their Bill To before making it internal."
   Chris: "A as built. Refuse with the message; it's rare and the message tells them exactly what to fix."
2. The "Change" link next to Bill Invoices To on the customer page (S1-R2). Chris: "A, keep both. Ship To has the same "Change" link on
   that card, so they stay consistent."
3. Putting a payer on Credit Hold (Edit Customer or Credit Terms → Move Customers): no warning about work orders billed to it. Chris: "A,
   no warning. Same as Credit Hold today, and the banner on each work order explains it."
4. D8 names at most three customers: "This customer is the default Bill To for A, B, C and 77 more. Remove it from those customers first."
   The window below still links every dependent. Chris: "agreed. I'm updating the PRD message table now so QA tests the same text."
5. M7 (S11-R5a): new text "This invoice has a deposit from [Bill To] applied. Reverse the payment that applied it before reversing." with
   "Open Payments" (the Payments tab, as M6). The deposit stays on the payer's account. Chris: "agreed, go ahead ... It's going into the PRD too."

## Sheet answers 29 and 30 (Chris Ward, read 8 Dec 2026; Bill To PRD edited 2026-12-08T13:12Z, version 27)
29. "(a) A to Z by customer name, the same order as the window's links, for any number of customers. Added to message D8 in PRD version 27."
30. "(a) Refused while it is someone's saved default Bill To, or the Bill To on an open work order or open part sale. Allowed when it is the
    Bill To only on invoiced work orders, since each invoice keeps its Bill To. PRD version 27: new S15-R6 and message I1, "[Name] is the Bill
    To for other customers or for open work orders or part sales. Remove it as their Bill To before making it internal." Nikola adds the
    open part sale check and the new wording."
