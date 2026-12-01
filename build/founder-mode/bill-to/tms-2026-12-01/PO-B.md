# Bill To: new questions for Chris Ward from batch B (draft, 1 Dec 2026) — NOT SENT

Format: the existing Google Sheet 1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (Rule 131): new rows at the bottom, numbered on after the
coordinator's 18 and 19, in the colour chosen for 1 Dec 2026. Sent last (Rule 66), after the QA lead has seen them. Numbers below (B1,
B2) are placeholders for the coordinator.

Checked before drafting, for each question: not already open (sheet questions 1-7, 9, 10, 12, 13, 16, 17; drafts 18, 19; the tech plan
digest's open items, rows 2, 9, 38 and 39); not settled by PRD v21, its change log, the tech plan rev 4, the stories or the design
(page 5 shows only a paid invoice; the plan was written before the 30 Nov ruling); and a manual tester must judge it.

Not asked again (already open elsewhere): digest row 38 (a payment after Change Customer on a self-billed invoice, release-day list;
batch B case NEW-B09 follows S10-R4 meanwhile) and digest row 39 (which Bill To the portal deposit-link check compares on an invoiced
work order; batch B case NEW-B13 is held on it).

## B1 — Bill To: QuickBooks, the waiting payment after its invoice is marked as exported
- Topic: Bill To: QuickBooks sync — what the Unexported report says about a waiting payment once its invoice is marked as exported
- Question: An invoice billed to someone else is held on the Unexported report (the QuickBooks customer of that name is linked to another
  ShopView customer), and its payment waits beside it with the reason "Waiting for invoice [number] to be sent to QuickBooks. It is sent
  once that invoice is." Staff then mark the invoice as exported instead of sending it. The payment stays on the report. What should its
  reason say?
  (a) The same words as before ("Waiting for invoice [number] to be sent to QuickBooks. It is sent once that invoice is.").
  (b) New words telling staff the invoice was marked as exported, so the payment must be exported or marked as exported by hand (please
      give the exact words).
  (c) Something else (please say).
  Our suggestion: (b). After the invoice is marked as exported it will never be sent, so the words in (a) would promise something that
  cannot happen and staff would wait for nothing.
- What we know: S17-R4b says "If the invoice is marked as exported instead of being sent, the payment is not sent on its own; it stays on
  the Unexported report for staff to export or mark as exported." Q2 is the only reason text the PRD gives for a waiting payment. The
  tech plan (rev 4, 27 Nov) was written before this ruling and says nothing about it.
- Where we found it: PRD Story 17 (SV-12319), S17-R4b and section 8 message Q2; change log 30 Nov 2026 ("a held invoice marked as
  exported leaves its payment for staff to handle"). Held case: NEW-B16 records the text shown until you answer.

## B2 — Bill To: Reverse on an invoice that has only a deposit applied
- Topic: Bill To: Reverse and invoice again — which message shows when a deposit, not a payment, is applied
- Question: An invoice billed to someone else has a deposit applied to it and no payment. Staff click Reverse. What should they see?
  (a) Today's refusal for an invoice with a deposit applied, unchanged.
  (b) The "Warning" window with "This invoice has been paid by [Bill To]. Delete the payment before reversing." and "Open Payments", the
      same as for a paid invoice.
  (c) A "Warning" window that names the deposit and opens the Bill To's Deposits tab (please give the words and the button).
  Our suggestion: (a). S11-N1 says Reverse is "refused as today" when anything is applied, and the new message talks about a payment and
  opens the Payments tab, where a deposit cannot be removed.
- What we know: S11-R5 says "Reverse on a paid or partly paid invoice opens the "Warning" window. When the invoice is billed to someone
  else it reads M6". S11-R6: "It opens the Payments tab of the invoice's Bill To". S11-N1: "With anything applied, Reverse is refused as
  today; staff reverse payments or deposits first." A deposit applied to the invoice can make it partly paid, so S11-R5 could be read to
  cover it. The design (page 5, "Reversing a paid invoice") shows only an invoice paid by a payment.
- Where we found it: PRD Story 11 (SV-12313), S11-R5, S11-R6, S11-N1 and section 8 message M6; design
  https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd, page 5. Affected case: 10000792 (Reverse refused while a deposit is applied) checks
  only that Reverse is refused and records the message until you answer.
