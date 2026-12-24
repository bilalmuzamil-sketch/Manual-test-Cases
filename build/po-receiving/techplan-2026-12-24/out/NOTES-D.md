# Group D notes — stories 15, 17, 18, 19 and the "unchanged behaviour" tests (24 Dec 2026)

290 tests read: 274 CONFIRMED, 16 CHANGE, 0 RETIRE. 34 drafts: 16 changed, 18 new (11 on screen, 7 Open API).

**To do by the caller (staging, before the feature reaches staging):**
- Part sale P2-3107 (PR-S15-S06) is still an estimate: its page shows "Authorize" and "Decline". It must be authorized and photographed again, otherwise the test fails for the wrong reason.
- New staging records are needed for PR-TP-D-05, -06, -07 and -08, and "before" pictures for PR-TP-D-11 before the preparation version (Release A) reaches staging.
- The live tests carry "Before files" and "Records made for this test" lines that were added in TMS. The drafts do not repeat them; keep them when PR-S15-S06 is written.

## a. Open questions 1–118 of my stories

**The test can be released; the question stays or can be closed**

| Question | What settles it | Tests released |
|---|---|---|
| 73 — which number is "[number]" in "Delivery: [number]" | The design board shows "Vendor Invoices › Delivery: 88301" for vendor invoice 88301, so it is the vendor invoice number. Plan line 2291 uses the same words without naming the number. Recommend keeping it as a confirmation. | PR-S15-50, PR-S15-51, PR-S15-59 |
| 81 — the new QuickBooks reference on Retry | Plan line 2190: "On same-vendor truncation collision queue the exact S17-R1 reason, allocate and persist a distinct shortened reference on retry." The exact form is still not stated, so the question stays; the test checks "different and at most 21 characters". | PR-S17-05 |
| 89 — who sees Receive on the Purchase Orders list and PO detail | Plan line 1371: "Receiving takes Create & Edit *or* the destination's ordering permission (S16-R20)". SV-14759: "a job buyer without Vendor and order management › Create & Edit can receive on their job's PO". With S16-R20 "whichever page Receive was opened from" and S15-R29 "Each Purchase Orders row shows a Receive button". Can be closed. | PR-INV-073 |

None of my open questions is settled by one of Ammar's PRD comments Q1–Q20.

**Still open**

| Question | Tests held | What the plan adds |
|---|---|---|
| 35 moving or splitting a line | PR-S15-10 | No screen named. Also blocks the setup of the API tests PR-S19-06, PR-S19-07, PR-TP-D-14, PR-TP-D-18. |
| 44 which pricing rule is live at release | PR-INV-043, -043-2 | Line 2470: today's notice is "unchanged until Tiered Pricing is released". Line 2236 reuses a part "from Tiered Pricing". The release order is still not stated. |
| 68 how PO detail saves an edit | PR-S15-08 | Nothing. |
| 72 where the list shows receipts and vendor invoices | PR-S15-06 | Line 2289: "one open list row per PO with vendor orders, remaining quantities and multi-select". It supports "nothing new on the list" but does not say so. |
| 76 Audit Log entry names | PR-S15-30 | No names. |
| 82 when "Accounting completion still needs attention." shows | PR-S18-03 | Nothing. |
| 83 how an Accounting Hub hold posts once the account is set | PR-S18-07, -15 | Line 2147: "map Freight, retry once and inspect the one bill". It points to a Retry, against our recommended answer (a) "no Retry". Add this line to the question. |
| 84 Retry before Other Vendor Charges is mapped | PR-S18-17 | Line 2468 gives the reason, not a message. |
| 85 where "Vendor invoice information could not be loaded." shows | PR-S19-11 | SV-14670: "The retry button belongs to the UI", so option (c), API only, is out. The screen is still not named. |
| 87 a failed send to Accounting Hub | PR-INV-080 | Nothing on what staff see. |
| 88 deleting a work order after its parts were returned | PR-INV-018 | Nothing. |
| 116 receiving without See Financial Data | PR-INV-051, -051-2 | Nothing on the role editor. |
| 118 closing a work order's PO as fulfilled | PR-S15-S20 | Nothing. |

## b. Differences that need the PO

