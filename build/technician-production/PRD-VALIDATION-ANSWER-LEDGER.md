# PRD validation answer ledger - FM - Sales by Technician (Rule 156)

Answers of Chris Ward, 25 Dec 2026, on the PRD Review page (q1-q11, t1-t9) and on our question page (15-20). Written to TMS 25 Dec 2026; new tests carry their C-number.

| Answer | Choice | What was decided | Tests |
|---|---|---|---|
| q1 | A | Accept the difference until Multi-location ships. S4-R20 will name it as a third known difference: it only affects shops with locations in different time zones. Sales By Customer stays as it is until its planned change (Multi-location, 7-R32). | S4-19 (changed) |
| q2 | B | Count it in full, so the hours keep matching Technician Efficiency, and mark it. A line with a clock-in of 24 hours or more gets the same "Forgotten" tag that Timesheet Activities uses. S4-E2 will say so, and the build will be changed to match. | S4-24 (changed), S6-31 (C10008069), S6-32 (C10008070), D-103 (C10008088) |
| q3 | A | Intended, both for entries still open after 24 hours and for entries clocked out after 24 hours or more. Each of those rows gets the "Forgotten" tag and "Not counted", as on Timesheet Activities. S11-E1 will say so and will say that this changes today's totals. The build will be changed to add the marks. | S11-22 (C10008085), S11-23 (C10008086), D-104 (C10008089) |
| q4 | A | Intended. Totals and WO Hours count only the hours inside the date range, as on Timesheet Activities. The row still shows the whole clock-in. The PRD will say this changes today's totals. | S11-21 (C10008084) |
| q5 | A | A running clock counts up to now, until it has been open for 24 hours, as on Timesheet Activities. The build already does this. S11-E1 will be reworded. | S11-18 (changed) |
| q6 | A | Both rights are needed, as on Sales By Customer, and the line must be at the signed-in location. Otherwise the number is plain text. S6-R15 and S6-N2 will say so, and the build will be changed to match. | S6-13, S6-18, S6-19 (changed), S6-33 (C10008071), S6-34 (C10008072) |
| q7 | A | The link always carries the location, so both people see the same figures. This is what S5-R21 already promises. The build will be changed to match. | S5-40 (C10008073) |
| q8 | B | Same as the Multi-location rule (7-R90): the report opens on the reader's default location with the line "A location in this link is not available to you." It will be added to Story 5, and the build will be changed to match. | S5-41 (C10008074), S5-46 (C10008075), D-102 (C10008087) |
| q9 | A | One rule for every change. The build already does this. S5-E1 will name date, Location, tab, Hours and Lines. | S5-29 (date, already there), S5-43 (C10008077) tab, S5-44 (C10008078) Location, S5-45 (C10008079) Lines; no test for Hours: changing Hours changes figures only and brings no new technician in under the PRD rules, so a tester has nothing to see |
| q10 | A | Old name, and listed only while a counted line uses it. An unused deleted rate is not listed. ShopView stores a deleted rate as a rate with no location, so any labor rate with no location follows the same rule. S5-R14 will say so, and the build will be changed to match. | S5-19 (changed), S5-16 (changed) |
| q11 | A | Yes, in the Expanded CSV only. Every line row carries the technician's name, and "Not clocked" moves to its own column. The screen, the PDF and the Summary CSV stay as they are. Story 8 will say so, and the build will be changed to match. | S8-24 (C10008080), S8-23 and D-50 (changed); screen/PDF/Summary CSV unchanged: S6-12, S8-25 (C10008081), S8-26 (C10008082) |
| t1 | A | S11-N2 will be removed. | S11-15 removed |
| t2 | A | Wording tidy-up accepted; no change of behavior | none needed: wording only, read against the tests on 25 Dec |
| t3 | A | Wording tidy-up accepted; no change of behavior | none needed: wording only, read against the tests on 25 Dec |
| t4 | A | Wording tidy-up accepted; no change of behavior | none needed: wording only, read against the tests on 25 Dec |
| t5 | A | Wording tidy-up accepted; no change of behavior | none needed: wording only, read against the tests on 25 Dec |
| t6 | A | Wording tidy-up accepted; no change of behavior | none needed: wording only, read against the tests on 25 Dec |
| t7 | A | Wording tidy-up accepted; no change of behavior | none needed: wording only, read against the tests on 25 Dec |
| t8 | A | Wording tidy-up accepted; no change of behavior | none needed: wording only, read against the tests on 25 Dec |
| t9 | A | Wording tidy-up accepted; no change of behavior | none needed: wording only, read against the tests on 25 Dec |
| question 15 | | No Custom entry; one date applies nothing | S5-02, S11-16 (changed) |
| question 16 | | Clear selection unticks everything; Clear all filters restores the defaults | D-100 (changed, off hold), S9-03 |
| question 17 | | Comma from 1,000 hours, card and table | D-101 (off hold) |
| question 18 | | Plain "Not clocked" in the PDF is intended | D-26, S8-25 (C10008081) |
| question 19 | | Covered by automated tests, no hand test | S4-32 (marker changed) |
| question 20 | | Part fees count before invoicing | S4-16 (changed), S4-29 |
| q12 (PRD Review) | A | ShopView's saved mark decides on all three pages; typed or corrected entries count with no tag | S6-32 (changed), S4-33, S6-35, S6-36, S8-28, S11-24, S11-25 (new; in TMS 25 Dec 2026) |
| t10 | A | S5-R12: a labor rate with no location only while a counted line uses it | S5-16; S5-47 (new; in TMS 25 Dec 2026) |
| question 21 | (a) | The saved mark decides; older entries count | S11-22, S11-23 confirmed; S11-24, S11-25 new. Entries closed before the mark existed: S4-34 (C10008099) and S11-26 (C10008100) on staging records S2-15119 and S2-33016. |
| question 22 | (a) | No tag after a correction, however long | S4-33, S6-35, S11-25, S8-28 new; S6-32 rewritten (its edited record could no longer fail). |
| question 23 | (a) | Records with no or a foreign location are left out | S4-08 confirmed. The exception cannot be made on screen: no manual test. |
| question 24 | (a) | Up to 30 seconds old is fine | S4-07, S4-16, S4-20, S4-23, S4-29, S5-30, S9-09 get a 30-second wait. |
| question 25 | (a) | Old numbers show as saved | S6-07, S6-08, S6-09 confirmed. A location with an empty Shop Id gives numbers without a prefix: S6-37, S6-38, S8-29, S8-30 (C10008101 to C10008104). |
| question 26 | (a) | The spelling decides, so one customer's lines stay together | S7-19 confirmed; S7-28, S7-29 new. |

