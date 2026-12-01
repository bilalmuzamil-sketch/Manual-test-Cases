# Bill To currency check (V1), 1 Dec 2026 — what changed since our 14 Nov pass and what it touches

Reading coverage (Rule 119): PRD Confluence 1003585538 as of 30 Nov 2026 23:28 (v21, 61,766 characters) read; the full diff against our
14 Nov copy (202 lines) read 100%; change log read. Design 1796113750-b233: every file compared by sha256; changed boards and the cover read
in full; changed tool files read as diffs; 30 new/changed pictures transcribed (PICTURES-TRANSCRIBED-2026-12-01.md). Jira: epic SV-12289,
19 stories (updated 24-27 Nov) and 10 verification tasks SV-13228..SV-13236, SV-13498 read in full (66,289 characters). Loom "Bill To
Kickoff" (Chris Ward, 30 Nov, 11 min) transcript read in full. Slack #fs-bill-to since 13 Nov read (3 messages). Question sheet read.
NOT READ: the engineering tech plan (powertools.shopview.com md-viewer 3a093aac…, needs a Google sign-in) — asked of the QA lead.

## Source changes and the cases they touch (affected.json lists every case and why)
| # | Change (PRD v16-v21 unless noted) | Our cases | New cases needed |
|---|---|---|---|
| 1 | Story 8 rewritten: the "Service For" band is gone; the address row reads Customer, Bill To, Remit Payment To (S8-R1..R10, S8-N1..N3); design page 4 re-rendered 19/25 Nov | S8 (19), design cases on page 4, release-day and data cases naming the band | Customer block on modern and legacy; middle block centered on legacy; legacy heading "Remit Payment To" (S8-R7, also a release-day item); self-billed unchanged (joined box); no Customer block on pre-release invoices; legacy add-only (S8-N3) |
| 2 | Payer's Invoices tab column renamed "Customer" (was "Service For"), name as saved on the invoice (S10-R6, S10-N1); design p5 reshot | S10, design cases on p5 | — (rewrite) |
| 3 | Reverse a paid invoice: "Warning" window, M6 when billed to someone else, "Open Payments" beside "Close", users without permissions see "Close" only (S11-R5..R7; design p5 new row; release-day item) | S11 | 3-4 new (M6, self-billed message + Open Payments, Open Payments lands on Bill To's Payments tab, no-permission Close only) |
| 4 | Invoice saves the Bill To phone for every invoice after release, self-billed too; pre-release invoices print the current phone (S7-R1a; release-day item); legacy Bill To block prints no phone (S7-R1) | S7, REL | 2 new (phone kept after a phone change; pre-release invoice prints current phone) |
| 5 | Over limit: the work order's "Over limit" badge measures the Bill To, no new warning at invoice creation (S7-R5); New Work Order prompts check the saved default Bill To and name it (S7-R5a, messages N1, N2) | S7 | 2 new (N1, N2) |
| 6 | PO required on the Bill To: "Customer PO is required." (S7-R4) | S7 | — |
| 7 | Locked field while Invoiced shows the invoice's Bill To; after Reverse the work order's (S5-R1a); Open Deposits tie opens the first customer A to Z (S5-R6) | S5 | 2 new |
| 8 | Change Customer rules apply in every status; a self-billed Invoiced document stays self-billed (S6-R1, S6-N1) | S6 | 1 new |
| 9 | Invoice email pre-ticks the contact whose Department is Billing with an email, else the first A to Z with an email; none → nothing ticked (S9-R2, S9-N2) | S9 | 1 new (no contact with email) |
| 10 | Asset Work Orders tab "Bill To" column: any work order in the list counts, not only loaded rows (S14-R6) — settles our question 14 | S14 | — |
| 11 | QuickBooks: the same-name refusal only for invoices billed to someone else; other documents sync as today; a payment on a held invoice waits with reason Q2 (S17-R4, R4a, R4b) | S17 | 2-3 new (tester-runnable only with a QuickBooks sandbox; else held) |
| 12 | AccountingHub: format kept; the customer named is the Bill To (S18-R2) — settles our question 15 | S18 | — |
| 13 | IBS: estimate prints the current Bill To's remit-to (S19-R1a); CSV "Customer" = Bill To's current name, "Service Customer" = name saved on the invoice (S19-R5, R6); Public API "bill_to" block names the Bill To (S19-R7, KD-API) | S19, API | 1-2 new |
| 14 | Field position: after Credit Limit, before Sales Representative, "when those fields are present" (S2-R2) | S2, S1 | — |
| 15 | Story 15 ships with Bill To only if Internal Work Orders is in; Story 16 portal dependency now S16-R1..R6; S16-E1 accepted race | S15, S16 | — (S16-E1 not manually testable) |
| 16 | New error-handling lines (Pays for list fails, search fails, Customer filter options fail) | — | none: a tester cannot force a failure (QA lead 10 Nov: not in TestRail) |
| 17 | Status "Ready for development 2026-11-27" | every case's From line | — |

Stories SV-12303..SV-12321 (24-27 Nov) still carry some v15 wording (S6-N1, S7-R5, S9-R2, S16 dependency, S17-R4, S18-R2, S19-R5); the PRD
(30 Nov) is newer and Chris's Loom says "the PRD wins" — cases follow the PRD; the stale story lines are recorded in
sources/STORIES-VS-PRD-v21-2026-12-01.txt.

## Question sheet (Chris)
Settled by PRD v21: question 8 (legacy prints no phone, S7-R1), 14 (any work order in the list, S14-R6), 15 (AccountingHub format kept,
S18-R2). Question 16 is about the column now named "Customer"; S10-N1 still says "before any search" only — still open (wording to update).
Still open: 1-7, 9, 10, 12, 13, 17.

## Totals
146 of 383 library cases flagged (28 of them held); 237 confirmed (every quote word for word in v21, no changed rule, no changed picture).
New cases: about 20-25. TestRail is locked (503 "TestRail Instance Locked") — nothing can be read or written there until it is unlocked.
