# Worker brief: apply Chris Ward's 2 Dec 2026 answers (Bill To named set + Location Logos doc corrections)

## Why (QA lead, 2 Dec 2026)
Chris answered every question on both sheets. Bill To: QA lead chose **"Named set + new cases (Recommended)"**. Location Logos: QA lead chose
**"Update Mudassir's doc (Recommended)"**. **You only READ and DRAFT. No writes to TMS, Jira, Slack, Google or any artifact; no git; never read
or print anything in /tmp.**

## Read first, in full
1. `build/skills/TOKEN-DISCIPLINE-CHARTER.md`; `build/LESSONS-REGISTER.md`.
2. `build/rules/RULES-61-96.md`: Rules 57, 113, 114, 117 (14th-17th amendments: TMS shape, no quotes/design-reference sections, per-case names,
   exact permissions), 130 (a ruling closes the design-version case: release it or remove it), 134 (a changed case is rewritten top to bottom),
   135, 136, 137, 138, 141.
3. Answers: `build/founder-mode/bill-to/po-answers-2026-12-02/CHRIS-ANSWERS-2026-12-02.md` and
   `build/location-logos/po-answers-2026-12-02/CHRIS-ANSWERS-2026-12-02.md`.
4. Bill To PRD v22 in full: `build/founder-mode/bill-to/sources/CONFLUENCE-1003585538-v22-read-2026-12-02.md`, and the diff
   `.../sources/PRD-DIFF-v21-to-v22-2026-12-02.txt` (every line).

## Part A — Bill To (TMS folder 10000025; every case was written 1 Dec from `build/founder-mode/bill-to/tms-2026-12-01/FINAL-DRAFTS.json`)
- The named set: `build/founder-mode/bill-to/po-answers-2026-12-02/NAMED-SET-2026-12-02.json` (111 TMS ids, grouped by the answer that may touch
  them). Find each case's current text in FINAL-DRAFTS.json (`tms_id`, or for cases created 1 Dec map the key through
  `tms-2026-12-01/write-result-2026-12-01.json` "created"). Read every one in full.
- For each: **CONFIRMED** (still right against v22 and the answers: no change) or **CHANGE** (rewrite the whole case top to bottom, Rule 134,
  keeping the same shape, names and data where still right) or **DELETE** (a held design-version case whose design lost, e.g. "Bill To list puts
  the current Bill To second" (Q4), "Legacy Customer block prints its last address line as drawn" (Q19), "Bill To lock toasts carry a Close
  button" (Q5: neither design nor old spec won, so the as-built answer goes into the PRD-version cases and this case goes), with the reason).
  A held case whose side won is released: rewritten to the ruling, AUTOMATION line becomes
  `AUTOMATION: Not available on Build to test Yet - Last checked 12/2/2026`. Cases you change get that line too.
- **NEW** cases for v22 behaviour no case covers: S3-R3 (current Bill To listed second when not in the first 50), S3-R10 (long name ends in
  "...", full name on hover and on tap), S7-R5b/N3 (Edit Work Order Credit Hold prompt, plus the self-billed control reading as today),
  S7-R11 on a part sale (Credit Hold and Over Limit badges describe the payer), S8-R3a (province and postal code never split, modern and
  legacy, every block), S11-R5a/M7 (Reverse with only deposits applied; Open Deposits opens the Bill To's Deposits tab; a user without the
  permissions sees Close only; with a payment too, M6), S17-R4b/Q3 (reason after marked as exported), the 9th release-day item (a payment
  after Change Customer on a self-billed invoice settles on the account that owes it), Q10 (the page itself never scrolls sideways),
  Q12 (the whole upward list is readable and clickable). Before adding one, check no existing Bill To case in FINAL-DRAFTS.json already covers it.
- Same case shape as FINAL-DRAFTS.json; record names "BT-…" unique to the case; refs = ticket + codes. Rule 141 for release-day items.

## Part B — Location Logos (Mudassir's doc only; nothing in TMS changes)
In `build/location-logos/tms-2026-12-01/REVIEW-A.json` and `REVIEW-B.json` change only these draft rows (they are corrections of Mudassir's cases):
- LL-A-28, LL-A-29: expected results use Chris's exact words (lost connection "Network Error" shown 10 seconds; server too slow "The server
  took too long to respond" with "The request may still be finishing — check whether it went through before trying again."; server error
  "Ooooops! An error occurred" with "Contact support for more information"), and the saved logo stays. Use only failures a tester can cause by
  hand (turning the network off); say which of the three a tester can reach and keep the others out of the steps.
- LL-B-15, LL-B-50, LL-B-63: released per answer 3 (existing part sale credits only; "location of the invoice it credits" is a developer check):
  held false, AUTOMATION line as above, text adjusted to the answer.
- LL-B-57, LL-B-77: no manual case (answer 4: no way to delete a location in the app): set verdict to stay CORRECT but add `"no_manual": true` and
  rewrite their doc_row "changed" to say the check moves to the developers per Chris's answer 4. Update each touched row's doc_row.

## Output
- `build/founder-mode/bill-to/po-answers-2026-12-02/UPDATE-2026-12-02.json`: list of entries in FINAL-DRAFTS.json's schema with action
  update / create / delete / confirmed (confirmed: just key, tms_id, reason), plus for each update/create/delete a "why" (the answer and the v22
  code). Gates: one action per step, a "Step N:" result per step, title ≤ 80 with no semicolons, no Blocked line, no "<", refs present.
- REVIEW-A.json / REVIEW-B.json edited in place (only the 7 rows).
- Reply (short): counts confirmed/changed/deleted/new for Bill To, the 7 Location Logos rows done, anything unclear.
