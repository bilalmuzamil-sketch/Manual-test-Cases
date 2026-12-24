# PO and Receiving: notes for group B (stories 6, 7, 8, 12, 14, 16 and the design tests)

289 tests read: 228 CONFIRMED, 61 CHANGE, 0 RETIRE. 18 NEW drafts (PR-TP-B-01 to PR-TP-B-18; 17 released, 1 waiting).

## Read first: checks lost from live tests on 22 December
When a "go to page X" step was split in two (commit 35b1729f8), the second half got a plain result ("Tasks opens.", "The Purchase Orders list opens.") and the
original checks of that step were not carried over. Comparing the drafts before that commit with the live text finds **150 live tests** affected.
- 114 are in this group. In 42 the lost check mattered and the draft puts it back (or an equal check). In 72 it was trivial ("The Requested tab is selected") or another result proves it; those stay CONFIRMED.
- Some live design tests check almost nothing today: PR-D-02, PR-D-03, PR-D-33, PR-D-40 and PR-D-63.
- **36 are in other groups and are not handled here.** Several lost their main money check, for example PR-S17-01 (one QuickBooks bill of $126.00), PR-S13-04 and PR-S13-75 ($300.00 and $160.00 bills), PR-S9-37, PR-S9-38, PR-S9-41, PR-S9-42, PR-S10-25, PR-S18-05 and PR-INV-097 (8 results).
- Every key with its lost words: `out/LOST-CHECKS-B.json`.

A smaller point, not changed for style: groups on Tasks start closed (S1-R18), yet about 90 live tests tick or read a part row on Tasks without a step that opens its group
(mostly stories 6 and 13). Where such a test was being rewritten anyway (PR-S6-30, PR-S6-53, PR-S16-11, 12, 17, 18) the step is in. Recommendation: one scripted pass over the rest.

Design tests whose setup says a part was "ordered with Order on Tasks" need a preparer with Work orders › Order parts. The tester's own sign-in line was changed only where the tester's steps need more.

## a. Open questions of these stories
**Settled by Ammar**
| Question | Ammar's words | Effect |
|---|---|---|
| 78 Add Part on a placed work-order PO | Q2: "Adding a part to a job this way needs that job's ordering permission as well as Vendor and order management › Create & Edit … Only show destinations the user is permitted to use." Plan line 1366 names Add Part in the same rule. | PR-S16-16 released; new PR-TP-B-15 |
| 40, first half (which receipts show "More than ordered") | Q17: "Yes, the bulk receive page shows "More than ordered" and asks "Receive more than is on the order?", the same as Receive Parts." Plan line 2344 uses a first receipt (4 ordered, 0 received), so it is not only Continue Receiving. | PR-TP-B-01, 02, 03. Second half (does Qty Ordered change) stays open; no test here depends on it |

**The plan states a behaviour (question stays for Ammar to confirm)**
| Question | Plan | Effect |
|---|---|---|
| 30 title of Receive from a Purchase Orders row | Line 1715: "PO entries show the PO header and eligible vendors." | PR-S6-12 released as answer (a) |
| 41 bin used by the bulk page | Line 1723: "The bulk receive page keeps no bin choice and uses the default bin." | PR-TP-B-07 |
| 35, part (the split on Receive Parts) | Line 1725: "prefill each matched quantity and let staff change the split before saving". It does not say how one line for a job and stock is made. | PR-S6-82, PR-S7-09 stay held; PR-TP-B-18 held |
| 68, part (who may swap the part on PO detail) | Line 1542: Vendor and order management › Create & Edit is enough, refused once anything is received. The save control is not named. | PR-S14-03, PR-S14-12 stay held |
| 90 "Try again." or a button | Line 2437: "A toast with a Try Again button." Agrees with the PRD, not the design. | PR-D-60 stays held; recommend closing it as the PRD's button |
| 91 part number already used | Line 2489: "Short text directly under the part number field, with no box." Agrees with the PRD. | PR-D-61 stays held; recommend closing it as the PRD's text |