New test numbers, 25 Dec 2026: S4-33 = C10008090, S6-35 = C10008091, S6-36 = C10008092, S8-28 = C10008093, S11-24 = C10008094, S11-25 = C10008095, S7-28 = C10008096, S7-29 = C10008097, S5-47 = C10008098

## 28 Dec 2026, questions 13 and 14
| Question | Answer | Tests |
|---|---|---|
| 13 | neither A nor B (note) | six new tests proposed, wait for the PRD text and the build change; 10008153 and 10006388 confirmed |
| 14 | A | one new test for the limit message (waits), one for the general message (can be written now) |

## 28 Dec 2026, wording points T12 to T16 (all A)
| Point | Tests |
|---|---|
| T12 | C10008406 |
| T13, T15 | none needed |
| T14 | C10008403 (staging, record S2-69830) |
| T16 | C10008404, C10008405 |
| 13 | C10008397 to C10008402 (HOLD until the change is on the QA site) |

## 29 Dec 2026, question 13 changed again (PRD version 45)
| Question | Answer in force | Tests |
|---|---|---|
| 13 | note of 29 Dec: a technician with finished work can only be deactivated; the rules for reopened lines are gone (S4-E5c, S4-E6). It replaces both answers of 28 Dec. | 10008397 to 10008402, 10008592, 10008593, 10006271, 10008153 removed 29 Dec; new S4-63 to S4-78 = 10008829 to 10008844 |

Questions page, answers changed 29 Dec: 27 (two switches, both off: new S0-01 to S0-13, 10006205 and 10008407 rewritten), 30 (example unchanged; rest only for technicians deleted before the release: 10008165 to 10008168), 39 (dash is on the QA site: 10008651 ready), 44 (Edit Line exception gone: 10008652, 10008665, 10008666 lose the reference). Word for word: `po-answers-2026-12-29/`.

## 30 Dec 2026 (PRD versions 48 and 49)
| Question | Answer in force | Tests |
|---|---|---|
| 15 | A: any clock record blocks the delete, shop time included, for all staff | 10008860, 10008861 new; 10008834, 10008835, 10008840 |
| T17 | A: an open clock is listed and counted only when the range includes today | 10008862, 10008863, 10008864 new; 10008625, 10008848 |

Questions page: 47 (b, declined line is not finished work): 10008832, 10008833 rewritten; 10008855 to 10008859 new. Word for word: `po-answers-2026-12-30/`.

## 31 Dec 2026 (PRD version 50)
| Question | Answer in force | Tests |
|---|---|---|
| 16 | A: Apply with one date shows that one day, as today, in the report and on My Timesheets | 10008882, 10008883 new; 10006411, 10006273, 10008598, 10008649 still right |
| T18 | A: leaving an open clock out of a future range is a change from today, card's switch on or off | 10008884, 10008885 new; 10008863, 10008864 still right |

Word for word: `po-answers-2026-12-31/`.
