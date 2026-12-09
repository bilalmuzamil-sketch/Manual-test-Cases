# Bill To: new PO questions from the tech plan check (worker D, 9 Dec 2026) — DRAFT, NOT SENT

For the existing Bill To sheet https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (Rule 131: new rows at the
bottom, numbered on from 30, a colour not used there before, added to the colour guide with the date). Numbers 31-33 are provisional: the
coordinator renumbers after merging with workers A, B and C. Sent last (Rule 66), after the QA lead has seen them.

Why these three: Rule 144 puts every place where the engineering tech plan (rev 4, 24/27 Nov, built on PRD v18) says something different
from the PRD on the sheet, even when the PRD is clear. Every other difference found (TECH-PLAN-FINDINGS.md, table in section 4) was already
put to Chris Ward and answered (sheet questions 1-7, 9, 13, 21-30, the 8 Dec Slack answers) or written into a later PRD version by his ruling,
so it is not asked again. These three have never been asked.

Skill 07 §6.0 checks on each: (a) no precedence sentence in the PRD settles it; (b) the PRD sentence and the plan sentence are both quoted;
(c) the design and the tickets were read for it; (d) no design-library rule applies; (e) a tester can see the answer on screen (or, for 33,
cannot until the request is switched on, which is the point of the question); (f) Chris Ward owns the stories; (g) behaviour, not wording;
(h) not a duplicate of questions 1-30.

---

## 31 — Bill To: Change Customer on a work order that holds a deposit (release day)

- **Topic:** Bill To: Change Customer while a deposit is held — is it a change every shop will see on release day?
- **Question:** Today the Change Customer button (the two arrows at the top right of the Customer card) is greyed out on a work order that
  holds a deposit. With Bill To, the engineers make it usable on every work order and refuse the change only when it would change who is
  billed. A shop that never uses Bill To will therefore be able to change the contact, or move the work order to a customer whose Bill To
  stays the same, while a deposit is held. Is that intended?
  (a) Yes, intended. Add it to the release-day list as the 10th change. **(our suggestion: it is exactly how S6-R3 works for a shop that
      never picks a Bill To, and question 26 set the precedent of listing such a change)**
  (b) No. While a deposit is held and the customer pays for itself, Change Customer stays greyed out as today.
  (c) Something else (please say).
- **What we know:**
  - PRD v27 S6-R3: "The existing deposit block on Change Customer applies only when the change would change the Bill To."
  - PRD v27 Release day: "These are the only changes a shop can see on release day:" followed by nine items; this is not one of them.
  - Tech plan rev 4, Phase 3 (line 692): "remove `:disable="hasDeposits"` on Change Customer and its tooltip (`CustomerCard.vue:519-523`) (S6-R3)".
  - Tech plan rev 4, §1 (line 355): "Change Customer contact-only change becomes allowed", which Product answered on 24 Nov 2026 with "FYIs
    all fine as stated." That reply is in the plan, not in the PRD.
  - Design page 2 ("Change Customer while a deposit is held"): "The Change Customer button stays enabled while the deposit is held, as in
    production. The deposit no longer greys it out."
  - Our tests follow the spec for the behaviour (S6-R3) and run now: 10000700, 10000725, 10005173, 10005321. One release-day test
    ("On release day Change Customer stays available while a deposit is held", not yet in TMS) is held until you answer.
- **Where we found it:** PRD Story 6 (SV-12308) S6-R3 and §2 Release day; tech plan Phase 3 and §1 FYI; design
  https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd page 2.

## 32 — Bill To: where "Bill Invoices To" sits in New Customer

- **Topic:** Bill To: the place of the "Bill Invoices To" field in New Customer once Credit Terms and Credit Limit are there
- **Question:** When the New Customer window shows Credit Terms and Credit Limit (they come with the Credit Terms feature), where does
  "Bill Invoices To" sit?
  (a) After Credit Limit and before Sales Representative, as the PRD says. **(our suggestion; our test already follows it)**
  (b) Right after Country, as the engineering plan says, even when Credit Terms and Credit Limit show.
  (c) Something else (please say).
- **What we know:**
  - PRD v27 S2-R2: "The field sits after Credit Limit and before Sales Representative, when those fields are present (context: SV-11638 and
    SV-10890 ship separately from Bill To)."
  - Tech plan rev 4, Phase 2 (line 653): "`BillToSelect` after Credit Limit (Edit) / after Country (New — no Credit Terms there today), before
    Sales Rep". Verification ticket SV-13229: "New Customer: the field sits after Country, "(this customer)" first".
  - Design page 1 ("Bill Invoices To, empty"): ""Bill Invoices To" sits after Credit Terms and Credit Limit and before Sales Representative."
  - Credit Terms PRD (Confluence 963346440, read 9 Dec): "New Customer gets Credit Terms (prefilled with the default) and Credit Limit fields
    beside each other".
  - The plan was written when New Customer had no Credit Terms, so both may mean the same thing; the PRD is clear, so our test follows it and
    is not held: 10000642 (after Credit Limit when Credit Limit and Sales Representative show, else right after Country).
- **Where we found it:** PRD Story 2 (SV-12304) S2-R2; tech plan Phase 2; SV-13229; design page 1.

## 33 — Bill To: creating an invoice through the Public API for a Bill To on Credit Hold