**Question 116 no longer blocks three of its tests.** PR-S6-53, PR-S16-17 and PR-S16-18 do not need Work orders › Order parts: Vendor and order management › Create & Edit alone can receive a job line (S16-R20, plan lines 1374-1383). Their role is now one that can be made whatever the answer is. Group D can check the same way out for PR-INV-051 and PR-INV-051-2.
PR-S6-78 and PR-S16-34 still wait (see NEW-B-1 for the first).

**Question 112** (Create Invoice while a part is not received): the PO's review comment lists S8-R2 and S8-R4 as "Accepted by Product … only the work order, review and invoicing wait". This supports answer (a); no test is held on it.

**Still open, nothing in the answers or the plan settles them:** 31 (the plan repeats both sentences, lines 528 and 1715), 32, 33, 34, 36, 37, 38, 39, 42, 43, 69, 70, 71, 77, 79, 80, and for the design 55, 92, 93, 94, 96-102, 103 (only the line after the switch; the dialog itself is settled), 104, 106, 108-111, 114.

**Question 31 and seven tests that ran into it.** PR-S6-26, 27, 35, 43, 45 and PR-S16-02 expected PO detail right after the PO's last receipt, while S6-R10 says that receipt opens Vendor Invoices. They now find the PO again with the top search, which works with either answer. PR-S6-31 (the seventh) is the test of the question itself and stays held.

## b. Points that need the PO
### NEW-B-1. PO and Receiving: a Quick Receive job line for staff without See Financial Data (goes with question 116)
- **PRD S6-R46:** "For staff without See Financial Data, the Sell Price takes the part's sell price, or $0.00, as Add Part does today, and the first cost entered prices it".
- **Ammar Q2:** "Adding a part to a job this way needs that job's ordering permission as well as Vendor and order management › Create & Edit (for a part sale, Part sales › Create & Edit)."
- **How we know the role editor's behaviour:** read in the code on 22 December (question 116), not seen on screen: ticking Work orders › Order parts turns See Financial Data on, and Part sales rights are cleared when it is off.
- **What it means:** nobody can have the job's ordering permission and be without See Financial Data, so the S6-R46 sentence can never happen on a job line.
- **Example:** Dana receives without See Financial Data. A pad arrives for work order S2-1057. In Quick Receive, Dana is offered only Inventory, so no $18.00 or $0.00 sell price is ever filled in for them.
- **Options:** (a) **Recommended:** the role editor stays as today, and S6-R46 and S6-R50 apply to Inventory lines only for these staff. It protects money as today and needs no new work; PR-S6-78 is then removed and PR-S6-77 still covers the Inventory line. (b) The role editor allows Order parts without See Financial Data; PR-S6-78 then runs as written. (c) Quick Receive does not ask for the ordering permission from these staff, which would change the Q2 answer.
- **Tests:** PR-S6-78 (held); PR-TP-B-04 and PR-TP-B-05 are true under (a) and (b).

No other difference between the plan and the PRD or the answers needs a new question in these stories. Points checked and found to agree: the bulk page date rule, 100 characters, receiving rights, alternate-number conflict, "Try Again" button, discount text.