### NEW-D-1 — Deleting a PO that was open on release day (High)
- **Ammar, PRD Validation page, question 3, 21 Dec 2026:** "S15-R31 predates the Dec 18 decision that release-day POs show on the Receive tab (S15-R5). Deleting one follows S5-R14 like any PO: job parts go to the tab S1-R29 gives them, and inventory lines leave the PO."
- **Tech plan, line 930 (and PRD S15-R31):** "None return to a Tasks tab, for work-order, part-sale and inventory lines alike." Line 1550: "apply the release-day exception in S15-R31". Line 2297: "the launch deletion exception". SV-14761: "the launch-day delete exception works".
- **Example:** a PO from before release has 2 filters for a work order, not received. Staff delete it. Under the answer the 2 filters are on Auth To Order. Under the plan they are on no Tasks tab, and nobody sees they still have to be bought.
- **Options:** (a) The PRD Validation answer stands; Ammar posts it as a PRD comment so the plan drops the exception. **Recommended**: it is the newest answer, and parts do not disappear. (b) The exception stays as the PRD text says, and the answer is withdrawn.
- **Tests:** PR-S15-S11, -S12, -S13 (and PR-S5-42, group B's story). They follow (a) and are not held.

### NEW-D-2 — Tax on the bill of a US QuickBooks company (High)
- **Ammar, PRD Validation page, question 9, 21 Dec 2026:** "outside the US: ShopView sends its own tax on new and updated bills, as S17-R2 says… For US QuickBooks companies we keep today's behaviour: no tax is sent, since US bills have no tax."
- **Tech plan, line 1021:** "The QuickBooks bill has the same total, part lines, tax, freight and vendor charge amounts as the ShopView vendor invoice, each on its mapped account." No US exception is written anywhere in the plan.
- **Example:** 3 brake pads at $40.00 with $6.00 tax. Canada: bill $126.00. US: bill $120.00 with no tax, as today. Built from the plan alone, the US bill would be $126.00 or be refused.
- **Options:** (a) The answer stands; it is posted as a PRD comment and added to Phase 11. **Recommended**: it keeps US bills as they are. (b) US bills carry tax too.
- **Tests:** PR-S17-01 (Canada), PR-INV-097 (US). They follow (a) and are not held.

### NEW-D-3 — Freight and vendor charges in the Open API's vendor invoice (Medium)
- **Ammar, PRD Validation page, question 10, 21 Dec 2026:** "Total stays the amount owed, as it is today. Freight and each vendor charge are returned too…"
- **SV-14670, scope of 23 Dec 2026:** lists the POs, destinations, original source, corrections, receiving and errors. It has no freight or vendor charge field, and the plan does not mention one.
- **Example:** a filter $100.00, freight $15.00, fuel surcharge $5.00. An integration reads the total $120.00 but only $100.00 of lines, and cannot explain the $20.00.
- **Options:** (a) Freight and each vendor charge are added, in SV-14670 or in the separate ticket for hold status and placed state. **Recommended**: it is the given answer. (b) They are left out of this release, and the test is held until later.
- **Test:** PR-S19-12.

### NEW-D-4 — Where staff retry a delete that QuickBooks refused (Low)
- **Ammar, PRD comment Q6, 22 Dec 2026:** "If QuickBooks refuses a delete after the check passed, keep a retryable delete in QB Unexported without restoring stock."
- **PRD S17-R4:** "On Vendor Invoices, its Status cell shows a QB Unexported badge, with the reason and a Retry button under it." A deleted vendor invoice has no row there any more. Plan line 2207 names the QB Unexported page in Reports.
- **Example:** vendor invoice 88524 is deleted in ShopView and QuickBooks then refuses. Staff look for it on Vendor Invoices, and it is gone.
- **Options:** (a) The delete waits on Reports › QB Unexported with its reason and Retry, and the PO names the reason's words. **Recommended**: that page exists today and does not need the invoice. (b) The row stays on Vendor Invoices until QuickBooks accepts the delete.
- **Tests:** none can be run by hand (see d), so none is held.

**For engineering, not a PO question.** Hold status (S19-R9) and the placed state of a PO line (S19-R2) left SV-14670. Ammar asked for a ticket for both (PRD comment Q20) and the plan lists it as blocker B3 without a ticket number. PR-S19-03 and PR-S19-08 wait on it.
**The plan is silent** on PRD Validation answer 6 (a PO closed as fulfilled stays closed at release). PR-S15-S19 and -S20 cover it.

## c. Rows for the differences sheet

| Topic | Example | What the PRD said | What the plan or answer said | How it was settled | Tests from the PRD only would have | Tests from the plan only would have | Tests changed | Risk |
|---|---|---|---|---|---|---|---|---|
| F05 Same company books | One number at two shops of the same company | "Same company books", not defined | Same Accounting Hub workspace or QuickBooks company; with no connection, all locations of the organization | Ammar's answer Q5 | Not known which locations to compare | The same as the answer | None in my group; PR-S17-12 confirmed. Three locations: story 13 | Medium |
| F06 QuickBooks check before adding a receipt; refused delete | A bill already paid in QuickBooks | The check before a delete or a total change | Also before adding; a refused delete stays for retry, stock is not put back | Ammar's answer Q6 | Missed adding to a paid bill | The same as the answer | None; PR-S17-24, PR-S13-137, -138 cover it. NEW-D-4 | High |
| F09 Ordering off at release | 3 parts waiting on Auth To Order | Named only part sales (S15-R32) | Approved work-order parts and authorized part-sale parts move, keep quantity, no order recorded | Ammar's answers Q9, Q18 | Left work-order parts out | The same as the answer | PR-S15-S06; new PR-TP-D-05, -06, -07 | High |
| F20 Deleted vendor invoices in the Open API | An integration asks for updates after a delete | "updates report it as deleted" | Updates do not report it; it leaves list and detail | Ammar's answer Q20 | Failed a correct build | The same as the answer | PR-S19-08, PR-S19-03; new PR-TP-D-12, -13 | Medium |
| P11 Breadcrumbs after a reload | Reload a PO opened from Tasks | Names the trails, not a reload | A reload and a refused action keep the trail | The plan fills a gap | Missed the reload | Covered it | PR-S15-50, -51, -59; new PR-TP-D-01 to -04 | Low |
| P12 Number length and reference | Two 25-character numbers with the same last 21 | Last 21; a different reference on retry | 100 accepted and 101 refused, also in the Open API | They agree; the plan adds the API | Missed the API limit | Covered it | PR-S17-04, -05; new PR-TP-D-15 | Medium |
| P16 Receive for a job buyer | A buyer with only Order parts opens the PO list | A line rule, not the button | A job buyer receives on the job's PO | S16-R20 and the plan agree | Left the test on hold | Covered it | PR-INV-073 | Medium |
| P17 Held bills and payment runs | A bill held the day before a scheduled run | A held bill is not eligible | Also refused when held after scheduling; no failed export without a connection | They agree; the plan adds the timing | Missed a hold after scheduling | Covered it | New PR-TP-D-09, -10 | High |
| P18 Open API above the ordered quantity | 5 received against 4 | Nothing on the API | Accepted without a question, as today | The plan fills a gap | Had no test | Covered it | New PR-TP-D-16 | Low |
| P19 Open API fields | 10 filters, 6 for a job and 4 for stock | The behaviour, no field names | SV-14670 names the fields and answers | They agree | Could not be run | Covered it, without hold status and placed state | PR-S19-01 to -09; new PR-TP-D-14, -17, -18 | Medium |
| P20 Assignee of an old part | One user ordered 4, another received 1 | The last who quoted, ordered or received | A partial receipt counts; unassigned when it cannot be proven | They agree | Covered only an ordered part | Covered it | New PR-TP-D-08 | Low |
| P21 Two releases | Staging gets the preparation version first | One release for all clients | The first version changes nothing staff see | The plan fills a gap | Had no test | Covered it | New PR-TP-D-11 | Medium |
| NEW-D-1 Deleting a release-day PO | 2 unreceived filters | No line returns to Tasks | Plan: the same. Ammar's later answer: like any PO | Tests follow the answer; to be confirmed | Expected no return | Expected no return | None (already follow the answer) | High |
| NEW-D-2 US tax | $120.00 plus $6.00 tax | The same tax for every bill | Plan: the same. Ammar's later answer: no tax in the US | Tests follow the answer; to be confirmed | Expected $126.00 in the US | Expected $126.00 in the US | None | High |
| NEW-D-3 API freight and charges | $120.00 total, $100.00 of lines | Silent | Answer: returned. SV-14670: no such fields | To be confirmed | Had no test | Had no test | None (PR-S19-12 already asks for them) | Medium |
| NEW-D-4 Retrying a refused delete | Deleted invoice 88524 | The badge on the invoice's row | Kept in QB Unexported | To be confirmed | Had no place to look | Reports › QB Unexported | None | Low |

The other F and P findings were compared with all my tests. They change none of them: PR-INV-087 is Receive Parts, not the bulk page (F17), and PR-INV-038's cost does not change (F08).

## d. Not reachable by hand

| What | Why |
|---|---|
| QuickBooks refuses a delete after its check passed; retrying that delete (plan 132, 2192) | The check and the delete are seconds apart; nobody can change QuickBooks in between. |
| QuickBooks times out while the bill is made; a second bill must not appear (2190, 2202) | The answer has to be lost on purpose. The double click is covered by PR-S17-09. |
| QuickBooks cannot be reached for one shop | Already on hold (PR-S13-115). |
| A payment and a period close in the same moment as a hold; old accounting messages sent again (2142) | Needs developer tools. |
| Going back from the new version to the preparation version (2513) | A deployment rehearsal by engineering. |
| Load failures of history, Audit Log and vendor invoice information (2491, 2498) | A developer has to cause them. PR-S15-42 and -43 say so; PR-S19-11 is held. |
| Everything of story 19 except PR-S19-10 | Needs an API tool. |

QuickBooks country: none of my new tests checks a behaviour inside QuickBooks, so no Canada and US pair was added. PR-TP-D-09 has no accounting connected and PR-TP-D-10 uses Accounting Hub. PR-S17-04 and -05 (reference and retry) contain no tax, so the country cannot change them.

## e. Reading coverage

| Source | Read | 100% |
|---|---|---|
| WORKER-BRIEF.md, FINDINGS.json (36 findings) | all | Yes |
| cases-D.txt (290 tests) | all | Yes |
| PRD comments, read 24 Dec 2026 (174 lines) | all | Yes |
| PRD v146 (1,481 lines) | stories 15, 17, 18, 19: lines 991–1065 and 1112–1250; other requirements by search | No, my stories only |
| Tech plan (3,154 lines) | 116–197, 1141–1170, 1203–1215, 1262–1284, 1317–1371, 1372–1404, 1544–1573, 1804–1835, 2053–2545 and every line in section f; the rest by search | No, my phases only |
| verify-tickets.txt | SV-14670, SV-14759, SV-14760, SV-14768, SV-14769 and SV-14770; SV-14761 in part; SV-14762 to SV-14767 (other groups' phases) not read | No |
| Questions 1–118 | all questions that hold a test of my group, and 34, 61, 62, 69, 70, 71, 74, 75, 86, 90, 112, 113, 117 | No, my stories only |

## f. Risk lines

| Plan line | Covered by |
|---|---|
| 132 | PR-S13-137, PR-S13-138, PR-S17-24; the refused delete is not reachable by hand (section d) |
| 925 | PR-S15-S06 |
| 1020 | PR-S17-01, -03, -04, -05, -14, -15 |
| 1023 | PR-S17-06, -07, -08, -10, -11, -24, PR-TP-D-09 |
| 1058 | PR-S18-05, -06, -07, -08 |
| 1059 | PR-S18-09, -10, PR-S17-06, -08 |
| 1062 | PR-S18-16, -17 |
| 1154 | no on-screen behaviour (how messages to accounting are versioned) |
| 2070 | no on-screen behaviour (Accounting Hub work list); its results are in PR-S13-60, -61 and PR-TP-D-10 |
| 2142 | PR-S13-61, PR-S18-18, -19, -20, -24, PR-TP-D-10; replay and races not by hand |
| 2147 | PR-S18-07 (held, question 83), PR-S13-60, -61 |
| 2160 | no on-screen behaviour (stored fields) |
| 2164 | no on-screen behaviour (work list); its results are in PR-S17-03, -06, -08 |
| 2190 | PR-S17-03, -04, -05, -12, -15; the timeout is not reachable by hand |
| 2192 | PR-S13-113, -114, -137, -138, PR-S17-24, PR-TP-D-09; the refused delete is not reachable by hand |
| 2202 | PR-S17-04, -05, -08, -09, -12; the timeout is not reachable by hand |
| 2203 | PR-S17-03, -10, -11, PR-S18-09, -10, PR-TP-D-09 |
| 2207 | PR-S17-07, -08, -09 |
| 2310 | PR-S15-01, -40, -48, PR-S15-42 (held, needs a developer) |
| 2325 | no on-screen behaviour of its own (general testing instruction) |
| 2363 | no on-screen behaviour of its own (compare screens with the design) |
| 2366 | PR-S13-61, -112, PR-S17-08, PR-S13-115 (held) |
| 2468 | PR-S18-16, -17 |
| 2491 | PR-S15-42, -43 (held, need a developer) |
| 2495 | PR-S17-08, PR-S18-10, PR-S17-05 |
| 2497 | PR-S18-09 |
| 2498 | PR-S19-11 (held, question 85) |
| 2513 | no on-screen behaviour (rollback rehearsal) |
| 2537 | no on-screen behaviour (feed paging); no deletions in updates: PR-TP-D-12, -13 |
| 2538 | no on-screen behaviour (report speed); the report results are in PR-S13-59 and PR-INV-063 |
