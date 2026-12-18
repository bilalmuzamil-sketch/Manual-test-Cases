# SV-14445 — why the Bill To suite missed it, how to stop it happening again, and the same gap in Ship To

Date: 18 Dec 2026. Squads: **Bill To** (epic SV-12289) and **Ship To** (epic SV-13430).
Ticket: SV-14445 "Bill To – Invoice creation silently fails when the discount warning is confirmed while Bill To is saving"
(Bug, In Progress, created 17 Dec 2026).

## 1. What the bug needs

1. A completed work order whose discount is large enough to bring up the over-discount warning.
2. Click Create Invoice.
3. Change the Bill To while the warning is opening. The Bill To saves the moment it is picked (Bill To PRD v35, S3-R5).
4. Click Continue before that save finishes.

What happens: the warning closes, no invoice is made, and no message appears.

It needs three things together: **(a)** an action started while an immediate save is still running on the same page, **(b)** a dialog that belongs to another feature but sits on the same path (the over-discount warning is Discounts PRD S6-R12, `OverDiscountWarningDialog`, opened from `Invoice.vue`), and **(c)** a failure that shows no message.

## 2. Why we missed it (sources read in full: Bill To PRD v35, tech plan 9 Dec, 372 live cases)

| # | Cause | Evidence |
|---|---|---|
| 1 | **We sorted timing problems into "not testable".** The tech-plan digest put the row-lock race (NFR-004) under "concurrency internals, only their effects are testable", and marked S16-E1 "A timing race a tester cannot cause. NOT_TESTABLE". We only tested races that need **two browser tabs**. A race on **one page** that a person can cause by clicking quickly (act before a save ends, confirm a dialog during a save, click twice) was never treated as its own kind of case. | `currency-2026-12-01/TECH-PLAN-DIGEST.md` rows 75, §5 L306, L319. Two-tab cases exist: C10000715, C10000716, C10000742, C10005329, C10005330, C10000693. No case acts during a save on the same page. |
| 2 | **We read only the Bill To PRD's own dialogs.** The over-discount warning comes from another feature's PRD but sits on the Create Invoice path that Bill To changes. Nothing made us list **every dialog, prompt and gate already on a path the new feature touches**. | 0 of 372 Bill To cases mention a discount. `Invoice.vue:669` gates finalize/invoice on `excessCreditAmount` before creating the invoice. |
| 3 | **The tech plan warned us and we did not turn the warning into a case.** It says the create-invoice request "has no catch today" (line 729), that Bill To change and invoice creation must "serialize … so … invoice-vs-change races resolve deterministically" (NFR-004, line 332), and it lists the "deposit vs Bill To change race" (line 773). We used those lines only as background. | `sources/TECH-PLAN-Bill-To-2026-12-09.md` L332, L729, L773. |
| 4 | **No check says "every failure shows a message".** Rule 147's five checks do not include a silent failure. The PRD's own words were enough for an expected result: "If the save fails, the app's standard error toast shows and the field keeps its previous value." (S3, line 260), and server refusals show the standard error toast (line 782). | Bill To PRD v35. |

In short, the sources did not mention this exact scenario, but they gave us everything needed to find it: an immediate save, a create-invoice path with an existing dialog on it, and a tech plan that said this path had no error handling and a known race.

## 3. Proposed prevention (to be recorded only once the QA lead approves, Rule 72)

Add a **sixth and seventh check to Rule 147** (zero bug leaks), plus a step in skill 01 and in skill 15 §1d, for every new feature and every update pass:

- **Check 6: timing on one page.** For every action that saves at once (pick, toggle, inline edit) and every action that starts a process (Create Invoice, Create Deposit, Change Customer, Print, Split, Reopen, Save), write cases for what a person can do by acting quickly on the same page:
  - starting the next action before the save finishes;
  - confirming or cancelling a dialog while a save is running;
  - clicking the same button twice;
  - picking two values one after the other.
  Expected result: the last saved value wins, or a message says why not. Never nothing. "A tester cannot cause it" may be used only for a window no person can hit by hand, and needs the QA lead's agreement.
- **Check 7: no silent failure.** Every action in the suite has a case where it fails or is refused. The expected result is the PRD's error message or standard error toast, and the page keeps its previous state. A tech-plan line such as "no catch", "race", "lock", "serialize", "retry" or "409" is mined into a case or a PO question, never left as background.
- **Path map (skill 01 step).** For each flow the feature changes, list every dialog, warning, prompt and gate that already sits on that flow, from **any** PRD or the ShopView repo's labels (for example, the over-discount warning, Credit Hold prompts, the over-limit prompt, the "customer changed" refusal). Each one gets at least one case that combines it with the new feature.
- **Tool:** extend `build/testing-tools/tester_readiness_check.py`, or add `timing_coverage_check.py`, to fail a suite that has an immediate-save rule or a process action with no "before the save finishes" case and no failure case.