## c. Differences sheet rows
| Item | Topic | Example | PRD said | Answer or plan said | How settled | Suite following only the PRD | Suite following only the plan | Tests changed | Risk |
|---|---|---|---|---|---|---|---|---|---|
| F02 | Quick Receive onto a job | A receiver without Order parts receives a pad for a work order | S6-R42: needs Vendor and order management › Create & Edit | Q2: the job's ordering permission as well; only permitted destinations shown | Ammar Q2 | Would accept a job line from a person who may not order for that job | Same as the answer | PR-S6-72, PR-S16-16, PR-D-31, PR-D-95; new PR-TP-B-04, 05, 06, 15 | High |
| F03 | One PO per job | A part for another job added on PO detail | S2-R29: the line goes on the open PO | Q3: it goes on that job's own PO | Ammar Q3 | Would expect the part on the wrong PO | Same as the answer | None here (Quick Receive PR-S6-75 already expects each job's own PO); stories 2-4 are group A | High |
| F04 | Continue Receiving | Radiator and pads received on 600, the hose arrives later | S6-R38, S13-N3: Continue Receiving on a saved vendor invoice | Q4: only while a linked PO still has parts; a part on another PO uses Add to Vendor Invoice | Ammar Q4 | Would try to continue on an unlinked PO | Same as the answer | PR-S6-30; PR-S6-18 already covers the other way | High |
| F07 | Drafts window pages | 51 drafts | S3-R15: no page size | Q7: 50 per page | Ammar Q7 | Would not check paging | Same as the answer | None; PR-D-19, 32, 69 do not conflict (paging is group A) | Low |
| F08 | Total while a cost is missing | $100.00 known, one cost blank | S13-R70: "Cost missing", total not described | Q8: provisional total from known amounts, only with See Financial Data | Ammar Q8 | Would leave the total unchecked | Same as the answer | New PR-TP-B-17 | Medium |
| F15 | Switching Require Ordering Parts off | 3 parts move to Receive | S1-R15: no dialog text | Q15, Q19: new text and count line | Ammar Q15, Q19 | Would not notice the old text | Same as the answer | PR-D-75 (still held on 103) | Medium |
| F16 | Discount below $0.00 | -$10.01 on $10.00 | S13-R6: a negative charge is a discount, no floor | Q8, Q16: refused below $0.00, exactly $0.00 saves | Ammar Q8, Q16 | Would let a negative vendor invoice pass | Same as the answer | New PR-TP-B-08, 09 (Edit Vendor Invoice is group C) | High |
| F17 | More than ordered on the bulk page | 5 against 4 | S6-R9: Receive Parts only | Q17: the bulk page warns and asks too | Ammar Q17 | Would accept a silent over-receipt | Same as the answer | New PR-TP-B-01, 02, 03 | High |
| P01 | Bin on the bulk page | Part with Bin A and Bin B | S6-R4: no bin choice on the bulk page | Line 1723: default bin | Plan; question 41 to confirm | Would not know which bin goes up | Checks the default bin | New PR-TP-B-07 | Medium |
| P02 | Split of one supplier line | 6 and 4 changed to 5 and 5, or 5 and 6 | S7-R10: may be changed to five and five | Line 1725: the total is compared, so only 5 and 6 asks | Plan; waits on question 35 | Would miss the 11 of 10 case | Checks both | PR-S6-82 held; new PR-TP-B-18 held | Medium |
| P10 | Different part on PO detail | Air filter swapped for cabin filter | S14-R1: staff with Vendor and order management › Create & Edit pick a different part until any is received | Line 1542: the same | Agree | Same | Same | None: PR-S14-02, 12, 14, 46 | Low |
| P12 | 100 characters | 101 typed | S13-R3 names every screen | Lines 1733, 1745 the same | Agree | Same | Same | New PR-TP-B-10 for the bulk page; PR-S6-28, PR-S6-73, PR-S13-03 cover the rest | Medium |
| P13 | Grouping on the bulk page | "INV" and " inv " | S6-R25: same number is one vendor invoice | Line 1717: trimmed, ignoring letter case; saved groups are not sent again | Agree, more exact | Would only try identical numbers | Checks both | New PR-TP-B-11, 12 | High |
| P15 | Two people at once | Two windows receive the same 3 filters | S6-N1, S6-R11 | Lines 1456, 1746 | Agree, more exact | Would check only one after the other | Checks the same moment | New PR-TP-B-13, 14; PR-S6-60, 61, 79 stay | High |
| P16 | Receive or add | A buyer without Order parts | S16-R20, S16-R4 | Lines 1366-1394 | Agree; Q2 settles question 78 | Would leave PR-S16-16 held | Same | PR-S6-53, PR-S16-16, 17, 18 released; sign-in lines of 15 design tests; new PR-TP-B-04, 05, 15, 16 | High |
| NEW-B-1 | Quick Receive job line, no See Financial Data | Pad for S2-1057 | S6-R46: sell price filled in | Q2: needs the ordering permission | Waiting on the PO | Would test a role that cannot be made | Same | PR-S6-78 held | Low |
| Q30 | Receive from a list row | Title and details card | S6-R25: not clear which group a row is in | Line 1715: PO header | Plan; question 30 to confirm | Would stay held | Title "Purchase Order [number]" with the card | PR-S6-12 released | Low |

