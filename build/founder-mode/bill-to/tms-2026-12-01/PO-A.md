# Bill To, batch A: new questions for Chris Ward (draft, worker A, 1 Dec 2026) — NOT SENT

For the existing sheet 1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (Rule 131: new rows at the bottom, numbered on after the draft's 18
and 19, in a colour not used there before). Numbered A-1 and A-2 here; the coordinator gives them their sheet numbers after merging
with workers B and C. Sent last (Rule 66), after the QA lead has seen them.

Checked first that neither is already open: sheet questions 1-7, 9, 10, 12, 13, 16, 17 (read from our copies, 1 Dec 2026), draft
questions 18 and 19, and the tech plan digest's open items (DIVERGE rows 2, 38, 39). A-1 is the digest's DIVERGE row 2, which the digest
recommended asking but no draft holds yet. Rows 38 and 39 belong to batch B (payments and the portal) and are left to worker B.
Skill 07 §6.0 checks (a)-(h) were run on both; the results are under each question.

---

## A-1 — Bill To: what the locked Bill To shows on an invoiced self-billed work order after Change Customer

- **Topic:** Bill To: Locked Bill To after Change Customer on an invoice the customer pays for itself
- **Question:** A work order for customer X bills X itself and is invoiced. Someone then uses Change Customer to move the work order to
  customer Y (allowed on an invoiced work order). The Bill To field is locked because of the invoice. What should it read?
  (a) X's name, because the invoice bills X (our suggestion: S5-R1a says the locked field shows the invoice's Bill To, and the invoice
  still names X).
  (b) "This customer", which now means Y.
  (c) Something else (please say).
- **What we know:** S5-R1a: "While Invoiced, the field shows the invoice's Bill To, even if Change Customer has since moved the work
  order's Bill To (S6-N1). After Reverse, it shows the work order's Bill To." S3-R2: "The field reads "This customer" when the customer
  pays for itself, otherwise the Bill To's name." The engineering plan reads an invoice the customer pays for itself as "self" here
  ("describe the active invoice's Bill To, like the receivable fields in D18 (NULL = self)"), which would show "This customer", and on
  this screen that now means Y, who does not owe the invoice. After Reverse both agree: the work order stays self-billed and bills Y.
- **Where we found it:** PRD v21 Story 5 (SV-12307), S5-R1a; Story 3 (SV-12305), S3-R2; Story 6 (SV-12308), S6-R1 and S6-N1;
  engineering tech plan rev 4, decision D23 (line 460). Case written to (a), waiting for your confirmation: "An invoiced self-billed work
  order moved to a new customer names the old one".
- **Checks (skill 07 §6.0):** (a) no precedence sentence in the PRD settles it; (b) our suggestion rests on S5-R1a's own words, but S3-R2
  can be read the other way, so it is not settled by the PRD alone; (c) the tech plan speaks and differs, the design does not draw this
  state, no ticket adds to it; (d) no design-library rule applies; (e) testable by hand (Change Customer on an invoiced work order);
  (f) Chris owns Story 5; (g) behaviour, not wording; (h) not a duplicate of 1-19.

## A-2 — Bill To: the Credit Hold prompt when saving Edit Work Order

- **Topic:** Bill To: Edit Work Order's Credit Hold prompt when the Bill To is on Credit Hold
- **Question:** When you save Edit Work Order on a work order whose Bill To (not its customer) is on Credit Hold, a Credit Hold
  confirmation appears, as the engineering plan describes. What should it say?
  (a) Name the Bill To, like New Work Order's N1: "… The Bill To customer, [Bill To], is on Credit Hold and the work order will not be
  able to be invoiced." (our suggestion: the same situation as New Work Order, so the same words).
  (b) Today's wording, unchanged.
  (c) Something else (please say).
- **What we know:** S7-R5a covers New Work Order only: "New Work Order's over-limit and Credit Hold prompts check the customer's saved
  default Bill To when one is set, else the customer. When they check the saved default Bill To, they name it (N1, N2); otherwise they read
  as today." The engineering plan adds Edit Work Order: "In edit mode the Credit Hold prompt (it has no `!isEditMode` check today) uses
  the work order's receivable … the over-limit prompt stays create-only as today", and it keeps the prompt text unchanged. The PRD says
  nothing about Edit Work Order, so a tester cannot judge the words.
- **Where we found it:** PRD v21 Story 7 (SV-12309), S7-R5a and §8 N1; engineering tech plan rev 4, Phase 4 (line 731). Case written
  that checks only when the prompt appears: "Edit Work Order's Credit Hold prompt follows the Bill To".
- **Checks (skill 07 §6.0):** (a) no precedence sentence; (b) no PRD sentence backs either answer; (c) the tech plan speaks to when, not
  to the words it should show after v21's N1; the design draws no Edit Work Order; (d) no design-library rule; (e) testable by hand;
  (f) Chris owns Story 7; (g) wording of a message the tester must judge, so it decides a verdict; (h) not a duplicate.

---

## Open questions the batch-A cases now wait on (for every report's "Waiting on the PO", Rule 132)

| Question | Cases held or written around it |
|---|---|
| 1 (one of two permissions) | 10000709, 10000710, 10000712 held; the both-missing cases NEW-A05 and NEW-A06 run now |
| 2 (customer's Credit Hold banner on an invoiced work order billed to a payer) | NEW-A15 held (split from 10000748) |
| 4 (where the current Bill To sits in the list) | NEW-A03 held (split from 10000659); 10000739 and 10000740 check only what all sources agree on |
| 5 (Close button on the locked Bill To toast) | "Close" removed from 10000695, 10000700, 10000711, 10000713, 10000714, 10000718, 10001733 |
| 6 (Cancel in the Bill Invoices To window) | "Cancel" removed from 10000626 and 10000628; 10001726 closes the window by any control |
| 9 (long Bill To name cut or not) | 10000686 checks only that the name stays inside the card |
| 13 (where the Credit Hold banner sits) | 10000740 no longer checks "above the lines" (10000737 keeps the PRD's page header) |
| A-1 (new) | NEW-A07 written to the PRD reading (a) |
| A-2 (new) | NEW-A17 checks when the prompt shows, not its words |

New questions: 2.
