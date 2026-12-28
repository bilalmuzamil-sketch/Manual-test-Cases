# PO and Receiving: finish notes for the fifth test change list (28 Dec 2026)

Drafting only. Nothing was written to TMS, TestRail, Jira, Confluence, Slack or Google, and no answer page was touched.

## 1. Final counts (printed by merge.py)

| | Count |
|---|---|
| Live tests judged | 1,356 of 1,356 |
| Confirmed | 1,078 (was 1,083) |
| Changed | 271 (was 266) |
| Removed | 7 |
| New | 193 (was 202, 9 doubles dropped) |
| Released | 28 |
| Held | 14: PR-S9-55, PR-F5-5-23 to -33, PR-F5-5-40, PR-INV-090 |

merge.py: 0 problems. gate.py: 464 tests, 0 format problems, readiness exit 0 with 0 hard problems. **No readiness flag is left.**

## 2. Doubles

The nine drops and what moved into the kept tests are in COVERAGE-PROOF.md, section 2. Points that named a dropped test now name the kept one ("moved" in fixes.json).
113 look-alike pairs remain. Every pair across groups was read in full and kept because the two tests check different things. The rest are one check per report, per screen or per QuickBooks country.

## 3. Corrections in fixes.json (29 tests)

| Tests | What changed |
|---|---|
| PR-F5-1-15, PR-F5-2-14, PR-F5-1-41 | Took over a check from a dropped double |
| PR-F5-4-40 | Add Part on PO detail is a window, not a row |
| PR-INV-060, PR-S13-85, PR-S13-99 (live, were confirmed) | Credits read "Applied" or "Unapplied". PR-S13-99 had the same mistake and no note named it |
| PR-D-95 (live, was confirmed) | The button on the Tasks Add Part row is "Save". Found by the script, no note named it |
| PR-S13-134 (live, was confirmed), PR-S9-62 | Say which new staging records are needed, and that the old ones must not be used |
| PR-A2-21, PR-F5-2-11 | Also check that the last line stays (PRD Review page, answer 20) |
| PR-F5-1-50 | The Status column message and a Retry that fails again (question page, answer 87) |
| PR-F5-1-13 | No longer gives exact shares of a fixed line total. No source gives the formula, only that the shares follow the costs |
| PR-F5-1-28 | See Financial Data added to the role with Order parts |
| PR-F5-2-17, PR-S16-23, PR-A2-17, PR-F5-1-16 | A record that must show was added beside the one that must not |
| PR-S1-32, PR-S9-34, PR-S15-10, PR-F5-5-02, PR-S6-74, PR-F5-4-34 | Not comparisons: reworded to say what the tester sees |
| PR-F5-1-16, PR-F5-1-19, PR-S14-44, PR-S18-24, PR-S18-28 | Real date checks: time zone, time of day or a control record added |

The five live tests that were confirmed before keep their TMS number and folder and join the changed tests.

## 4. merge.py was extended

Its "set" reached only tests that already had a draft. It now also turns a confirmed live test into a change, and it reads "moved" (dropped test to kept test). It reports a problem if either names a test that does not exist. Nothing in out/ was edited.

## 5. Staging records needed before the feature reaches staging

These cannot be made afterwards.

| Test | Record |
|---|---|
| PR-S9-62 | Three vendor invoices 96202 from "PR-S9-62b Vendor", first saved on three different days |
| PR-S13-134 | Two vendor invoices PR-S13-134-PRE, first saved on two different days, the older one edited last |
| PR-F5-1-51 | A work order part, quantity 3, 1 received with "Receive As Order Fulfilled". The 22 Dec attempt failed with an error. If no such record can be made or found, Ammar says to skip the test |
| PR-F5-3-30, PR-F5-3-31 | Parts received under a number without the period, with pictures |
| PR-F5-5-33 (held) | A work order part received at $0.00 and invoiced |
| PR-INV-062 | Vendor invoice PR-INV-62-1 with no receiver |
| PR-INV-074 | Two of its three purchase orders are still missing |
| PR-INV-083 | "Before" pictures |

Also open: PR-S1-139 needs the end time of the "New" pill from Engineering. PR-INV-049-3 and PR-INV-063 name a "Vendor Bill Export" entry under Reports that was not found on staging. PR-F5-6-02 needs today's words for a refused negative cost. PR-F5-1-50 and PR-INV-080 need a developer to break the Accounting Hub connection.

## 6. For the coordinator

- PR-S15-S20 is only an old draft and is not live. Question page answer 118 ends it, so the draft can go.
- Rows 47, 48, 49 and 51 of the differences sheet still say "Waiting on the PO". Ammar's comment settles them (ANSWER-LEDGER.md).
- Outdated pictures are listed in part (e) of each out/NOTES file. They were left attached.
- The other worker's READER-FINDINGS.json (36 findings) appeared at the end. **None of it is applied here.** I compared only the three tests we both changed (PR-F5-1-15, PR-F5-5-02, PR-F5-2-17): that file was written on top of fixes.json, so its texts can go in without losing a check of mine. None of its findings is about a dropped double. Run merge.py and gate.py again after applying it.

## 7. Read-control lines

The readiness check prints 250 "does not show" lines. All were read as single lines, and the tests behind doubtful ones were opened. Four tests lacked something that must show and got it (section 3). The others have it in the same test, or the line describes a greyed button, a refused save or an empty list with its own message.

## 8. Not read in full

- PRD v146 and the tech plan: only the requirements the work named, found by search.
- ANSWERS-CHANGED.md: lines 1 to 100. All 197 current answers were read in full from the saved pages instead.
- The 1,078 confirmed live tests: checked by script for the mistakes the notes name, and opened only when a pair, a removal or a flag pointed at them.
- Look-alike pairs inside one group: titles only, unless a note named them.
- The new drafts: opened where a pair, flag or note pointed at them. The other worker reads all of them.
- Design: boards 9.10 and 9.11 from the notes and saved text. No picture was opened again.

## 9. After the finish notes (28 Dec 2026, coordinator)

- All 36 reader findings are in fixes.json. PR-F5-6-06 is dropped: every check in it is in PR-F5-4-20 (typed 0.00, receipt saves, no "Line cost missing", line cost $0.00).
- Unit costs on Receive Parts, the vendor invoice page and Edit Vendor Invoice were searched for in every test. 23 tests corrected to five decimals (S6-R22, question page Q34). PR-S1-12 and PR-S1-88 no longer read a sell price on Auth To Order, which has no such column; the work order is checked instead.
- Final: 1,356 live tests judged; 1,059 correct, 290 to correct, 7 to remove, 192 new (12 of them held), 14 held in all. merge.py 0 problems; gate.py 482 tests, 0 format problems, readiness exit 0. Readable list: CHANGE-LIST.md.
- Not written to TMS; waits for the QA lead's yes.