- **Topic:** Bill To: Public API — can the Credit Hold refusal on invoice creation be tested?
- **Question:** The engineering plan says the Public API request that creates an invoice is switched off today and stays switched off with
  Bill To. The PRD says creating an invoice through the Public API for a Bill To on Credit Hold is refused. Will that request be switched on?
  (a) It stays switched off. S19-R10 only describes the check behind it, and nothing can be tested until it is switched on. **(our
      suggestion: it matches the reply Product gave the engineers on 24 Nov; our test stays on hold)**
  (b) It is switched on with Bill To and refuses with the Credit Hold message (please say which words the response returns).
  (c) Something else (please say).
- **What we know:**
  - PRD v27 §2 Integrations: "Creating an invoice for a Bill To on Credit Hold is refused (Story 19)." S19-R10: "Creating an invoice through
    the Public API for a Bill To on Credit Hold is refused."
  - Tech plan rev 4, §1 (line 355): "Public API invoice create is disabled today", answered by Product on 24 Nov 2026: "FYIs all fine as
    stated." Phase 4 (line 718): "echo the guard message (S19-R10; route still disabled)".
  - While the request is switched off every create is refused, so a refusal says nothing about Credit Hold. Our test 10000869 is held for
    that reason.
- **Where we found it:** PRD §2 and Story 19 (SV-12321) S19-R10; tech plan §1 and Phase 4.

---

## Every tech-plan-versus-PRD difference and the question each became (Rule 144 item 3)

| Finding | Difference (short) | Question / ruling that settles it |
|---|---|---|
| TP-01 | Locked field shows the invoice's Bill To (plan D23 before the PRD had it) | PRD S5-R1a, change log 27 Nov 2026 (Milan's tech plan sign-off follow-up 10, Chris ruling) |
| TP-02 | D23 "NULL = self" vs S5-R1a "never This customer" | Sheet question 21 (answered 2 Dec, PRD v22) |
| TP-04 | D18 side effect: payment after Change Customer goes to the original customer | Sheet question 26 (release-day item 9, PRD v22) |
| TP-05 | Deposit link on an invoiced work order: invoice's Bill To counts | Sheet question 27 (PRD v22 S16-R7) |
| TP-06 | Q11 payment on a held QuickBooks invoice; plan §1 S17-R4a "payments ... as today" | PRD S17-R4b (change log 27 Nov, sign-off follow-up 9) and Q2 (v21, 30 Nov); sheet question 23 (Q3, PRD v22) |
| TP-07 | Q1 refusal only for invoices billed to someone else | PRD v16 S17-R4/R4a (Product answer to plan Q2, 24 Nov) |
| TP-09 | New Work Order prompt copy "unchanged" vs N1/N2 | PRD v21 (Chris ruling 30 Nov) |
| TP-10 | Edit Work Order Credit Hold prompt in edit mode | Sheet question 22 (PRD v22 S7-R5b/N3), then question 28 (PRD v24: removed, no Edit Work Order screen) |
| TP-12 | Invoiced banner "reads as today" | Sheet question 2 (PRD v22 S7-N4) |
| TP-13 | Banner "page header" | Sheet question 13 (PRD v22 S7-R6) |
| TP-14 | Badges "work order's" only | Sheet question 3 (PRD v22 S7-R11) |
| TP-19 | No tie rule for Open Deposits | PRD v19 S5-R6 (Chris ruling 27 Nov); new cases drafted by worker A (NEW-S5-22, NEW-S5-23) |
| TP-20 | Change Customer enabled with a deposit, not on the release-day list | **New question 31** |
| TP-21 | D2 vs Phase 1 tests on self-billed Change Customer | PRD v19 S6-R1 (Chris ruling 27 Nov) |
| TP-22 | Bill Invoices To window: Save only | Sheet question 6 (PRD v22 S1-R4) |
| TP-23 | Current Bill To "highlighted or pinned second" | Sheet question 4 (PRD v22 S3-R3) |
| TP-24 | Toast button "Without X and Y" | Sheet question 1 (PRD v22 S5-N1/N2) |
| TP-25 | D8 names every dependent | Slack answer 4 (8 Dec, PRD v25/v26) and sheet question 29 (PRD v27) |
| TP-26 | Remove confirmation "Remove" and "Cancel" | Sheet question 7 (PRD v22 S12-R4) |
| TP-28 | Reverse warning has no deposit-only message | Sheet question 24 (PRD v22 M7) and Slack answer 5 (PRD v26) |
| TP-39 | New Customer field "after Country" | **New question 32** |
| TP-41 | Public API invoice create switched off | **New question 33** |
| TP-44 | Portal dependency S16-R2..R4, R6 vs R1..R6 | PRD v19 Story 16 release dependency (Milan's sign-off FYI) |
| TP-45 | AccountingHub owner confirms vs plan confirms | PRD S18-R2 (v16 onward) |
| TP-49 | "six" release-day items | PRD v19 and v22 (nine items) |
| TP-50 | Plan status: not ready, Q11 and D22 open, PRD v18 | PRD S17-R4b 27 Nov and v21 (Q11); SV-13498 updated 9 Dec (D22: own PR in the release before Bill To) |
| TP-51 | Phase 9 has no S15-R6 / I1 and says Internal Work Orders is not on develop | Sheet question 30 and Slack answer 1 (PRD v27); release fact (26.50.0, 10 Dec) for worker A |

No Bill To question is open on the sheet today (questions 29 and 30 answered 8 Dec); after these three are sent, questions 31-33 are the
"Waiting on the PO" list for Bill To (Rule 132).