## d. Not reachable by hand, with why
- Two saves landing at exactly the same instant (line 1746): two people clicking together is the closest a tester can get (PR-TP-B-13). A lost answer followed by a retry: PR-S6-60 covers the lost connection.
- "A bin total that misses the received quantity" (line 1745): Receive Parts offers one bin for the whole quantity, so there is nothing to mistype.
- Refusal of a hidden destination or an unconfirmed excess sent past the screen (lines 1721, 1725): the screen never offers it.
- What each receipt records about where it was started (lines 1729, 1731): not shown on any screen.
- Submitting a hidden cost without See Financial Data (line 1368): no field to type in; PR-S16-18 checks the fields are absent.
- Changing location while the first list is loading (line 1395 area): too short to do reliably; group A holds the Tasks loading tests.

## e. Reading coverage
| File | Lines | 100% |
|---|---|---|
| cases-B.txt (198 tests) | all | yes |
| cases-E.txt (91 tests) | all | yes |
| WORKER-BRIEF.md, FINDINGS.json | all | yes |
| PRD comments, read 24 Dec | 1-174 | yes |
| PRD v146: stories 6, 7, 8 (497-668), 12 (822-840), 14 (944-990), 16 (1066-1111) | those lines | yes for my stories |
| PRD v146, the rest | only by search | no |
| Tech plan: answers 116-197, decisions 1141-1170, phases 1, 2 and 5 (1317-1464, 1643-1754), 2008-2047, testing and messages 2321-2524, and every risk line | those lines | yes for my phases |
| Tech plan, the rest | only by search | no |
| PO questions: 28-43, 68-71, 77-80, 90-116 | those questions | yes for my stories |
| Lessons register (rows L-01 to L-34) | all rows, long cells cut at 1,100 characters | no |

## f. Risk lines
| Line | Covered by |
|---|---|
| 992 | PR-S16-19, PR-S16-18 (released), PR-S16-21 (held, question 77) |
| 1127 | no on-screen behaviour (diagram of how the systems connect) |
| 1183 | PR-S14-21 to PR-S14-27, PR-S14-33 |
| 1232 | PR-S6-45, PR-TP-B-01, 02, 03 (excess); PR-S6-39, PR-S6-40, PR-TP-B-07 (bins); PR-S14-02, PR-S14-46 (part number); PR-S6-17 (one vendor invoice per save); PR-S6-82, PR-TP-B-18 (split, held) |
| 1268 | PR-S6-60, PR-S6-61, PR-S16-29, PR-S14-29 |
| 1444 | PR-S14-29, PR-S14-33, PR-S14-36 to PR-S14-41 |
| 1456 | PR-S14-36, PR-S14-41, PR-S14-43, PR-TP-B-14 |
| 1717 | PR-S6-16, PR-S6-17, PR-S6-18, PR-TP-B-11, PR-TP-B-12 |
| 1725 | PR-S6-45, PR-TP-B-01, 02, 03; PR-S6-82, PR-TP-B-18 (held) |
| 1731 | PR-TP-B-01, PR-TP-B-02 |
| 2344 | PR-TP-B-01, PR-TP-B-02 |
