# Bill To in TMS, batch B: what to learn from Vladimir's cases (1 Dec 2026)

Scope: the 118 live cases in TMS folder 10000025 "Bill To", folders Customer, Bill To and Remit Payment To on invoices and estimates ·
Invoice email to the Bill To · Receivables follow the Bill To · Reverse and invoice again · Deleting a customer that pays for others ·
Work Order Log · Asset Work Orders tab · Customer portal · QuickBooks sync · AccountingHub · IBS and invoice export · API · Release day ·
What must not change. Vladimir Tomovic reworked them on 27 Nov 2026 against PRD v18. Read-only review; nothing was written anywhere.

Everything under "Practices to adopt" is a PROPOSAL for the QA lead's permission (Rule 72). Nothing here has been applied as a rule.
Where a practice touches one of our locked rules (Rule 117 and its amendments), adopting it needs his explicit yes, and he is asked
whether it is one-time or permanent.

## Reading coverage (Rule 119)

| Source | Read |
|---|---|
| `live-cases-2026-12-01.json`, the 118 batch B cases | every field of every case, 100% (title, preconditions, steps, expected, refs, version, authors; `our_last_version` compared by script, titles read) |
| PRD v21 `sources/CONFLUENCE-1003585538-read-2026-12-01.md` (810 lines) | lines 1-810, 100%, §8 messages and §9 change log included |
| `sources/PRD-DIFF-2026-11-14-to-2026-12-01.txt` | 100% |
| Tech plan rev 4 `sources/TECH-PLAN-Bill-To-2026-12-01.md` (1,163 lines) | lines 1-72, 325-462, 503-534, 625-666, 667-704, 705-940 read in full. Not read line by line: 73-324 (§1, the plan's verbatim copy of PRD v18 requirements, script-checked against v21 by the digest: 5 texts differ, all read in the PRD), 463-502 (schema), 534-624 (Phase 0-1 code), 941-1163 (§10 traceability, §11 ticket list). These hold no tester-visible behaviour beyond what the digest lists; the QA lead may ask for them to be read in full. |
| `currency-2026-12-01/TECH-PLAN-DIGEST.md` | 100% |
| `sources/STORIES-VS-PRD-v21-2026-12-01.txt` | 100% |
| `sources/JIRA-SV-12289-tickets-2026-12-01.md` | SV-12310 to SV-12312 and the verification tickets SV-13231 to SV-13236 and SV-13498 in full; the other story bodies only through the stories-vs-PRD diff (they restate the PRD) |
| Design: `DESIGN-VERSION-CHECK`, `PICTURES-TRANSCRIBED-2026-12-01.md` | 100% |
| Design boards: GettingPaid (p5, 1 Dec), ServiceFor (p4, 1 Dec), Main (cover, 1 Dec), DeletePayer (p6), AssetTab (p7), BillJob (p2) | all visible text of each board, 100%; Blocked (p3) and DefaultBillTo (p1) not read (batch A's screens; batch C drives the design) |
| `currency-2026-12-01/PO-QUESTIONS-DRAFT-2026-12-01.md`, Bill To row of `build/PO-QUESTIONS-OPEN.md`, sheet rows 1-17 | 100% |
| `authoring/proposals.json` (383 cases) | by script: every library case of batch B's sections mapped to the live cases; titles of the unmapped ones read |

## Practices to adopt (proposals)

| # | Practice | Example | Why it helps a manual tester | Rule it touches |
|---|---|---|---|---|
| A1 | **A unique, readable record name per case**, built from the story and case number ("BT-S10-4 Payer", "BT-S13-7 Branch Two"), instead of "customer A / customer B". | 10000779 (One payment from the payer settles its invoices for two different customers): "BT-S10-4 Payer", "BT-S10-4 Alpha Branch", "BT-S10-4 Bravo Branch". | The tester can create, search and find the records again; two cases never collide on a shared environment; a failed case's data is easy to spot. | Rule 117 fourteenth amendment says "name them plainly ("customer A" and "customer B")". Adopting it changes that example; it serves Rule 137 (own data per case). |
| A2 | **"A customer that no other test uses"** in the precondition. | Almost every case, e.g. 10000794. | Says in plain words that the record must be fresh, which is what Rule 137 point 2 needs, without the tester knowing the rule. | Fits Rule 137 as is; adopt as standard wording. |
| A3 | **Every precondition record says why it is there**, especially controls for negative checks. | 10000771: "has a contact ... with an email address, so a contact with an email exists that must not be ticked"; 10000855: work order 2b "bills itself" as the control for "no IBS". | Answers L-11 (unrelated preconditions) and L-15 (a "does not appear" result needs a control) in the case text itself. | Fits Rules 137 and 138; adopt. |
| A4 | **A control record inside "nothing happens" checks**. | 10000800 step 9: search for "BT-S12-3 Branch" "so the search works" after the deleted payer is not found. | Proves the negative result is real, not a broken search. | L-15; adopt. |
| A5 | **Arithmetic and exact values shown in results**. | 10000779: "Payment amount reads $200.50 ($120.00 + $80.50)". | Already our standard (Rule 117 requirement 4); worth naming as a model. | None new. |
| A6 | **Where a field sits, stated in the result**. | 10000781: "A "Customer" column header shows right after "No." and before "Memo"". | Catches layout regressions without a design picture. | Fits Rule 126; adopt. |
| A7 | **Before/after screenshot inside the case to prove nothing moved**. | 10001742 step 2: "Take a screenshot of the page", then "every column heading is in the same place as in your screenshot". | A runnable form of design-checklist line 10 (L-21) that needs no tool. | Rule 133 line 10; adopt as the standard way to write it. |
| A8 | **Stress names with and without spaces and with & ' " < >** on every surface that shows typed text. | 10001762, 10001738, 10001737, 10001741, 10001739, 10000833, 10001756. | Exactly what L-21 asked for; Vladimir applied it consistently to toasts, PDFs, logs, CSV and the portal. | Rule 133 line 9; confirms it is being met. |
| A9 | **"Write the text in the result comment" when no source quotes today's text**. | 10005185: "the app's existing refusal for a customer with contacts (its text is not quoted in the sources: write it in the result comment)". | Keeps the case honest (no invented expectation, Rule 57) and still gives the tester something to record. | Fits Rules 57/58; adopt, but never for a before/after comparison (Rule 141). |
| A10 | **Unusual setup states explained as a short recipe inside the precondition**. | 10000843: how to make a ShopView customer whose name is taken by a QuickBooks customer linked elsewhere. | Some states are not obvious even to an experienced tester; one sentence saves a failed run. | Rule 117 ninth amendment moved how-to text to the setup file and the fourteenth allows "Have a ..." bullets; proposal: allow a one-sentence recipe in the precondition when the state is unusual. |
| A11 | **Restoring a shared setting at the end of the case, with a check that it worked**. | 10000753 (old version): "Set the organization's document design setting back to modern", "confirming the design setting is modern again". | Protects other runs on a shared environment. | Partly overlaps Rule 137 ("every shared setting is a "Make sure ..." precondition"). Proposal: keep the "Make sure" precondition as the rule, allow the restore step only where one case must switch the setting mid-run. |

## Practices that hurt (with examples)

| # | Practice | Examples | Harm | Rule |
|---|---|---|---|---|
| H1 | **"Mark the test Blocked" lines and variants** ("If no location has a Remit To, mark the test Blocked", "mark only this check Blocked"). | 59 of the 118 cases, e.g. 10000753, 10000780 (inside a result), 10001737, 10000825. | The QA lead ordered them out of every case on 26 Oct 2026. | Rule 117 fifteenth amendment. |
| H2 | **Steps that bundle two to four actions** ("Open work order 1 and open its Finance tab", "In Edit Customer ..., clear "Address 1" and click "Save"", "Click "Add Deposit", enter 50.00 as the amount, pick any payment method and save the deposit"). | 86 cases, e.g. 10000758, 10000777, 10000858, 10000888. | A failure cannot be pinned to one action. | Rule 135. |
| H3 | **Steps with no "Step N:" result**. | 54 cases, e.g. 10000753 (steps 3 and 5), 10000802 (step 1), 10000813 (step 4). | The tester does not know what to check after the step. | Rule 135. |
| H4 | **Titles over 80 characters, with semicolons or message codes**. | 81 titles, e.g. 10000813 (125 characters), 10000794 (semicolon), 10000780 ("M3 toast"), 10000790 ("M6"). | Cut off in lists; "M3" means nothing to a tester. | Rule 117 requirement 1, 7 Oct amendment. |
| H5 | **Design pictures dropped from every case**. | All 118 (our last versions carried them in the Preconditions). | The QA lead, who is also the tester of this feature, asked for the pictures to stay (1 Dec 2026). | Rule 117 sixteenth amendment point 4. |
| H6 | **No AUTOMATION line, and no hold on cases that can only run on production around the release**. | All 118; 11 release cases (e.g. 10000877, 10000878, 10005194) sit in the run as if runnable now. | A tester picks up a case that cannot run yet. | Rule 117 / Rule 69 marker. |
| H7 | **Two independent behaviours in one case**, mostly the modern and the legacy layout with the design setting switched mid-case. | 10000753, 10000755, 10000762, 10000763, 10000766, 10000926; the four address shapes in 10000758. | One failure hides the other; the shared design setting is changed during a run. | Rule 136. |
| H8 | **Comparisons with production or pre-release screenshots without the same conditions**. | 10005180 (production then staging, not in one sitting), 10000785, 10000877, 10000878, 10005191, 10000860. | Exactly the SV-12853 failure (L-22). | Rule 141. |
| H9 | **Developer tools in a manual case**. | 10005179: "In Chrome DevTools, open the Network panel and set throttling to Slow 3G". | No step of a manual case may need developer tools; our library had already listed this check as not manual. | Rule 114, L-14. |
| H10 | **Asserting the design's look on a point the PO has not decided**. | 10001742: "The last columns run past the right edge and the table scrolls sideways" (our question 10 is open). | If the PO says "no", a passing case hides a defect. | Rules 126/130. |
| H11 | **One case left in the old wording and format**. | 10000767 still expected no "SERVICE FOR" band, which PRD v21 replaced with a Customer block. | The check looks for something that no longer exists. | Rule 134. |
| H12 | **Cases written to a PRD line that was later removed or changed** (rework done on v18, three versions back). | 10000881 filed under Release day for a line v21 removed; 10005194 misses the v19 "legacy prints no phone"; S17-R4b/Q2 (v19/v21) not covered. | Expected results drift from the source. | Rules 129, 134. |

## Counts behind the table (batch B)

KEEP 4 · CORRECT 114 · RETIRE 0 · NEW 22 (7 of them split from Vladimir's cases under Rule 136). Correction kinds (a case can have several):
bundled steps 86, title 81, Blocked line 59, missing step results 54, held for the release 11, a source-content correction 10, Rule 141
conditions 10 (plus 4 time-zone notes), split 7, step labels 3, open design question 1.