## 4. Ship To has the same gap (PRD v29 63,729 bytes, tech plan 9 Dec 206,089 bytes, 412 live cases)

| Ship To source | What it sets up | Ship To cases today |
|---|---|---|
| S5-R3 "Picking a saved address or the customer's own row saves at once." | Immediate save on the work order / part sale card | Timing on the same page: **0** ("while", "before it finishes", "twice": 0 matches) |
| S9-R4/R5, S9-N3/N4 | A Ship To change can change the document's tax and show a toast | No case changes the Ship To and then invoices or prints straight away |
| PRD line 57 "Create the invoice — The invoice keeps a copy of the Ship To" | Create Invoice copies the Ship To and its tax | 0 cases combine a Ship To change with the over-discount warning, or with a Create Invoice started before the save ends |
| PRD line 332 "If a save fails, the app's standard error toast shows and the field keeps its previous value." | A failed card save shows a message | 1 case |
| Tech plan D19 / L635 / L994 "row-lock → refresh → re-assert race check", "race (invoiced between check and lock)" | Server race checks | 2 two-tab cases (C10005604, C10005629). No same-page cases |
| S8 Change Customer resets the Ship To; S12-R3 log entries | Change Customer during a Ship To save | 0 |

### Candidate new Ship To cases (requirements only, nothing written yet)

| Id | Case | Expected from | Needs a PO question? |
|---|---|---|---|
| ST-T1 | Pick a Ship To with its own tax, then click Create Invoice before the card finishes saving → the invoice shows the new Ship To and its tax, or a message explains. Never nothing | S5-R3, PRD line 57, S9-R1 to S9-R5, line 663 | Yes: which value the invoice must take (PRD is silent on order) |
| ST-T2 | Create Invoice brings up the over-discount warning, the Ship To is changed while it opens, Continue is clicked before the save ends → an invoice is made with the saved Ship To, or a message shows | Same as ST-T1, plus Discounts S6-R12 | Yes (same question) |
| ST-T3 | Pick Ship To A, then Ship To B straight away → the field shows B, the tax is B's, and the toast matches the final tax | S5-R3, S9-R4, S9-R5, S9-N4 | Yes: one toast or two |
| ST-T4 | Change the Ship To, then click Print before the save ends → the printout shows the new Ship To | S5-R3, S11-R1 onward | Yes (order) |
| ST-T5 | Change the Ship To, then open Change Customer before the save ends → the Ship To resets as S8-R4 says, with one log entry | S8-R4, S9-N5, S12-R3 | No |
| ST-T6 | Double-click a saved address in the picker → one change, one log entry, one toast | S5-R3, S12-R3, S9-R4 | No |
| ST-T7 | A Ship To change is refused on the card (for example the document was invoiced in another tab a moment ago) → the standard error toast shows and the field keeps its previous value. Never silent | line 332, line 663 | No |

### Candidate new Bill To cases (from SV-14445 and its siblings)

| Id | Case | Expected from |
|---|---|---|
| BT-T1 | SV-14445 itself: over-discount warning, Bill To changed while it opens, Continue before the save ends → the invoice is made with the saved Bill To, or a message explains | SV-14445 Expected; PRD S3-R5, line 260, line 782 |
| BT-T2 | Change the Bill To, then click Create Invoice before the save ends (no warning) | S3-R5, S7-R9/R10, NFR-004 |
| BT-T3 | Change the Bill To, then click Create Deposit before the save ends | Tech plan L773, S3-R5 |
| BT-T4 | Change the Bill To to a customer on Credit Hold, then click Create Invoice before the save ends → the Credit Hold message (M2) shows, no invoice | S7-R8, S7-R9 |
| BT-T5 | Double-click Create Invoice right after a Bill To change → one invoice | NFR-004 |

All of these would go into the suite's normal folders and runs (Bill To run 62, Ship To run 70), union only, after the Rule 142 photos, and only with the QA lead's go-ahead.

## 5. What was done (18 Dec 2026, QA lead's answers)

- Rule 147 amendment recorded, PERMANENT: checks 6 (timing on one page) and 7 (no silent failure, tech-plan risk lines mapped), PATH-MAP.md,
  `build/testing-tools/timing_coverage_check.py`; skill 01 §5a, skill 15 note, CLAUDE.md line, lesson L-29.
- Bill To: C10006545 (BT-T1, SV-14445 itself, expect fail), C10006546 (BT-T2), C10006547 (BT-T3), C10006548 (BT-T4), C10006549 (BT-T5); run 62.
  Footer on SV-14445 (Rule 128).
- Ship To: C10006550 (ST-T1, q30), C10006551 (ST-T2, q30), C10006552 (ST-T3, q31), C10006553 (ST-T4, q32), C10006554 (ST-T5), C10006555
  (ST-T6), C10006556 (ST-T7); run 70. Questions 30-32 on the Ship To question page.
- Both suites: PATH-MAP.md and TECH-PLAN-RISK-MAP.json written; the coverage check passes on both.
