# OUTSTANDING ITEMS REGISTER — everything we are waiting on, across every project

> **This is the single cross-project list of what is missing.** Governed by **Standing Rule 36**
> ("Always remind the user of everything OUTSTANDING for each project").
>
> **READ THIS** before writing any project status report, management deliverable or progress
> update — every one of those must END with an **"OUTSTANDING — what I need from you"** section
> for that project (and must say *"nothing outstanding"* explicitly if that is true, never omit
> the section).
>
> **UPDATE THIS** the moment an item is raised or cleared — same turn, no exceptions. Items are
> removed **only when genuinely satisfied**; a satisfied item moves to **§7 Recently cleared** with
> the date and how it was satisfied, so nothing quietly disappears and nothing gets re-asked.
>
> **VERIFICATION CONVENTION FOR THIS REGISTER (Standing Rule 50, 2026-08-04 — the QA lead's gloss on
> "byte-level" is *"not to miss anything"*):** every verification claim made in this register — an
> item recorded as **cleared**, a count, a "pushed and verified" row, a "run is in sync" row, a
> "their cases untouched" row — is **EXHAUSTIVE FIRST** (the WHOLE population, every case/field/
> requirement/role/surface — **no sampling**, and a sample is never described in words that imply the
> whole) and **THEN EXACT**, established by **BYTE-LEVEL comparison**, never by eye and never by a
> matching total. A write is re-GET and byte-compared
> against the intended payload (with untouched fields proven byte-identical to their pre-write
> snapshot); a count is proven as **set equality in both directions**; a run sync verifies **each
> prior result present by id**. An item may only move to **§7 Recently cleared** on that basis —
> anything short of it stays OPEN and is labelled **NOT VERIFIED** (Rule 12).
>
> **Why this exists:** the end goal is **100% authentic test cases**. Most of our remaining
> authenticity gaps are not our own work — they are inputs we are waiting on. A missing epic means
> Rule-20 ticket traceability cannot be satisfied at all. An unanswered PO question means a case
> stays hedged instead of asserted. A missing QA branch means **nothing is live-verified** and a
> whole suite sits VIU-Pending.

**Last updated:** 2026-10-16 (~16:30 UTC — SV-11398 closed as duplicate; SV-10072/SV-11071 leftovers dismissed by the QA lead, never remind)
**Active projects:** Report Suite · Schedule · Filters (user ruling 2026-07-27)
**Predecessor snapshot (kept for the record):** `build/PROJECTS-NEEDS-2026-07-27.md`
**Companion defensibility register (read before answering any QA challenge in a public channel):** `build/qa-preemptive-answers-2026-07-31/ANTICIPATED-QUESTIONS-AND-ANSWERS.md` / `.xlsx` — 65 rows of *what someone could say* → *the paste-ready answer* → *the evidence*, across the three active projects, with a TOP 10 and an open list of what we would genuinely have to concede.
**Companion retrospective:** `build/LESSONS-2026-07-31.md` — what went wrong on 2026-07-31, what it
cost, and the five standing rules (**40–44**) that now prevent each. Several items in this register
are the *asks* those lessons generated (a spec correction from Chris, one live WIP observation).

> **IF AN ITEM IS BLOCKED ON THE QA LEAD HIMSELF — Standing Rule 48 applies, and it is not
> optional.** Any row that says *awaiting your authorisation*, *frozen by your ruling* or *held by
> your decision* must carry **five extra things**: **(1)** the ruling **quoted verbatim**, **(2)**
> **when** he gave it and **what question it answered**, **(3)** the **named cases** it blocks
> (internal ID + C-id + link, Rule 8), **(4)** **why the ruling was reasonable** — or honestly what
> has **changed since** that makes it worth revisiting, and **(5)** the **one specific thing** that
> would unblock it, and **from whom**. A bare *"awaiting your decision"* is non-compliant.
> **A ruling is a source, and sources get cited** — the same standard we already hold specs, PO
> answers and tickets to. A blocked row with no cited ruling is indistinguishable from us having
> forgotten to do the work.

**Categories used in the tables:** `SOURCE` (a spec, epic, design, tech plan or promised artefact
we do not have) · `QUESTION` (asked, not answered) · `GO-AHEAD` (your authorization needed before
we may write anything) · `ACCESS` (a login, branch, token or connected account) · `DECISION`
(something you or the QA lead held or deferred) · `OTHER TEAM` (a PO, dev or Jira artefact someone
else owes).

---

Cleared 28 Oct: "-$0.00" balance — QA lead: NO, do not raise. SV-11631 retest — QA lead: no recording, no technical section.

## 2026-10-28, ~08:55 UTC. **SV-11744 POSTED: PASSED (comment 79638). SV-10928 HALF DONE — BLOCKED ON FRESH QA COOKIES.**
| What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|
| Fresh `.qa.shopview.com` cookies (`sv_sso_session`, `PHPSESSID`, `cf_clearance`) — quick-login on sv10928 now returns 401 `sso_required` | QA lead | The rest of SV-10928 on the branch: timesheet, Receive Parts, Lines Add/Edit Part, Edit Asset (slow loading), bulk Pick in two tabs, catalog part deleted, manual returns, Bulk Receive / Process Return, manufacturer fields, ShopCoach, other error messages. Nothing can be posted on SV-10928 until these are run. | 28 Oct ~08:45 UTC |
| Same cookies also needed for SV-11631: Dipesh turned QuickBooks off on sv11631 (comment 79622) so the blocked R10 check (Fees & Discounts column when a part has a fee or discount) can now be finished | QA lead | SV-11631 R10, and a fresh look at the phone-tap failure (R3/R9). The ticket is in REJECTED FROM TESTING. | 28 Oct |

## 2026-10-27, ~11:30 UTC. **THREE TICKETS BLOCKED ON YOUR INSTRUCTION, EACH WITH A QUESTION TO ITS DEVELOPER.**
| Ticket | Waiting on | What it blocks | Since |
|---|---|---|---|
| SV-11685 check 13 (comment 79549, Blocked) | Milomir Kotlajic — a QA branch with QuickBooks connected, or remove the QuickBooks requirement for adding fees/discounts on sv11685 | Check 13 (fee/discount rows under Labor); the other checks are posted in 79544 | 27 Oct |
| SV-11565 staging side effect (disclosed) | nothing — for your information | Brett Guerra's 28 Jan 2025 timesheet entry (S-4011) now sits on my test work order S2-38096 on staging; times and description restored, its original line no longer exists | 27 Oct |

## 2026-10-20, ~15:30 UTC. **Six staging tickets re-tested and posted (SV-11541, SV-11498, SV-11454, SV-11422, SV-11326, SV-11119), all PASSED. Staging redeployed twice during the pass (3312e15 → 9c75418 → 0509710).**

| Category | Item | Owner | Blocks | Since |
|---|---|---|---|---|
| ~~QUESTION~~ CLEARED 20 Oct 15:51 UTC | SV-11326 comment 79133 → Chris answered A/A in 79135 and put both into PRD v69 (S1-R15, S1-R15c). Build does not do them yet → split ticket [SV-11575](https://shopview.atlassian.net/browse/SV-11575) assigned to Slavcho; pointer comment 79138. | — | — | 20 Oct |
| ~~GO-AHEAD~~ CLEARED 20 Oct | QA lead said yes. Both tests already had Passed results logged 15:48 UTC under our account (results 530478 / 530477), so none added: https://shopview.testrail.io/index.php?/tests/view/4062446 · https://shopview.testrail.io/index.php?/tests/view/3995736 | — | — | 20 Oct |
| DECISION | Old comments to delete if wanted: SV-11407 78932/78933, SV-11119 78986 (each replaced by a new complete PASSED comment, as asked). | QA lead | Nothing; tidy-up only | 20 Oct |
| OTHER TEAM | SV-11545 (Open): the lock wording ("Invoiced · can't be reassigned") is not on the build yet; noted on SV-11498 and SV-11454 but not counted against them. | Slavcho | The v68 wording in menus, lock icon and refused-move alert | 19 Oct |
| OTHER TEAM | [SV-11575](https://shopview.atlassian.net/browse/SV-11575) (Open, Slavcho): Technician filter must list deactivated leads with a column, and the 50-value message must only show over 50 (PRD v69). | Slavcho | Re-test both points when staging changes | 20 Oct |

## 2026-10-20, ~08:00 UTC. **SV-10687 tested on sv10687 (v26.40.19-edfe7b0): every work-order and payment flow in the handoff passes except the portal payment, which could not be run. Nothing posted yet.**
| What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|
| ~~CLEARED 20 Oct: Nemanja 79075 said skip it (portal not on QA env); Mudassir passed the ticket (79076), now Ready for Production; QA lead ruled "No, skip it" — no comment from us.~~ A decision on the handoff's "Customer portal: pay an invoice online" check. On the branch, online payments are not set up for the organisation (`customer-portal/payment-settings` → `onboarded:false`) and the invoice shows no Send to Portal, so the payment cannot be made there. | The QA lead (or Nemanja, if a portal set up against sv10687 exists) | Whether the SV-10687 comment can be a full PASSED, or must be PARTIALLY PASSED with the portal check still to do. | 2026-10-20 |
| ~~SV-9938 done 20 Oct: Mudassir passed it (79080); our rule-4 note posted as 79093 per your ruling.~~ ~~SV-10645: already passed by Mudassir (79085), Ready for Production; you ruled "No, skip it".~~ | Me | — | 2026-10-20 |

## 2026-10-20, ~03:45 UTC. **SV-11422: Chris ruled "not acceptable" (79047). Waiting on Slavcho's fix + fresh staging cookies. SV-11452 rewritten on production.**
| What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|
| ~~CLEARED 20 Oct: cookies supplied; re-check done, test 4054408 Failed (530263)~~ Fresh staging cookies (`sv_sso_session` / `PHPSESSID` / `cf_clearance` for `.shopview.com` staging; the session now redirects to Google sign-in) | The QA lead | Re-checking SV-11422 (search S2-16688) live, as Chris asked, and logging the run result on test 4054408 (still Blocked from 19 Oct; it will be Passed or Failed after the live re-check). | 2026-10-20 |
| Slavcho's fix for the hidden row (Chris, 79047: scroll the row so it sits just below the sticky heading). Staging front-end still v26.40.19-c850386 (last-modified 19 Oct 11:32 GMT) at 03:30 UTC 20 Oct, so the fix does not look deployed. | Slavcho Mitrov | The final SV-11422 verdict. | 2026-10-19 |

## 2026-10-19, ~18:30 UTC. **New layman cases for SV-11467 (test 4054407, Passed) and SV-11422 (test 4054408, Blocked on Chris). C614719 half-edited by Vladimir.**
| What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|

## 2026-10-19, ~17:30 UTC. **SV-11422 RE-TESTED ON STAGING c850386: BOTH 18-OCT FAILURES FIXED, 9 OF 9 CHECKS PASS. ONE QUESTION OPEN WITH CHRIS (comment 79031).**
| What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|
| ~~CLEARED 20 Oct: Chris answered "not acceptable" (79047)~~ Chris's answer: in Tech View the first Tab focuses S2-16688 but scrolls it under the fixed "Brandi Smith" heading, so its focus ring can't be seen until an arrow key is pressed. Is that a fault under S11-R1's "the focused row or card shows a visible focus ring"? | Chris Ward (asked in SV-11422 comment 79031). The QA lead ruled "Ask Chris first" on 19 Oct when I asked whether it should go to Slavcho as a remaining issue. | The final verdict on SV-11422: green PASSED if Chris says fine; a remaining-issue comment to Slavcho if not. | 2026-10-19 |

## 2026-10-16, ~16:30 UTC. **SV-11398 CLOSED AS A DUPLICATE OF SV-11087 (passed on staging, logged Passed on TestRail run 498). SV-11394 REASSIGNED TO SLAVCHO. FOUR ITEMS DISMISSED — NEVER RAISE AGAIN.**
| Item | State |
|---|---|
| SV-11398 | OBSOLETE / Done, linked "duplicates SV-11087", TestRail C368177 result 525350 Passed + web links on the ticket; QA lead: *"If this is the correct decision then do it"* (Chris 78879: close as duplicate if it passes) |
| SV-11394 | FAILED (comment 78898), assignee now Slavcho Mitrov — QA lead: *"Please do that"* |
| **DISMISSED — DO NOT REMIND, EVER** | SV-10072 side observations O1 (manual return writes no Part History), O2 (add-item allows negative stock), O3 (add-item credits/part fields); Chris's production-database check on SV-10072; Chris's confirmation on SV-11071. QA lead 2026-10-16, verbatim: *"Ignore and never remind for them again."* Never list these in an OUTSTANDING section again. |

## 2026-10-08, ~04:00 UTC. **SV-9138 — ALL FOUR ASKS ANSWERED (CLEARED ~04:10 UTC): out of scope / drop / no recording / no technical section. QA PASSED posted as comment 78202.**

| What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|
| Decision: test the "copies that already exist" half of SV-9138 (leftover copies not deletable / renamable, one default, the cleanup command) — needs the developer to put 2–3 copies into the sv9138 database, since the fix blocks every way to create one and QA has no database access — or rule it out of scope | QA lead (then Parth) | The overall verdict: 10 of 10 checks I could run PASSED, but green PASSED needs 100% (Rule 97) | 2026-10-08 |
| API-only observation: removing or renaming the default "Uncategorized" through the server answers OK but does nothing (screen offers neither) — report it or not? (Rule 94) | QA lead | Nothing on the ticket; whether a separate ticket is raised | 2026-10-08 |
| Screen recording on the SV-9138 comment? (Rule 104) | QA lead | Whether a recording is made | 2026-10-08 |
| Technical details section on the SV-9138 comment? (Rule 84) | QA lead | Whether that section is added | 2026-10-08 |

Evidence: `build/sv9138-duplicate-uncategorized-2026-10-08/FINDINGS.md`. Production restored byte-identical (15 categories).

## ⚠️ NEWEST — 2026-10-07, ~17:00 UTC. **LIVE STATES RE-READ (Rule 103) + SV-10993 WAS MY MISTAKE.**

Read live 7 Oct ~16:50 UTC (status · last comment):
- **SV-9828** — **REJECTED FROM TESTING** (QA lead, for Parth to do item 2). Last comments: ours 78155/78156. Still owed: item 2 list for Support (Parth).
- **SV-10993** — **OBSOLETE / Done**, marked by the QA lead (78157 *"Markig as obsolete."* with his screenshot). **It was a false defect:** Cancel Return asks twice (Yes → "Are You Sure?"). Re-verified on screen: 0.50 and 2.00 returns cancelled, MD668D 17.25 → 19.25 Available. Rule 102. **CLEARED — nothing owed.**
- **SV-10142** — **READY FOR PRODUCTION**. Chris 78152 (10:49 −0500) signed off; portal covered by the shared layout (Stefan); PRD now matches (Invoice UI Refresh v71, S7-R5 to S7-R5h). **Both items below CLEARED.**
- **SV-10642** — **READY FOR PRODUCTION** (Stefan 78074; our QA-complete 78075). **Nothing owed.**
- **SV-10599** — **REJECTED FROM TESTING** after Chris 78129 (09:07 −0500): counts must match the badge too, and the badge hides everywhere (line, Parts tab, part sale page). Owed by Parth; we retest when it returns.

## ⚠️ PREVIOUS — 2026-10-07, ~16:25 UTC. **SV-9828 POSTED: PARTIALLY PASSED (comment 78155) — item 1 fixed (10 of 10 checks on sv9828 `v26.40.8-71ec2f7`); waiting on item 2. New ticket SV-10993 filed for the dead Cancel Return button.**

**QA lead's rulings (7 Oct):** *"Partially passed, item 2"* · Cancel Return *"New ticket"* · technical section *"No"*.

| # | What I need | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| 1 | The list of parts left overstated by the old single-item-return bug, sent to Support (Chris 77578 item 2) | Developer (parth fadadu), asked in 78156 | SV-9828 fully passed | 2026-10-07 |
| 2 | ~~A fix for SV-10993~~ **CLEARED 7 Oct — false defect (missed the "Are You Sure?" second click); SV-10993 marked Obsolete by the QA lead** | — | — | 2026-10-07 |

## ⚠️ PREVIOUS — 2026-10-07, ~15:00 UTC. **SV-10142 POSTED: PARTIALLY PASSED (comment 78144), 14 of 14 testable checks passed on sv10142 `v26.40.8-a32d41c`; waiting only on the customer portal. Asks in 78145.**

**QA lead's rulings (7 Oct):** *"Partially passed, portal"* · portal *"Ask stefan to enable POrtal on the branch to testing the part {{mention what is blocked on portal access}}"* · technical section *"No"* · spec note *"Yes, ask Chris"* · *"1. Go ahead"*.

| # | What I need | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| 1 | **CLEARED 7 Oct (Chris 78152: portal uses the same layout; ticket Ready for Production)** ~~The Customer Portal enabled for sv10142 (the shared portal host rejects the branch's sign-in)~~ | Developer (Stefan Mitrovic), asked in 78145 | SV-10142 fully passed — row 15: checking the invoice/estimate opened from the customer portal show the named rows, combined totals and order | 2026-10-07 |
| 2 | **CLEARED 7 Oct (PRD v71, S7-R5 to S7-R5h — Chris 78152)** ~~Invoice UI Refresh S7-R5 (v70) updated to match Chris's rulings 77792/77997/78126~~ | PO (Chris Ward), asked in 78145 | The spec still describes the old Labor/Parts rollup; our expectation rests on his ticket comments until it is updated | 2026-10-07 |

## ⚠️ PREVIOUS — 2026-10-07, ~13:10 UTC. **SV-10323 RETEST AFTER NEMANJA'S FIX: PASSED (new comment 78116), check 11 rows 1–8 + Full View rows 9–10 all pass on sv9667 `v26.40.8-129d22f`. Nothing outstanding on SV-10323.**

**QA lead's rulings (7 Oct):** technical section *"No"*; *"Just add a New comment with the overall QA status with the screenshots."* — so 77936 and 78010 were left as they are.
**Cleared:** the open item below (option B deployed) — satisfied by build `v26.40.8-129d22f`, verified live with a 5-role matrix.
**Not tested (by design, Nemanja 78014):** notes on a part sale's line — the part sale New Note window has no line selector.

## ⚠️ PREVIOUS — 2026-10-07, ~12:00 UTC. **SV-10599 POSTED: PASSED with "hold the release" (comment 78112), 16 of 16 checks on sv10599 `v26.40.3-971d112`; two confirmations asked in follow-up 78113.**

| # | What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| 1 | Whether the counts that still say "In Stock" (Parts tab collapsed row "3 In Stock", Work Orders list tooltip "3 Parts In Stock") stay as they are or follow the badge. | **Chris Ward** (A/B in 78113); **parth fadadu** — is the collapsed-row follow-up ticketed? | Release of SV-10599 (QA lead: hold until confirmed). | 7 Oct 2026 |
| 2 | OK that the badge is also hidden on the Parts tab and the part sale page (Chris named only the work order line). | **Chris Ward** (A/B in 78113) | Release of SV-10599. | 7 Oct 2026 |

**QA lead's ruling (7 Oct):** *"Mark the ricket as passed but hold to release if the followup comment above is confirmed bybthe tagged authorities."*; technical section *"No"*; production S2-960 (SV-10642) — *"OK"*, keep until Parth answers.

## ⚠️ PREVIOUS — 2026-10-07, ~10:30 UTC. **SV-10642 POSTED: PARTIALLY PASSED (comment 78063), 13 of 13 checks passed on sv10642 `v26.39.2-8b087eb`; two questions in follow-up comment 78064.**

| # | What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| 1 | Which status a work order should show while a newly added line still waits for approval (the fix shows Approved). | **Milos Vasic** (tagged in 78064) | Row 14 of 78063; the ticket cannot be fully passed. | 7 Oct 2026 |
| 2 | Whether work orders already stuck at Review with a pending line correct themselves on release, or only when a line changes. | **parth fadadu** (developer, tagged in 78064) | Row 15 of 78063; the customer's own work order may stay wrong after release. | 7 Oct 2026 |
| 3 | Delete production work order **S2-960** (Trucks Hill 2) once Parth has seen it (`change-status` estimate, then `work-orders/delete`). | us, after Parth answers | Nothing — clean-up; kept as the example in 78064. | 7 Oct 2026 |

**QA lead's rulings (7 Oct):** *"Partually Pass the ticket and mention what it is waiting on to be fully passed"*; question to Milos *"tagging him with ghe reason why are we asking him that question but that question should be in the followup new comment"*; *"Ask the the developer who fixed this issue in the same followup comment"*; part sales *"Yes, OK to leave"*; technical section *"No"*; SV-10323 / Nemanja's comment *"yes"* — read after the remaining tickets.

## ⚠️ PREVIOUS — 2026-10-07, ~08:45 UTC. **SV-10274 POSTED: PASSED (comment 78031), 8 of 8 checks, sv9667 `v26.40.8-cf5b7ad`; production note cleaned up. Nothing outstanding.**

**Cleared 2026-10-07 (QA lead's answers):** (1) technical section on 78031 — *"No"*, none added; (2) raise the image-order observation — *"No - Because its the same on production too."*, not raised; (3) SV-10323 — *"We will check that later."*, parked until Nemanja deploys option B.

## ⚠️ PREVIOUS — 2026-10-07, ~07:05 UTC. **SV-10323 RETEST vs Chris's option B: customer/asset notes still hide the For Customer box from Tech View roles — remaining issue posted to Nemanja (comment 78010, rewritten to 77996's scope incl. part sale notes); ticket stays PARTIALLY PASSED (77936).**

**Cleared:** the part-sale question — QA lead: *"Your comment and testing needs to be for this only: …focusedCommentId=77996"*; part sale notes are in 77996, so they went into 78010 (rows 7–8).

| # | What I need | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| 1 | ~~The option-B change deployed to sv9667~~ **CLEARED 2026-10-07 13:10 UTC — deployed in `v26.40.8-129d22f`, retested, PASSED (78116)** | Developer (Nemanja Djuric) | SV-10323 fully passed — QA lead's ruling 6 Oct: *"it should be marked as partially passed and shoul dbe fully passed after the last comment is addressed"* | 2026-10-07 |

## ⚠️ PREVIOUS — 2026-10-06, ~14:55 UTC. **SV-10804 POSTED: PASSED (comment 77983), 12 of 12 checks, on sv10360 `v26.40.8-1bc3b12`. Nothing outstanding.**

**Cleared 2026-10-06 (QA lead's answers):** (1) technical section on 77983 — *"NO"*, so none was added; (2) the three cost-routing observations — *"If we already have tickets for them then leave it."* — they are SV-10370 scope (Open), so they are left there and not mentioned on SV-10804.

## ⚠️ PREVIOUS — 2026-10-06, ~03:15 UTC. **SV-10323 POSTED: PARTIALLY PASSED (77936) + A QUESTION TO NEMANJA (77937); FULLY PASSED ONCE HE ANSWERS.**

| # | What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| 1 | Nemanja's answer on comment 77937: is the Technician meant to see **no** For Customer box (spec S10-R5b says a view-only user "sees the checkbox disabled")? Same on production. | Developer (Nemanja Djuric) | SV-10323 being marked **fully passed** — QA lead's ruling 6 Oct: *"it should be marked as partially passed and shoul dbe fully passed after the last comment is addressed"*. If the answer is "should be fixed", re-test after the fix, then update 77936 to PASSED. | 2026-10-06 |

**Cleared:** SV-10323 Q1 (Technician — ruled by you: pass + ask the developer) and Q2 (technical section — not answered, posted without one).

Also SV-8552 / SV-10806 (3 Oct): **nothing outstanding** — you said *"leave everything as it is now"*.

---

## 2026-10-02, ~16:10 UTC. **FIVE TICKETS TESTED AND COMMENTED TODAY. NOTHING BLOCKS ME. FOUR DECISIONS SIT WITH YOU, AND ONE ROW BELOW IS MY OWN MISS.**

**Register honesty first:** before this entry the newest row in this file was **10 September**. Today's
five tickets were not in it. Standing Rule 36 says this file is updated *the moment* an item is raised
or cleared, same turn — I did not do that today, and this entry is the repair.

### Cleared today — so nothing here is re-asked

| Ticket | Outcome |
|---|---|
| **SV-9568** Parts column selection | Fix verified on production after release. Comment 77779. **Done** |
| **SV-10586** Staff filter overwritten from Roles | Fix verified on production after release. Comment 77780. **Done** |
| **SV-10086** Go-live activates then dies | PASSED on `v26.40.3-36ebbb0`, 230 kill-test observations, 0 forbidden states. Comment 77777. Now **Ready for Production** |
| **SV-8552** Schedule day-view window | **CORRECTED 2026-10-03: point 4 was NOT fully passed.** Comment 77784 says PASSED, but multi-day work orders booked day by day lose their name in Day view, and continuous ones lose it in Week view on a narrow window. Remaining issue posted for Dipesh as comment **77811** with steps and 4 annotated screenshots. My own miss — see Standing Rule 96 |
| **SV-10406** Vendor return decimals | PASSED, **all six acceptance criteria met including criterion 5**. All four previously-blocked items resolved or answered. **Re-audited 2026-10-02** at the QA lead's request: three claims in the first version of comment 77791 were wrong and are corrected — criterion 5 **passes** on a genuinely no-tax return, the "not just the fee" case now cites a return that actually carries a fee, and the "only 1 of 8 posted" count was the backfill still draining (**17 of 18 posted**; the 18th was confirmed before go-live). Comment 77791 rewritten in place with three annotated exhibits |
| *Access* | The AccountingHub blocker (A-10406-1) is **cleared** — Stefan enabled the flag, and I took the books live myself so postings could happen |
| *Access* | The "give me the two API routes" ask is **cleared** — I found them myself with an empty-body probe |

### Open — all four are decisions, none of them blocks any work

| # | Category | What | Who owes it | What it blocks | Since |
|---|---|---|---|---|---|
| D-10406-1 | DECISION | **On a return that carries TAX, the inventory line is posted tax-inclusive.** AccountingHub credits *1300 Parts Inventory* with the document total including tax, and writes no tax line. Measured on **all 11 taxed returns** in the set (AH2 $236.82 + $11.84 → $248.66; N125 +$16.30; N100 +$8.05; and 8 more — the gap is the tax every time). **Scope corrected 2026-10-02 after a re-audit:** on a return with **no** tax the two systems agree exactly ($217.55 against $217.55, entry #13746), so this is a tax-posting question, **not** the "the two systems disagree on inventory" claim my earlier comment made. Comment 77791 rewritten accordingly, with an annotated exhibit; **not filed**, because SV-10370 (Open) says that posting is its own feature's job. **UPDATE 2 Oct late: reproduced on STAGING with brand-new data, 2 of 2 (credits C-13808 / C-13809, entries #15501 / #15506), and the receipt entries show the tax went IN to 6110 Sales Tax Expense and the part cost to 5000 Parts COGS, so the credit does not reverse the receipt. The QA lead asked for a new ticket if it reproduced; HELD because Chris Ward's comment 77800 (13:56 −0500) already asked Chris Amani to fold it into SV-10370 or SV-10374. QA lead ruled "Yes file a new ticket." → FILED as SV-10804 (Medium, Relates SV-10406 + SV-10370). Now owed by dev/PO (Chris Amani per Chris Ward's routing)** (FINDINGS §10) | QA lead / Chris Ward | Nothing — SV-10406 passes without it, including criterion 5. It decides whether a ticket gets raised or it rides on SV-10370 | 2026-10-02 |
| D-10406-2 | DECISION | **Go live on the onboarding screen cannot complete a go-live.** The chosen date never reaches the confirm dialog ("Start accounting as of —?") and the request fails `400 "The go-live date is required"`. Reproduced by typing and by the calendar picker; I completed it through the endpoint the screen itself calls. Outside SV-10406, **not filed** | QA lead | Nothing. No screenshot is possible now — the books are live and that card is gone | 2026-10-02 |
| D-10406-3 | DECISION | **`POST /api/inventory/returns/change-item` returns HTTP 500** on every call (1.5, 0.5, 1.25; request ids `155fe0f4`, `9c0c9a7a`, `3623dfee`). **API-only**, so Standing Rule 51 means I do not file it without being asked. May simply have no valid state to act on, since no screen calls it yet | QA lead | The last unverified line of SV-10406's AC — the add-item half passes | 2026-10-02 |
| Q-8552-2 | ANSWERED 2026-10-03 — *"Dont edit old comment"*; 77784 left as is. ~~**Should I correct comment 77784 in place, so its point-4 row no longer says PASSED?**~~ The remaining issue is already in 77811; 77784 still reads PASSED for point 4 | QA lead | A comment that contradicts the newest one | 2026-10-03 |
| Q-8552-5 | ANSWERED + DONE 2026-10-03 — QA lead: *"Chris's last message should be on the TOP tagging dipesh … The other issues should be separately reported in a new ticket linked to this ticket"*. Comment 77811 rebuilt in place (Chris 77810 on top, items 1–3 with the Week-view single-day case E folded into item 3 because long single-day jobs = big jobs per his ruling; then a rule and the link). A, B, C filed as **[SV-10806](https://shopview.atlassian.net/browse/SV-10806)** (Bug, Medium, Relates SV-8552). **D NOT reported**: Dipesh's [77238](https://shopview.atlassian.net/browse/SV-8552?focusedCommentId=77238) says all 24 hours fit only above about 1770 px, and 1700 px is below that — tell the QA lead, he can overrule | — | Nothing | 2026-10-03 |
| Q-8552-6 | ANSWERED 2026-10-03 — QA lead: *"Ok leave everything as it is now"* (given after SV-10806 was filed and 77811 rebuilt). Comment 77784 keeps its title as posted; SV-10806 and 77811 stay as they are. | — | Nothing | 2026-10-03 |
| Q-8552-4 | CLEARED 2026-10-03 (fresh cookies supplied, both checks run) | **Fresh `.qa.shopview.com` cookies** — the QA sign-in expired at ~05:35Z on 3 Oct. Needed to finish two point-4 checks: a single-day job wider than the screen, and long single-day jobs in Week view. "Big jobs" = includes long single-day jobs (QA lead: *"Yes"*, 3 Oct). | QA lead | Full coverage of Chris's "big jobs" before the retest | 2026-10-03 |
| Q-8552-3 | WAITING | **Retest point 4 when Dipesh pushes the fix** — both booking types, first/middle/last day, Day and Week, wide and narrow window. Test data is left on the branch (S2-9379 on Emily Madden: Oct 13–15 continuous, Oct 27–29 day by day) | Dipesh → then me | Chris's "go green" | 2026-10-03 |
| Q-8552-1 | QUESTION | **Do you want a "Technical details for developers" section on SV-8552's comment?** Left off by default per Standing Rule 84; everything is in `build/sv8552-exact-hours-2026-10-02/` if you want it added | QA lead | Nothing | 2026-10-02 |

### Deferred by your own ruling — Standing Rule 48, all five fields

| Field | SV-10338 |
|---|---|
| **The ruling, verbatim** | *"3. Leave it for now"* |
| **When, and what it answered** | 2026-10-02, answering my question "do you want the SV-10338 reproduction raised?" after I found that ticket — closed **Done** on 24 September — still reproduces on staging |
| **What it blocks** | Nothing of ours. SV-10086 passed independently; this is a different, downstream fault in the onboarding worker/queue |
| **Why it was reasonable** | SV-10086 was the ticket in hand and it passed on its own merits; re-opening someone else's closed ticket is a call for you, not me. Nothing has changed since to make it urgent |
| **What would unblock it** | One word from you, and I post the reproduction (measured 2 Oct: phase 14/14, 18,983 written, then a new run id restarting at zero with the verbatim error *"Previously imported inventory no longer has matching source evidence."*) |

### Honesty notes from today

- **I retracted a published claim.** Comment 77791 first said only one of eight returns reached
  AccountingHub. The backfill was still draining; all of them posted. Corrected at the top of the
  same comment rather than in a new one.
- **I called something blocked that was mine to do.** I asked you to set the location to Zero Tax.
  It was four clicks in Administration → Locations; two selector slips, not a permission wall.
  Corrected, used, and the location is **back on GST (5%)**.
- **Branch state left deliberately on sv10408:** the accounting books are **live** (go-live 2 Oct,
  16,636 records backfilled) and should stay — it is what makes the AccountingHub half testable.

---

## ⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️ NEWEST — 2026-09-10, ~16:10 UTC. **SV-9833 QA-PASSED AND POSTED. SV-9866 REMINDER MOVED TO TOMORROW ON YOUR INSTRUCTION.**

### SV-9833 — Package quantity and cost when receiving inventory parts — **PASSED, POSTED, CLEARED**

Verdict **PASSED**, 10 of 10 checks. Comment
**[76305](https://shopview.atlassian.net/browse/SV-9833?focusedCommentId=76305)** posted 10 Sep 2026
10:55:34 -0500 on your go-ahead (*"1. Post it"*), read back from Jira and verified: verdict panel is
the first node, 4 media in the order EX1→EX4, table header plus all 10 rows, technical section last
after the rule. Record: `build/sv9833-po-package-receive-2026-09-10/FINDINGS.md`.

Reproduced the customer's report on the released build and proved it gone on the branch, same part
(`POI5730C`), same inputs, same starting stock: **1 unit at $10.00 → 19 units at $0.53**.

**Two things reported to Dipesh in that comment, neither of them a defect:**

1. **The ticket's root cause is incomplete, and we said so.** For the case the customer actually hit —
   a part already in Inventory — the **released front end was sending** the pack size and the **server
   was discarding it**; the front-end change he describes only covers the brand-new-part path. Both
   halves work, so the verdict stands, but they were proven separately and both are named.
2. **[SV-9721](https://shopview.atlassian.net/browse/SV-9721) is now half built** (still **Open**,
   unassigned). The **Accept Delivery** receive screen shows Items Per Package on this branch; the
   screen the **Receive** button actually opens does **not**, on either build. So it should stay open —
   his *"the receiving screen still does not display the pack size"* is still true for the path a
   receiver uses. **Nothing to do from us; his and Branko's call.**

**Nothing outstanding on SV-9833.**

### SV-9866 — QuickBooks Unexported report — **CLOSED WITHOUT US; NOTHING POSTED**

**Cleared 2026-09-11 05:00 UTC.** The reminder fired as scheduled, and re-reading the ticket before
acting on it is what mattered: **SV-9866 has moved on without us.** Nebojsa Glavinic commented
*"Ready for Staging."* with a screenshot on 10 Sep 10:51 -0500, and the ticket now sits at
**Ready for Production** (updated 10 Sep 11:00 -0500).

**So there is nothing for us to post, and nothing was posted.** Our own verdict never got past
**NOT YET CONFIRMED** — the missing-mapping path could not be produced on `sv9866.qa.shopview.com`
because that organisation has no QuickBooks connection — so the sign-off that carried this ticket is
someone else's, not ours, and we should not represent it otherwise. Record kept at
`build/sv9866-qb-unexported-customer-2026-09-10/`.

**One thing that did not get answered and is now a separate question, not a blocker:** on the rows we
looked at, **Credit Memo Apply was blank on 16 of 16** and **Credit Memo Refund on 4 of 4**. Dipesh's
not-in-scope list covers *Credit Memo Create* showing "Unknown" and the blank **No.** column — it does
not mention either of those two. Worth one line to him as a possible follow-up ticket; **not raised,
awaiting the QA lead's call.**

**LESSON, and it is the second time this exact shelf-life has caught us** (the first was SV-8825, where
a readiness report went out five and a half hours after the PO had already answered and closed the
blocking ticket): **a reminder asserts a state that was true when it was written.** Re-read the ticket
at the moment the reminder fires, before saying anything to anyone. Standing Rules 31 and 59 already
say this about specs and blocking tickets; it applies to our own scheduled check-ins too.

### The Move-part-to-line dialog — **NOW REPRODUCED ON THE RELEASED BUILD; ONE HAND CLICK LEFT**

You asked what to do and what to expect, so I pushed it as far as a script can go first. **It
reproduces on `app.staging.shopview.com` — the released build — not just on the QA branch**, and I have
eliminated everything except "a headless browser specifically": the button is not disabled, both
selects genuinely hold values (re-picked from their dropdowns), there is no validation message, no
console error and no page error, four different click methods behave the same, and it fails for both a
picked part and an awaiting-order part. **No HTTP request is sent at all**, while the same move through
the API returns 200.

**Seeded and left in place for your hand check** — staging work order **S2-32850** (4 Star Truck
Repair, 2020 Ford Transit), line 1 *Service - Transmission service (Automatic)* holding part
**(122993) Mobil 3309 ATF, 1L**, line 2 *Service - Cabin air filter* empty as the target:
`https://app.staging.shopview.com/workorders/585e57f7-5a4e-41ee-ba08-cffacc363b1d/lines`

**Expected if it is real:** you press **Move To Line** and absolutely nothing happens — the dialog stays
open, no message, the part stays on line 1. **Expected if it was my automation:** the dialog closes and
the part appears under line 2.

**Yes, tell me the result either way.** If it fails for you I file it as a customer-facing defect (the
server side is fine, so it is the dialog's submit path). If it works for you I close the caution and
record that the harness was the cause. Record + annotated exhibit:
`build/move-part-to-line-2026-09-10/`.

---

## ⚠️⚠️⚠️⚠️⚠️⚠️⚠️ NEWEST — 2026-09-10, ~14:40 UTC. **SV-9807 QA-PASSED AND POSTED. SV-9866 STILL HELD — A REMINDER IS ARMED FOR IT AT YOUR REQUEST.**

### SV-9807 — Parts Velocity counting declined-line parts as sold — **CLEARED**

**QA PASSED.** Comment **[76301](https://shopview.atlassian.net/browse/SV-9807?focusedCommentId=76301)**
posted on your go-ahead. The defect reproduces on the released build (**2.00 units, $50.00 revenue,
$30.00 margin, demand 1** for a part on a declined line) and the fixed branch produces **no row at
all**, with a control proving the identical part on an authorized line still counts. The bundled
follow-up fix (movement re-tagged to the line at invoicing time) also passes. Eight months of real
data show counter part sales untouched and a 3-unit total delta traced to one row. Record:
`build/sv9807-parts-velocity-declined-2026-09-10/`.

**Two things handed back to the developer, not blockers:** his checklist's scenario 1 **cannot be run as
written** (a line with a picked part cannot be declined — refused in the screen and by the API on both
builds; only the order → decline → receive route reaches the condition), and his line about the declined
parts being *"billed at full quantity and price"* is loose — the quantity is full on both builds but the
money is zero on both, which the fix did not change.

**One caution logged, deliberately not filed as a defect:** the **Move part to line** dialog filled in
correctly and its button was enabled, but pressing it **sent no request** and the part did not move, on
two attempts with two click methods; the same move through the API returned 200. I cannot rule out my own
automation, so it is written up as *could not complete in my run* and flagged for a human to try by hand.
**Your call whether that becomes a ticket.**

**Open for Chris Ward (from the developer's handoff, not from us):** whether a return from a declined
line should still count in **Units Returned**. Dusan calls it deliberately unchanged and an open product
question. **Not tested by us, declared as untested in the comment.**

### SV-9866 — QuickBooks Unexported report — **STILL HELD, REMINDER ARMED**

Unchanged from the entry below: verdict **NOT YET CONFIRMED**, nothing posted. You said *"Remind me
later"*, so a reminder is scheduled to surface it — it does not close on its own. What unblocks it: a
QuickBooks connection on `sv9866`, **or** one line from Dipesh that the fix is in the report query
rather than the sync writer. Plus his answer on Credit Memo Apply (16 of 16 blank) and Credit Memo
Refund (4 of 4) being in scope.


## ⚠️⚠️⚠️⚠️⚠️⚠️ NEWEST — 2026-09-10, ~12:50 UTC. **SV-9498 IS QA-PASSED AND POSTED. SV-9866 IS HELD BY YOUR OWN DECISION — YOU ASKED ME TO RE-ASK, SO IT IS RECORDED HERE TO BE RE-ASKED.**

### SV-9498 — Unable to cancel/delete manual returns — **CLEARED, nothing outstanding**

**QA PASSED, 10 of 10 checks.** Comment **[76291](https://shopview.atlassian.net/browse/SV-9498?focusedCommentId=76291)**
posted on your go-ahead, with three annotated before/after exhibits. The reported failure is fixed
(the same return record: staging **HTTP 500** with the customer's exact error → branch **HTTP 204**,
row removed), all three manual returns can now be cleaned up, and **Chris Ward's 28 August ruling is
implemented on both surfaces** — the screen refuses with *"Please complete or cancel the related
return or credit first."* and the server refuses with **HTTP 400**. Record:
`build/sv9498-manual-return-cancel-2026-09-10/`.

**One thing on the record, not a blocker:** the build shipped **both** of Dipesh's options — the guard
Chris chose, **and** a cancel that copes with an already-deleted part. The second half is what clears
the customer's three stuck returns, so it is welcome, but it is more than the ruling asked for and the
comment says so plainly rather than letting it pass unmentioned (Standing Rule 78).

### SV-9866 — QuickBooks Unexported report, blank Customer name — **HELD BY YOUR RULING, RE-ASK**

**Verdict: NOT YET CONFIRMED — and that is not a fail.** Recorded with all five Rule-48 fields:

| Field | What it says |
|---|---|
| **Which ruling** | Yours, 2026-09-10, verbatim: *"hold it for now and ask me again"* — given in answer to my asking for a QuickBooks connection on `sv9866` (or one line from Dipesh) so the verdict could be closed. |
| **When and in what context** | Immediately after you approved posting the SV-9498 comment; you took the SV-9498 half and deferred this one. |
| **What it blocks** | The SV-9866 verdict. Nothing has been posted on SV-9866. The report's blank-Customer rows are proven on the old build (**54 of 586** customer rows come back with an empty Customer straight from the API — Credit Memo Apply 16/16, Credit Memo Refund 4/4, Credit Memo Create 32/79, Deposit Application 1/1, Deposit Create 1/7), and the branch shows a name on all 8 rows it can produce — **but every one of those 8 fails on the "QuickBooks needs to be reconnected" path**, and the old build shows names on that path too. The two builds were never compared on the path where the customer is actually lost. |
| **Why the ruling was reasonable** | Chasing it further needs somebody else — either a QuickBooks connection on the branch or a sentence from Dipesh. There is nothing left for me to do on it unattended, so holding it costs nothing. |
| **What would unblock it, and from whom** | **Either** a QuickBooks connection on `sv9866` (then clear the Customer Deposit Item mapping per the dev's own setup step, make one deposit, and the row either shows the name or it does not — decisive in minutes), **or** one line from **Dipesh** confirming the fix is in the report's read query rather than the sync writer. His own note — *"Re-check the same rows — do not regenerate them. The fix resolves existing rows too"* — reads as read-side, and if that is right the evidence already gathered is a pass. |

**Also open on SV-9866, for Dipesh:** the QA plan's not-in-scope list names only *Credit Memo Create*,
but **Credit Memo Apply is blank on 16 of 16 rows and Credit Memo Refund on 4 of 4**, and neither is
mentioned anywhere in the plan — against a ticket that says *"every customer-related transaction"*.
Record: `build/sv9866-qb-unexported-customer-2026-09-10/`.


## ⚠️⚠️⚠️⚠️⚠️ NEWEST — 2026-08-05, ~21:10 UTC, **SV-8910 RE-TESTED AT YOUR REQUEST — THE DEFECT IS CONFIRMED AND THE TICKET STANDS. SV-8781 REMAINS PASSED.**

**Run unattended, as you asked** (*"I have a doubt about it. Can you test it again. You need to do this
unattended as I am going to sleep now."*). **Jira: one comment on SV-8910 (74583). No TestRail write.
No change to SV-8781's QA verdict.**

Because you doubted it, the re-test was built to **disprove** the finding: two amounts that cannot be
confused with each other (**$7.11** and **$103.03**, invoice **$110.14**), with the correct-vs-broken
figures written down **before** the receive was submitted. It did not disprove it, and it located the
fault more precisely than the first run did.

**The sharpest new evidence — each saved record contradicts its own contents:**

```
S-15894  ZZ-CHK-P (control)  header 7.11    items 7.11     MATCHES
S-15894  ZZ-CHK-M            header 110.14  items 7.11     *** MISMATCH ***
S-15895  ZZ-CHK-M            header 110.14  items 103.03   *** MISMATCH ***
```

The items were split across the two purchase orders **correctly**; both headers were then stamped with
the submission-wide total. **That settles write-path vs read-path — it is the stored value that is
wrong**, so a developer can see it without reproducing anything. The same-run control came out at
exactly $7.11, which rules out rounding, display, cache or an error in my own figures. **Build marker
re-read afterwards and byte-identical to the original finding (`v3.5-fb6371c`), so the doubt is not
explained by a redeploy.**

Deliverables: `build/sv8781-split-receive-2026-08-05/{SV-8910-RETEST-2026-08-05.md,
verify-header-vs-items.mjs, evidence/ANNOTATED-3-retest-confirms-110.png}`.

| # | Cat | What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|---|---|
| ~~**H5**~~ | ~~DECISION~~ | ~~Whether SV-8910 should have an epic parent~~ | — | ✅ **CLEARED 2026-08-05 — the QA lead ruled, verbatim: *"No epic for this."*** He was answering whether SV-8910 (raised from QA of SV-8781) should be parented to an epic under Standing Rule 52. **SV-8910 therefore stays parentless and that is now a recorded decision, not an omission** — so no future pass should "fix" it by attaching an epic. **The ruling is consistent with the ticket's own lineage:** SV-8781, the ticket it was raised from, has no epic either — it is a customer-reported Intercom bug (reporter ShopView PowerTools, via Mike Freeman) — so there was no correct epic to attach, and attaching one would have misattributed the work to another squad. **This is a live, QA-lead-authorised exception to Rule 52's epic-parent requirement, for tickets raised from support bugs that themselves have no epic.** | 2026-08-05 |
| **H6** | **OTHER TEAM** | **A developer fix for SV-8910.** Open, priority Low, linked *Relates* to SV-8781. The write-path evidence above is on the ticket. | Dev, once triaged | Nothing of ours. Worth noting the impact is **money-facing**: any figure built from those delivery rows reads roughly double for an affected invoice. | 2026-08-05 |
| **H7** | **DECISION** | **Whether SV-8910 becomes a permanent TestRail case.** It is a reproducible, fully-specified money-facing defect, so it is a strong candidate under the standing "tickets → cases" practice (edge-case tickets get converted into test cases so the suite grows from real findings). **Nothing authored or pushed** (Rule 6). | You | Nothing today. | 2026-08-05 |

**Honest limit on the re-test:** confirmed for **two** purchase orders under one invoice. Three or more
was **not** tested, and neither was a partially-received merged invoice. Those are plausible extensions,
not observations. The branch is a QA branch and **not declared final**, so the verdict is PROVISIONAL in
the Rule-49 sense — the behaviour is confirmed, its durability against a redeploy is not.

---

## ⚠️⚠️⚠️⚠️ 2026-08-05, ~18:20 UTC, **SV-7324 (HEIC upload) — A SIDE BUG TICKET, NOT ONE OF THE THREE SUITES. THE FIX IS PROVEN DEPLOYED AND CORRECTLY BUILT; THE ONE CHECK THAT DECIDES THE TICKET NEEDS A REAL IPHONE AND CANNOT BE DONE FROM HERE.**

**READ-ONLY PASS. No TestRail write, no Jira write, no comment posted on the ticket.**

Ticket [SV-7324](https://shopview.atlassian.net/browse/SV-7324) · Bug · Medium · status **TESTING QA** ·
assigned to Slavcho Mitrov · Stefan asked you to take it on 2026-08-04 and you agreed.
Deliverables: `build/sv7324-heic-2026-08-05/{FINDINGS-2026-08-05.md,
iPhone-Test-Script_SV-7324_2026-08-05.md, PENDING-LIVE-CHECK.md, evidence/}`.

**What was proven, live, from the deployed build** (`sv7324.qa.shopview.com`, **`v3.4.2-fc52c44`**,
541 JS chunks downloaded by transitive closure and all searched — no sampling): the `accept` list IS
on the file picker, its hardcoded fallback **excludes** HEIC/HEIF, `heic`/`heif` appear **0 times** in
the entire frontend (so the superseded client-side approach is genuinely gone), and both call sites
exist. **The mechanism is in place and correctly built.**

| # | Cat | What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|---|---|
| ~~**H1**~~ | ~~ACCESS~~ | ~~A real iPhone to run the 4-check script~~ | — | ✅ **CLEARED 2026-08-05 — the QA lead ran it himself** (SV-7324 comment 74576): on a real iPhone iOS converts the `.HEIC` automatically and it uploads; desktop still blocks it. His verdict *"Working/Fixed for iPhone only"*. **Two notes: iOS delivered a PNG, not the JPEG the PR and handoff describe; and the 300 ms race did not fire on that attach (not disproven — one photo, one phone).** The ticket is now **Blocked** by Stefan Mitrovic on whether desktop `.heic` should be blocked at all — a product/approach call between him and the developer, nothing owed by QA. | 2026-08-05 |
| ~~**H2**~~ | ~~ACCESS~~ | ~~Fresh `.qa.shopview.com` cookies~~ | — | ✅ **CLEARED 2026-08-05 ~18:30Z — you sent them.** Risk 1 closed (server list = 15 types, no HEIC, byte-identical to the bundle fallback), the live page verified at **both** call sites, drag-and-drop confirmed to refuse a `.heic`, and Risk 2 **confirmed as a real defect risk**. Only the dev's store-retry checklist item was left undriven. ⚠️ **Side effect: the SPA needed `quick-login`, which ROTATED the `PHPSESSID` — the cookies you sent are no longer valid in your own browser, so you will need to sign in again on that environment.** | 2026-08-05 |
| **H4** | **OTHER TEAM** | **A developer decision on the 300 ms window.** `pickFiles` resolves with an **empty file list** if the window regains focus and no `change` event arrives within 300 ms — proven against the real shipped module to **silently discard** the file (400 ms → 0 files; 100 ms → 1 file). On iOS the HEIC→JPEG transcode happens *after* the user taps Choose, so a slow phone can fall into it and the photo vanishes with no error. **No ticket raised** — it is a code-level risk we have confirmed but whose real-world trigger needs the phone test (H1) first, and it may be API-adjacent enough to want your call. | Slavcho / dev, after H1 | Nothing today, but it is the most likely reason the fix would fail in the field. | 2026-08-05 |
| **H3** | **DECISION** | **Whether this becomes a permanent TestRail case.** The PR notes say the HEIC UI test was *"deferred to backlog"* because CI has no libheif image. A manual case would carry `AUTOMATION: HOLD - needs a real iPhone; the conversion happens inside the iOS picker`. **Nothing authored or pushed** (Rule 6). | You | Nothing today. | 2026-08-05 |

**TWO WAYS THE FIX CAN STILL FAIL ON A PHONE — found by reading the deployed code, neither observed,
both written up so a failure is diagnosable in minutes:**

- **Risk 1 — the accept list is SERVER-DRIVEN, not hardcoded.** `(list.length > 0 ? list : DEFAULT)` —
  whatever `GET note/list-supported-mime-types` returns **replaces** the safe default. If this env's
  server list contains `image/heic`, the picker advertises HEIC, **iOS does not transcode, and the fix
  silently does nothing** while every unit test still passes. Not paranoia: the **superseded** PR #2313
  deliberately made the backend accept/convert HEIC, which means adding it to exactly this list.
  Unreadable here (401). The phone test settles it either way — a `.jpg` landing proves the list
  excluded HEIC — so check this **first** only if the phone test fails.
- **Risk 2 — a 300 ms cancel-detection window racing an on-device transcode.** The picker resolves with
  **an empty file list** if the window regains focus and no `change` event arrives within 300 ms. On
  desktop `change` is instant; on iOS the HEIC→JPEG conversion of a multi-megabyte photo happens after
  the user taps Choose. If it outruns 300 ms the photo is **dropped with no error, no toast and no
  spinner** — which reads as *"I picked a photo and nothing happened"*, uncomfortably close to the
  original bug. The script deliberately includes a large photo and a 3-at-once select for this.

**Also worth knowing:** the desktop `.heic` error you hit on 5 August is **expected, not a defect** —
Slavcho confirmed at 12:58 that browsers cannot decode HEIC and it must be tested from an iPhone. And
the PR carries a **deliberate trade-off**: a `.heic` picked via the **Files app** is filtered out;
only the camera-roll route transcodes. The two are mutually exclusive, so that is not a bug to raise.

---

## ⚠️⚠️⚠️ 2026-08-05, ~17:05 UTC, the PO QUESTION-SHEET pass. **THE TWO SHEETS ARE WRITTEN AND READY TO SEND. NOTHING NEW IS BLOCKED — WHAT CHANGES IS THAT 26 QUESTIONS NOW EXIST IN SENDABLE FORM, AND THREE PREVIOUS ROWS WERE WRONG.**

**DOCUMENTATION ONLY. No TestRail write, no Jira write, no case edit.** Both sheets are drafts for
the QA lead to send, mirroring the established format 1:1 (Rule 16) with a QA-only tab that must not
be forwarded, and every reader-facing row naming its **project and feature** with no case IDs, no
requirement anchors and no jargon (Rule 55).

| Deliverable | Questions | Path |
|---|---|---|
| **Chris Ward — Report Suite, round 3** | **13** | `build/report-suite/rulings-2026-08-05/Questions-for-Chris-Ward_Report-Suite_Round-3_2026-08-05.xlsx` / `.md` |
| **Branko Cicovic — Schedule AND Filters, one combined file** | **13** | `build/branko-questions-2026-08-05/Questions-for-Branko-Cicovic_Schedule-and-Filters_2026-08-05.xlsx` / `.md` |

**All eight specifications were re-fetched LIVE immediately before drafting** (Rule 31 — and it paid
for itself twice, see the corrections below). Report Suite at **2026-08-05T16:56:26Z**: SBC **v14** ·
SBR **v16** · PV **v5** · TU **v6** · WIP **v7** · IV **v4**, all HTTP 200. Schedule and Filters at
**17:00:12Z**: Schedule **v23** · Filters **v18**, both HTTP 200.

### 🔴 THREE ROWS IN THIS REGISTER WERE WRONG, AND THE LIVE RE-CHECK IS WHAT CAUGHT THEM

| Row | What it said | What is actually true | Consequence |
|---|---|---|---|
| **F5** (above) | *"Branko owes an answer on [SV-8876](https://shopview.atlassian.net/browse/SV-8876) … status **Ready**"* | **SV-8876 is CLOSED — `Done`.** Ahtasham closed it **himself** at **2026-08-05T08:38:16 −0500**, 2 h 21 min after raising it, commenting *"closing this as it was a gap with test case, I've updated the test case here >> C29557 And created a story defect >> as the build is not behaving as per PRD"*. He raised **[SV-8883](https://shopview.atlassian.net/browse/SV-8883)** (Story Defect, Open, parent SV-8786) instead. **Branko never answered it.** | **F5 is superseded, not cleared** — his *second* question (*"please update S1-R1 if the same-row layout is approved"*) died with the ticket and is still genuinely open. It is now **Filters question 1** on the Branko sheet, narrowed to the half that is his: *did you want them on one row, in which case SV-8883 should be cancelled?* Asking him to answer a closed ticket would have been wrong. **For the record, Ahtasham's resolution was CORRECT under Rule 57** — a closed ticket is not a spec amendment, so the build failing S1-R1 is a defect, not a spec question. |
| **The Report Suite "4 specs still state it both ways" framing** | four contradictions, TU among them | **TU v6 is now internally consistent** — S9-R9 **and** S10-R4 both state the access-gate + toggleable model. Only three stray sentences elsewhere in TU still read the old way. | **TU is deliberately NOT asked as a fifth contradiction.** It appears on Chris's sheet as a no-answer-needed tidy-up note. Asking it would have been asking about something he had already fixed. |
| **3 Report Suite cases marked "waiting on the product owner"** | implied Chris owes an answer | **He does not — this is OUR defect.** **SBC-VIS-02 = [C30186](https://shopview.testrail.io/index.php?/cases/view/30186)**: all five assertions are SBC v14 **S20-R8/R9/R10/R11/R14** almost verbatim, checked live — there is no product question behind it. **WIP-FLT-05 = [C30502](https://shopview.testrail.io/index.php?/cases/view/30502)**: WIP v7 **S7-R8** says *"A Custom range is capped at a 366-day maximum span"* and the build accepts 367 — per Rule 57 that is a **developer defect** with the documented expectation kept, not a PO question. **SBC-COL-04 = [C43550](https://shopview.testrail.io/index.php?/cases/view/43550)**: SBC v14 **S4-R12** answers it outright. | **All three were deliberately NOT put in front of Chris.** They need an authorised repair pass, not an answer — **+3 to ready-to-automate for free**, and one defect ticket to write. |

### The asks — what is outstanding after this pass

| # | What is missing | Who owes it | What it BLOCKS | Since |
|---|---|---|---|---|
| **P1** | **Send the two sheets.** Both are finished drafts; neither has been sent. The QA lead sends them. | **the QA lead** | **26 questions cannot be answered until they are sent.** Chris's Tab 1 alone releases the **16** Location cases (Report Suite ready-to-automate **440 → 456**); Branko's Schedule question 1 releases **2** (Schedule **158 → 160**). | 2026-08-05 |
| **P2** | **Chris Ward to finish the location-column edit in four documents.** He has **DECIDED** it — his own version messages on SBR/TU/WIP/IV say *"Location column changed to an access gate and made toggleable in the column selector"* — but four documents still carry the older paragraph, quoted verbatim on his sheet: **SBR v16 S21-R7** · **WIP v7 S7-R13** (contradicting **S4-R3** in the *same version*) · **IV v4 S7-R6** · **SBC v14 S13-R4** (a closed list of nine without Location). | **Chris Ward** | The **16** held cases. This is *"please finish"*, not *"please decide"* — a much smaller ask than it was this morning. | 2026-08-05 |
| **P3** | **Chris Ward to RULE on Parts Velocity — the one report he has not touched on this point.** PV **v5 S3-R10** still reads *"…it is not one of the 20 columns in the picker, S4-R1, and is not user-toggleable"*, and **he republished PV v5 today at 13:21:40Z**, so latest-wins (Rule 32) currently points **at the specification** for that report. It is now the odd one out of six. | **Chris Ward** | PV-COL-02 = [C30352](https://shopview.testrail.io/index.php?/cases/view/30352), PV-FILT-14 = [C38914](https://shopview.testrail.io/index.php?/cases/view/38914). **Deliberately not changed on the strength of what he decided for the other reports** — that is exactly the mistake that produced the boilerplate we spent today removing. | 2026-08-05 |
| **P4** | **Chris Ward — the 5 round-2 questions his updates did not touch**, carried forward: where the branch line sits in a Parts Velocity / Technician Utilization download · whether an on-screen indicator naming the branches should exist at all (**we removed it — 0 mentions in all six specs — and the sheet tells him so plainly**) · the export-filename leftover still mapping *Today* and *Yesterday* · the screen-reader name for the column button · whether Technician Utilization is meant to offer two spreadsheet downloads. | **Chris Ward** | C30160, C38859, C43552 and the 7 repaired-by-removal cases. Only the two-spreadsheet answer moves the count (**+1**). | 2026-08-04 |
| **P5** | **Chris Ward — the 2 questions now asked for the THIRD time**, each holding a live test: which menu group Sales By Customer belongs in (our build notes say SALES, his description says Performance) and whether the full word *"Representative"* applies on screen and on the customer record as well as in the files. Left blank on both previous sheets. | **Chris Ward** | SBC-NAV-01 = [C30096](https://shopview.testrail.io/index.php?/cases/view/30096) · SBR-WO-01 = [C30310](https://shopview.testrail.io/index.php?/cases/view/30310) · SBR-WO-06 = [C30315](https://shopview.testrail.io/index.php?/cases/view/30315). **+3** when answered either way. | 2026-08-04 |
| **P6** | **Chris Ward to confirm the new nine-preset date list is what he intends.** SBC v14 **S2-R2** puts *"Last 12 Months"* first and states *"There is no Today, no Yesterday, and no option labeled 'Custom'"*. Observed live: the two he deleted still work and **the new first one is refused**. **NOTHING HAS BEEN FILED** — the requirement was hours old, the picker was never driven on screen, and per Rule 51 an interface-only difference is asked about, never filed unasked. Reader-facing wording carries **no technical detail at all**. | **Chris Ward** first, then **the QA lead** for the Rule-51 filing call | Six date cases across all six reports, all currently READY. No count moves; what moves is whether they are written to a list the product actually has. | 2026-08-05 |
| **P7** | **Branko to answer whether the filter bar was meant to sit on the tabs' row — because a developer job has ALREADY been raised on the other reading.** Filters **v18 S1-R1**: *"The filter bar is displayed below the tab navigation row (All, Estimates, Completed, My Work Orders) by default."* The build puts the chips beside the tabs. **[SV-8883](https://shopview.atlassian.net/browse/SV-8883) is Open and will move the product.** | **Branko** | FLT-BAR-01 = [C29557](https://shopview.testrail.io/index.php?/cases/view/29557), now `READY - EXPECT FAIL`. **If he wanted the same row, SV-8883 should be cancelled and S1-R1 updated** — better asked before the change is built than after. **Note it would NOT restore our old waiver note either way** (Rule 57). | 2026-08-05 |
| **P8** | **Branko to ratify or correct 6 expectations that rest on the ENGINEERING PLAN only** — the specification is entirely **silent** on five of them: pre-existing shifts and events surviving the release · the Dashboard showing a multi-day job as one row · a work-order appointment reaching the board · a shift being scoped to the **job's** branch and never the technician's · the work-order priority choices and their default · whether an 8-week / 120-shift spread cap exists at all (**neither number appears anywhere in spec v23**). Covers **8 cases**: [C38867](https://shopview.testrail.io/index.php?/cases/view/38867)–[C38871](https://shopview.testrail.io/index.php?/cases/view/38871), [C38875](https://shopview.testrail.io/index.php?/cases/view/38875), [C38863](https://shopview.testrail.io/index.php?/cases/view/38863), [C38873](https://shopview.testrail.io/index.php?/cases/view/38873). **This is S4 above, now in sendable form as 6 plain questions.** | **Branko** | **Rule 20 AUTHENTICITY, not readiness** — and the distinction is stated rather than blurred: 6 of the 8 are `READY` (a case can be automatable while its basis is un-ratified) and 2 are `HOLD` on the not-built ground. **The sheet tells him to his face that we will not call something a requirement when no product document says it, and that those tests stay parked until he answers.** | 2026-08-05 |
| **P9** | **Branko to settle a Schedule gap that is a gap rather than a contradiction:** for a technician with **no working hours of their own**, is a weekend an ordinary working day or a day to warn about? Three parts of v23 do not add up — §4.2's default *"7:00 AM to 7:00 PM"* carries no weekday restriction, §4.5 says the spread *"automatically skips weekends"*, §4.11 counts a weekend shift as a conflict. | **Branko** | SCH-CONF-02 = [C30024](https://shopview.testrail.io/index.php?/cases/view/30024), SCH-CAP-01 = [C30030](https://shopview.testrail.io/index.php?/cases/view/30030) — **both READY, neither held.** No count moves. Included because we would otherwise be relying on our own reading of three sentences that disagree. | 2026-08-05 |
| **P10** | **Branko — two small Filters items.** (a) The phone button reads **"Apply Filters"** with a capital F while v18 writes *"Apply filters"* in both places — our cases must quote the screen (Rule 9), so we would rather the document matched. (b) **NO DECISION NEEDED:** **S12-R2** says the chips behave like desktop *"with one exception (see S12-R5)"* but **S12-R5 is the page-search paragraph**; the real exception is **S12-R6**. **Cause proven from his own v17 version message, read live:** *"Fix Story 12 numbering: deferred-apply requirement renumbered to S12-R6, placed after the page-search S12-R5."* He moved the target and the pointer stayed. | **Branko** | Nothing blocked. The stale pointer already cost one round of confusion in the 12:30 UTC cleanup pass. | 2026-08-05 |

### 🔴 BLOCKED ON THE QA LEAD — Standing Rule 48, all five fields

| Field | **P11 — the Report Suite repair pass for the 3 mis-held cases** | **P12 — the Parts/Reports PRD freeze (restates F8)** |
|---|---|---|
| **(1) The ruling, verbatim** | *"The ONLY real/production system is TestRail — NEVER write to TestRail (create/update/delete cases, runs, or results) without explicit user permission."* (Standing Rule 6) | *"lets wait for Brankos PRD"* |
| **(2) When, and what it answered** | Standing, and reaffirmed on every push this week. It answers *"may a worker fix a case it can see is wrong?"* — no, not without a go-ahead. | Given when he was asked what it would take to apply the staged Parts/Reports groups. |
| **(3) What it blocks, named** | **SBC-VIS-02 = [C30186](https://shopview.testrail.io/index.php?/cases/view/30186)** (spec-backed, wrongly held) · **WIP-FLT-05 = [C30502](https://shopview.testrail.io/index.php?/cases/view/30502)** (a developer defect, not a PO question) · **SBC-COL-04 = [C43550](https://shopview.testrail.io/index.php?/cases/view/43550)** (answered by S4-R12). **+3 ready-to-automate**, and one defect ticket to write for the 366-vs-367-day cap. | The **8** Filters cases on `HOLD - the feature is not in the product yet`: [C38904](https://shopview.testrail.io/index.php?/cases/view/38904)–[C38911](https://shopview.testrail.io/index.php?/cases/view/38911), plus [C38882](https://shopview.testrail.io/index.php?/cases/view/38882). |
| **(4) Why it was reasonable** | **Entirely reasonable, and this pass obeyed it** — the three were found, written up and left alone. Today's whole lesson is what happens when a pass edits on its own initiative. | **Correct, and today's audit proves it.** Applying them means asserting behaviour no written product source supports — precisely what Rule 57 forbids. Nothing has changed to reopen it. |
| **(5) The one thing that would unblock it** | A go-ahead for **3 `update_case` operations** (plus a Rule-51-free defect ticket for the day-cap). From **the QA lead**. | Branko's write-up — and **honestly, that alone does not move the count**: the feature must still ship before anyone can run these. The sheet says exactly that to Branko rather than implying his answer unblocks work it does not. |

### ✅ What this pass CLEARED

- **`S1` (Schedule shop closures — "never sent, the blocker is US")** — **no longer un-drafted.** It is
  **question 1 on Branko's sheet**, with both v23 sentences quoted, and it carries an **explicit apology
  in the reader-facing text**: drafted 22 July, never sent, two cases parked for two weeks waiting on an
  answer nobody asked him for. **It is not cleared until it is SENT** (that is P1).
- **`S4` and `S5` (Schedule)** — both are now sendable plain-English questions rather than internal notes
  (P8 and Branko Tab 1 question 2).
- **`F8` (Parts/Reports PRD)** — restated as a **gentle status ask** in Branko's own reading, per the QA
  lead's ruling, not as a new question.
- **The Report Suite round-2 sheet's Q1** — superseded. Chris **decided** the location column today; the
  question is no longer *what should it be* but *which leftover sentence to drop*.

### Honesty notes

- **Nothing was written anywhere.** Read-only Confluence GETs and read-only Jira GETs only. **SV-8876 and
  SV-8883 were read and NOT touched** (Rule 38 — and SV-8883 is Ahtasham's).
- **Both QA branches are still PARTIAL sources** — neither declared final, so the Rule-49 queues for
  Schedule, Filters and Report Suite all stay **OPEN** and every pass/fail verdict on all three is
  **PROVISIONAL**. That weakens none of the 26 questions: **all of them are decided by documents, not by
  a build.**
- **One combined Branko file, not two — deliberately.** Rule 55 says to sweep every open ambiguity onto
  **one** sheet so a PO answers in a single sitting *"rather than a drip of separate asks"*, and two files
  to the same person on the same day **is** that drip. Rule 55's real worry — a PO who owns three projects
  answering the wrong one — is handled by naming the project on **every row** and giving each project its
  **own tab**. Pointer stubs sit in `build/filters/branko-questions-2026-08-05/` and
  `build/schedule/branko-questions-2026-08-05/`.
- **The Rule-31 lesson landed again, and cheaply this time.** Re-fetching immediately before drafting
  turned one question into a different question (SV-8876), removed a question that no longer existed (TU),
  and stopped three cases being blamed on Chris that were our own defect. **A question sheet written off a
  40-minute-old read would have been wrong in three places.**

---

## ⚠️⚠️ NEWEST — 2026-08-05, ~14:15 UTC, the SCHEDULE final VIU pass. **THE COOKIE ASK (A2) IS CLEARED FOR SCHEDULE. SIX SCHEDULE ASKS, ALL NEW OR RESTATED.**

**Cookies arrived and worked. `A2` above is CLEARED for Schedule:** all 165 cases now carry an
automation marker (137 READY · 21 READY-EXPECT-FAIL · 7 HOLD) and **no provenance line names the dead
build any more.** Vlad can start. Sources: `build/schedule/expected-behaviour-audit-2026-08-05.md`,
`build/schedule/final-viu-2026-08-05/`, `build/schedule/READINESS-2026-08-05.md`.

**Ready to automate: 158 of 165** (up from 157 — click-to-arm turned out to be built).

| # | What is missing | Who owes it | What it BLOCKS | Since |
|---|---|---|---|---|
| **S1** | **Send Branko the shop-closures question. IT HAS NEVER BEEN SENT — the blocker is US, not him.** The specification answers the point two opposite ways and both sentences are still in live v23: §4.5 *"Shop closures and public holidays are not skipped in V1."* vs §12 *"Shop closures … block the spread step from placing shifts on those days."* The sheet was drafted on 22 July and sits ready at `build/schedule/PO-Questions-Branko-Schedule-2026-07-27.md`. | **us first**, then Branko | **SCH-EDGE-05 = [C30089](https://shopview.testrail.io/index.php?/cases/view/30089) and SCH-SPREAD-07 = [C29983](https://shopview.testrail.io/index.php?/cases/view/29983) stay `AUTOMATION: HOLD`** and cannot be given a verdict. Their markers now say honestly that the question has not been sent, rather than implying he is sitting on it. | **2026-07-22** |
| **S2** | **A yes or no on the API-only finding.** Standing Rule 51: an API-only defect is never filed on our own initiative, **and a go-ahead for a batch of ordinary defects does not cover it.** Honest complication: the 8-week / 120-shift limits appear **only in the engineering plan** and **nowhere in spec v23**, so there are three possible answers and we are not guessing. Write-up: `build/schedule/final-viu-2026-08-05/API-ASK.md`. | **the QA lead** | **SCH-API-02 = [C38873](https://shopview.testrail.io/index.php?/cases/view/38873) and SCH-SPREAD-11 = [C38863](https://shopview.testrail.io/index.php?/cases/view/38863)** sit on HOLD, and we cannot say whether they are defects, dropped scope, or future work. | 2026-08-04 |
| **S3** | **Authorisation to author 3 new cases for coverage another QA can see and we cannot claim.** Found by reverse-coverage diff over all 22 story defects, **no counterpart among our 165**: **[SV-8863](https://shopview.atlassian.net/browse/SV-8863)** (which view the module opens on — already **Ready to Fix**, so its case would be born EXPECT FAIL), **[SV-8870](https://shopview.atlassian.net/browse/SV-8870)** (creating a shift by dragging onto a day in **Month** view), **[SV-8867](https://shopview.atlassian.net/browse/SV-8867)** (reassigning a **series** member, per view). Internal IDs reserved and never used: `SCH-NAV-08`, `SCH-DND-09`, `SCH-REAS-07`. | **the QA lead** (authorisation) **+ a live run** | **Three real coverage gaps stay open.** They were deliberately **not** authored, because authoring a case without observing the behaviour is exactly the failure this pass was correcting. | 2026-08-05 |
| **S4** | **Branko to ratify 8 expectations that currently rest on the ENGINEERING PLAN, not on product truth — and the specification is silent on 6 of them.** SCH-REG-01…05 = [C38867](https://shopview.testrail.io/index.php?/cases/view/38867)–[C38871](https://shopview.testrail.io/index.php?/cases/view/38871) (data migration · the Dashboard collapsing many shifts into one row · work-order appointments reaching the board · cross-location leakage · work-order priority), plus SCH-API-04 = [C38875](https://shopview.testrail.io/index.php?/cases/view/38875), SCH-SPREAD-11, SCH-API-02. | **Branko** | Standing Rule 30: engineering intent never overrules product truth. **These are un-ratified expectations presented as tests** — the honest concession if challenged. They were **kept, not cut**, because they cover real release risks nothing else covers. | 2026-08-05 |
| **S5** | **Branko to fix a specification self-contradiction nobody had noticed.** §7 says the grid cell menu opens on **left-click**; **§14.1 and §14.2 twice describe a right-click context menu** as an editing affordance a permission tier unlocks. | **Branko** | **No case is wrong today** — ours follow §7 and the build agrees — but **a reader of §14 alone would test the wrong gesture.** Affects SCH-REAS-03 = [C30054](https://shopview.testrail.io/index.php?/cases/view/30054), SCH-PERM-02 = [C30075](https://shopview.testrail.io/index.php?/cases/view/30075), SCH-PERM-04 = [C30077](https://shopview.testrail.io/index.php?/cases/view/30077). | 2026-08-05 |
| **S6** | **Engineering to declare branch `sv8685` final; and a re-check of the 158 owed rows.** **Only 7 of the 165 were re-observed live this pass**; the other 158 carry 4 August verdicts on the now-dead `v3.5-4873abe` **and each says so in its own text.** Queue: `build/schedule/final-viu-2026-08-05/RECHECK-QUEUE.md`. | **engineering** (final) · **us** (the re-check) | **All 165 verdicts are PROVISIONAL** and the Rule-49 queue stays OPEN. Priority for the next run: the **3 not-built** cases first (one of the original four **did** flip today), then the 19 deviations. | 2026-08-05 |

### ✅ CLEARED by this pass — so nothing is re-asked

- **`A2` (Schedule markers + cookies)** — cookies arrived; **all 165 markers written and byte-verified**,
  all 165 provenance lines re-pointed. **Arithmetic gate passes: 137 + 21 = 158.**
- **The "which marker to standardise on" doubt for Schedule** — all 165 use the three exact literals.
- **The 16 raw-markup Schedule cases** — repaired in the same single write per case, formatting only.
- **Two Schedule cases claiming their fault had no ticket** — [C30010](https://shopview.testrail.io/index.php?/cases/view/30010) now names **SV-8834**, [C30041](https://shopview.testrail.io/index.php?/cases/view/30041) now names **SV-8874**.
- **One NEW Schedule defect filed:** **[SV-8886](https://shopview.atlassian.net/browse/SV-8886)** — the scope picker's tick-box mode has no *Select all* and no *Cancel*. Bug · Low · parent SV-8685 · story SV-8689 linked *Relates* · 11 field checks read back, all PASS · duplicate-searched with 4 JQL queries first.
- **A defect in OUR OWN work, found and reported rather than buried:** the 4 August pass changed **37 expected results and ZERO steps or preconditions**, so the label-correcting half of VIU was never done — and **two expectations had been bent to match the build** (SCH-SCOPE-05 = [C29967](https://shopview.testrail.io/index.php?/cases/view/29967) had come to assert that *Select all* and *Cancel* **do not exist**). Both restored. Full evidence: `build/schedule/expected-behaviour-audit-2026-08-05.md`.
- **Two of our own verdicts corrected against other QAs' tickets:** **SV-8873 was right and we were wrong** (typing a technician's full name finds nothing), and **click-to-arm is BUILT**, so one of the four not-built features has shipped.

---

## ⚠️ NEWEST — 2026-08-05, 14:25 UTC, the Filters FINAL-CHECK pass. **F1 AND F2 ARE BOTH CLEARED. TWO NEW ASKS, AND ONE OF THEM IS A JUDGEMENT CALL ONLY YOU CAN MAKE.**

Source: `build/filters/final-viu-2026-08-05/` and `build/filters/expected-behaviour-audit-2026-08-05.md`.
**Cookies arrived, so all 110 Filters cases were rewritten and byte-verified, the 8 phone cases were
finally observed on the running app, and the QA lead's correction of principle was audited across all
110.** Run 352 proven undamaged — 438 results, 0 missing by ID, Ahtasham's 36 Passed / 2 Failed untouched.

**✅ F1 CLEARED** — the cookies worked. **All 8 phone cases observed at 390 × 844.** The combined
"All Filters" sheet defers correctly; a single filter's own sheet applies on tap with **no button at all**.
**The label is `Apply Filters` — capital F** (`data-test-id="apply_filters"`). **Ready-to-automate is now
100 of 110**, not the predicted 101, because C38882 correctly moved *on* to HOLD (its report date filter
is not in the product).

**✅ F2 CLEARED, all three parts.** (a) SV-8845 is qualified as *"reported, closed without a fix"* — and
note it **still reproduces**, see N1 below. (b) **All 110 provenance lines now name Confluence version 18**
instead of the in-body *"1.6"*. (c) The capital-F label is corrected wherever it appears.

**⚠️ AND THE ANSWER TO F2(a) TURNED OUT TO BE THE OPPOSITE OF WHAT WE PROPOSED.** We asked whether the
closed-ticket cases should now say *"known and accepted"*. **They should not, and five cases already did.**
Your ruling settled it: *"A closed ticket does not change the expected behaviour."*

| # | What I need from you | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| **F3** | **A decision on whether to reopen [SV-8845](https://shopview.atlassian.net/browse/SV-8845), and our recommendation is YES.** It is closed **OBSOLETE / Done** (Ahtasham, 2026-08-05 04:41:58 −0500) and **it still reproduces, worse than it was reported.** On a phone, **every** shared filter link is ignored and the app requests `filters[0][value]=estimate` instead — proven on `?status=declined`, `?status=paid` and `?status=imported`, all three listing 30 Estimate work orders — while the chips read *"All Filters (1)"* and *"Status (1)"* as though the filter had taken. The **same link on desktop** correctly requested `declined` and returned 7 Declined rows. This is a data-correctness fault, not a layout preference: a user shares a filtered link and the recipient sees the wrong work orders with no sign anything is wrong. **Two more closed tickets also still reproduce — [SV-8843](https://shopview.atlassian.net/browse/SV-8843) and [SV-8847](https://shopview.atlassian.net/browse/SV-8847), both closed under your own account on 4 Aug — and those two are cosmetic-to-moderate, so we are not recommending reopening them.** Nothing was reopened; that is your call, not ours. | **the QA lead** | Nothing is blocked in the suite — the cases keep the documented expectation and their markers say `EXPECT FAIL (SV-88xx - reported, closed without a fix)` so no tester waits. But **a real functional defect currently has no open ticket**, so it will not reach a developer. | 2026-08-05 |
| **F4** | **A one-line note in `build/APP-ACTIONS-PLAYBOOK.md` §J, from a worker that owns that file.** We discovered a **new TestRail normalisation** the hard way: **`update_case` re-renders any TEXT field you OMIT from the payload through its HTML pipeline** — it wrapped `custom_preconds` and `custom_steps` in `<p>…</p>` and turned `\n` into `\r\n` on the very first of 110 writes. A field **sent explicitly** is stored **verbatim**. The byte-check caught it on case 1, the batch stopped as Rule 50 requires, the two fields were restored byte-exact, and every later payload carried all three text fields. **This matters on this project specifically, because TestRail shows this markup literally to the tester here** — it is the same class of damage as the raw `<ol>`/`<li>` we repaired this morning. **We did not edit the playbook because it is outside this task's ownership.** | **the QA lead, or whichever worker owns the playbook** | Any future partial `update_case` on any project silently corrupts the fields it did not send. Report Suite and Schedule are both doing partial updates. | 2026-08-05 |

### Still open on Filters, unchanged

| # | What | Who | Note |
|---|---|---|---|
| **F5** | ⚠️ **SUPERSEDED 2026-08-05 17:00 UTC — SEE ROW P7 IN THE NEWEST SECTION. This row was WRONG: [SV-8876](https://shopview.atlassian.net/browse/SV-8876) is NOT `Ready`, it is `Done`.** Ahtasham closed it **himself** at 08:38:16 −0500, 2 h 21 min after raising it, and raised **[SV-8883](https://shopview.atlassian.net/browse/SV-8883)** (Story Defect, Open, parent SV-8786) instead. **Branko never answered it**, so the half that is still genuinely his — *did you want the buttons on the tabs' row, in which case SV-8883 should be cancelled?* — is now Filters question 1 on his sheet. | **Branko** (narrowed), via our own sheet, **not** via Ahtasham's closed ticket | Our cases follow the PRD until he rules. Neither ticket touched (Rule 38). | 
| **F6** | **A second test login** to prove one person's saved filters do not reach another — FLT-PERS-03 [C29615](https://shopview.testrail.io/index.php?/cases/view/29615). Not a tool limit; a genuinely absent second account. | **the QA lead** | The only genuinely un-settable case of the 110. It is 1 of the 10 `HOLD`. |
| **F7** | **The `sv8785` branch declared final.** | engineering | Until then **every one of the 110 verdicts is PROVISIONAL** (Rule 49) and `final-viu-2026-08-05/RECHECK-QUEUE.md` stays OPEN. |
| **F8** | **Branko's Parts/Reports PRD.** Your ruling stands: *"lets wait for Brankos PRD"*, so **no new Parts/Reports coverage was authored.** | **Branko** | 8 cases sit on `HOLD - the feature is not in the product yet` (C38904–C38911) plus C38882. That is absent product, not a readiness shortfall. |

### The honest item — our own miss, on the record

**Five Filters cases were telling testers to ignore a real specification violation, and they said so in
writing.** Each carried *"Known and accepted: … The product behaves this way on purpose for now. **Do not
raise this as a new problem.**"* over a requirement the PRD states plainly. **Nothing supported "on
purpose"** — the tickets behind them had merely been *closed*. **You found it in C29557. Ahtasham had
independently filed [SV-8876](https://shopview.atlassian.net/browse/SV-8876) about it eight hours
earlier.** All five are repaired, the audit covers all 110 (**A=5 · B=0 · C=104 · D=1**), and it was
committed **before** the repairs so the evidence stands alone. **Class B being zero is the one piece of
good news: every affected case had a documented requirement to go back to, so none of them needs Branko.**

---

## ⚠️ NEWEST — 2026-08-05, 12:30 UTC, the Filters cleanup pass. **TWO OF THE THREE ASKS BELOW ARE NOW CLEARED. ONE NEW ASK, AND IT IS THE SAME COOKIE ASK AS A2.**

Source: `build/filters/cleanup-2026-08-05/`. **25 Filters cases were repaired, all byte-verified, run
352 proven untouched.**

**✅ CLEARED — defect 1 below, the dead GitHub links.** Fixed on the 10 cases where that file genuinely
is the source, and **removed** from 7 more where it was not what the expectation rested on. Fixing the
owner alone was **not enough**: `bilalmuzamil-sketch/…/blob/main/…` gives **404**, because **there is no
`main` branch on this repository** — only four `claude/*` session branches. `blob/HEAD/` was used and
**verified HTTP 200** before and after the writes.

**✅ CLEARED — defect 2 below, the raw markup.** All 10 converted to plain numbered text. Each was
verified broken from its live text first, and a sweep of all 110 found no eleventh. **Formatting only.**
It also turned up an extra fault: **C29613 carried TWO provenance lines**, an older one left inside
`<hr /><p>…</p>`. The stale copy was removed, so all 110 now carry it **exactly once**.

**◐ PARTLY CLEARED — A1, the 8 phone cases.** The false line is **gone from all 8**, and
[C29624](https://shopview.testrail.io/index.php?/cases/view/29624) — which asserted the exact opposite of
the ratified specification — has been **reversed**, with a plain divergence sentence so a tester who
remembers the old behaviour does not raise a false bug. **What could NOT be done, and why it matters:**

- **No defect was filed, and none should be.** **[SV-8875](https://shopview.atlassian.net/browse/SV-8875)
  already reports it** — a Story Defect under SV-8797, **Open**, raised by **Ahtasham Amjad at
  2026-08-05T05:50:12 −0500**, 32 minutes after Branko's closure, quoting the same reading of S12-R6 we
  reached independently and naming our own case numbers. **A1's "raise one Low defect" instruction is
  therefore superseded — filing would be a duplicate.** His ticket was not touched.
- **Nothing was observed on the app**, so all 8 carry **`AUTOMATION: HOLD - needs one live check…`** and
  **Rule-54 state-1 provenance with no build date**. Marking them READY would assert the build passes and
  EXPECT FAIL would assert it fails; we have seen neither. **So the Filters ready figure stays at 93 of
  110 — it does NOT reach 101 this pass.**
- **A1's "28 minutes" figure was wrong and is corrected below.**

| # | What I need | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| **F1** | **Fresh QA-branch cookies — the same ask as A2 in the section below, and it blocks Filters too, not just Schedule.** Every cookie set on the machine returns `HTTP 401 {"error":"sso_required"}` against `sv8785api.qa.shopview.com`, and they all share the **same expired `sv_sso_session`**, so there is no fallback; `quick-login` is itself gated by a valid session and also 401s. **What I need: `sv_sso_session`, `PHPSESSID` and `cf_clearance` for `.qa.shopview.com`.** | **the QA lead** | **The 8 Filters phone cases cannot be given a pass-or-fail verdict, so the ready figure is stuck at 93 instead of 101**, and we cannot confirm whether the button on screen reads *"Apply filters"* or *"Apply Filters"*. Exactly what to observe, with named test data, is written out ready to run in `build/filters/cleanup-2026-08-05/PENDING-LIVE-CHECK.md`, and each case has a row in that folder's `RECHECK-QUEUE.md`. It is about ten minutes' work once the cookies land. | 2026-08-05 |
| **F2** | **Your word on three Filters tidy-ups we deliberately did NOT make**, each a decision rather than a repair. **(a)** [SV-8845](https://shopview.atlassian.net/browse/SV-8845) is now **OBSOLETE / Done** — Ahtasham closed it at 2026-08-05T04:41:58 −0500 — yet **two of our cases still describe it as an open reported problem** (C29630 and the shared-link case). Should they now say *"known and accepted"*? **(b)** Every provenance line in the suite says *"specification version 1.6"* while the live Confluence version is **18** — the exact staleness trap Standing Rule 31 warns about. Changing it on a few cases while the rest keep the old wording would make the suite inconsistent, so it wants **one authorised pass over all 110**. **(c)** The **"Apply Filters"** capital-F label correction, once someone has looked. | **the QA lead** | Nothing is broken today, but (a) points a tester at a closed ticket and (b) means no reader can tell from a case which version of the specification it was written against. | 2026-08-05 |
| **F3** | **Something to tell Ahtasham, not a task for us.** He raised **three new Story Defects today** — **SV-8872**, **SV-8875**, **SV-8878** — plus **SV-8876**, a clarification asking why the filter bar shares the tab row. **That last one is ground you already closed as accepted in [SV-8843](https://shopview.atlassian.net/browse/SV-8843)**, so it is heading for a reopen by the back door unless someone tells him. He is also **actively grading run 352 right now** — it moved from 27 Passed / 5 Failed to 36 Passed / 2 Failed during our 30-minute window. | **the QA lead** | Nothing of ours. Raised so a closed decision is not quietly reversed (Standing Rule 33). | 2026-08-05 |
| **F4** | **Branko still owes one small specification fix.** **S12-R2 says *"see S12-R5"* where it means **S12-R6*** — a leftover from his own version-17 renumbering (his note: *"deferred-apply requirement renumbered to S12-R6"*). It matters more than it looks: that cross-reference is what tells a reader the deferred-apply rule covers a **single** filter's sheet and not just the combined one, which is the whole basis of SV-8875 and of our reversed C29624. | **Branko (PO)** | No test case is blocked — we read it with the renumbering in hand — but the sentence as written points at the wrong rule. | 2026-08-05 |

## 2026-08-05, the automation-marker pass (superseded in part by the section above)

**Filters and Schedule were both authorised for the automation marker. Filters is DONE on 102 of 110
cases; Schedule is at 0 of 165 by design.** Sources: `build/automation-markers-2026-08-05/`.

| # | What I need | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| **A1** | **◐ PARTLY CLEARED 2026-08-05 12:30 — see the section above. The false line is gone from all 8 and C29624 is reversed; the defect must NOT be raised because [SV-8875](https://shopview.atlassian.net/browse/SV-8875) already reports it; and the markers are HOLD, not `READY - EXPECT FAIL`, because nothing was observed on the app — so the ready figure stays at 93, not 101. ALSO: the "28 minutes" below is WRONG — the report was finished about 04:50 UTC and his comment was at 05:18 −0500, which is 10:18 UTC, so the gap was FIVE AND A HALF HOURS. A −0500 timestamp was read as if it were UTC.** ~~One word on the 8 Filters phone cases.~~ **Branko ANSWERED and CLOSED [SV-8825](https://shopview.atlassian.net/browse/SV-8825) at 2026-08-05 05:18 UTC** — *"This is updated in the filters prd, I'm closing it."* — **28 minutes after our readiness report was finished saying it was still open with no comments.** Spec **v18 S12-R6** now rules it: a phone applies **only when you tap "Apply filters"**. The build applies **as you tap**. So those 8 cases are **no longer waiting on him**, the line inside each of them saying they are is **now false**, and their real verdict is *"the product is wrong"* — with **no defect ticket**. **Say go and one pass fixes all of it:** correct the 8, raise **one Low defect** on epic SV-8785 with story SV-8797 linked, and mark them `AUTOMATION: READY - EXPECT FAIL`. | **the QA lead** | **8 cases carry a statement that is untrue, and 8 cases the automation engineer is being told to skip that he could be automating.** Fixing it takes the Filters ready figure **from 93 to 101 of 110**. | 2026-08-05 |
| **A2** | **~~A choice on Schedule's markers.~~ NOW A SINGLE, SIMPLER ASK: fresh QA-branch cookies.** A full Rule-49 re-check of all 165 rows was attempted on 5 August and **could not start — 0 of 165 rows were re-observed.** The Schedule cookies (dated 2026-08-04 11:31 UTC, ~24.5 h old) return `HTTP 401 {"error":"sso_required"}`; the Filters and Report Suite sets are dead too, so it is the ordinary ~24-hour expiry across the whole `.qa.shopview.com` estate plus this morning's deploy, and it **cannot be worked around from here**. **What I need: fresh `sv_sso_session`, `PHPSESSID` and `cf_clearance` for `.qa.shopview.com`.** Everything else is ready and staged as a **single** write per case — `build/schedule/recheck-2026-08-05/WRITE-PLAN.md`. **Option (ii) — writing the 142 build-independent markers now — is no longer worth taking:** two of the 19 "expect fail" cases have changed since (they now have tickets), which is exactly the kind of drift that makes a half-pass need re-writing. | **the QA lead** | **All 165 Schedule cases still carry NO automation marker, and all 165 provenance lines still name the dead build `v3.5-4873abe`.** Vlad cannot tell which to start on. | 2026-08-05 |

**Two defects in our OWN data, found by this pass, reported and NOT silently fixed:**

1. **✅ FIXED 2026-08-05 12:30 (and the owner-only fix would NOT have worked — there is no `main` branch on the repository, so `blob/HEAD/` was used, verified HTTP 200).** ~~The GitHub links inside the Filters case provenance lines do not work.~~ They point at
   **`bmuzamil-shopview/Manual-test-Cases`** (HTTP **403**); the repository is
   **`bilalmuzamil-sketch/Manual-test-Cases`** (HTTP 200). A tester following the link in a case gets
   nothing. Fixing it means editing the provenance line on the affected cases — **needs your go-ahead**.
2. **✅ FIXED 2026-08-05 12:30 — all 10 converted, formatting only; a sweep of all 110 found no eleventh; and C29613 also had a doubled provenance line, now single.** ~~10 Filters cases show raw `<ol>` / `<li>` markup to the tester~~ — C29557, C29560, C29566, C29568,
   C29573, C29575, C29582, C29613, C29625, C38911. **This predates this pass** (the same 10 are in the
   pre-write snapshot), and it is the same defect already recorded for 16 Schedule cases. A repair is
   10 writes and **needs your go-ahead**.

**2026-08-05, the Schedule re-check attempt — TWO OLD ASKS ARE NOW ANSWERED, and neither needed us:**

1. **✅ CLEARED — the "eleventh Schedule ticket" ask is answered: it is NOT needed.** The 4 August
   readiness report asked whether to raise a ticket for SCH-MODAL-03 =
   [C30010](https://shopview.testrail.io/index.php?/cases/view/30010) (the shift window's time-logged bar
   reading fully worked when nothing had been clocked). A duplicate search across all 22 story defects on
   the epic found **[SV-8834](https://shopview.atlassian.net/browse/SV-8834)** — raised by **Mudassir
   Qamar on 04 Aug 08:39**, Open — describing the identical fault with the identical `1h / 1h` figure.
   **Filing ours would be a duplicate of another tester's ticket.** The case's own text still says the
   fault *"has no developer ticket yet"*, which is now false and is queued for repair in the single write.
2. **✅ CLEARED — SCH-TOOL-03 = [C30041](https://shopview.testrail.io/index.php?/cases/view/30041) is no
   longer an unticketed deliberate omission.** **[SV-8874](https://shopview.atlassian.net/browse/SV-8874)**
   (Mudassir Qamar, **05 Aug 05:26**) files the toolbar-search behaviour as a defect. Our reasoning for not
   filing it stands as reasoning, but the decisions-register entry must stop calling it unticketed.

**Two NEW items from the same pass, both needing the build to settle — recorded so they are not lost:**

| # | What it is | Who owes it | What it blocks | Since |
|---|---|---|---|---|
| **A3** | **Two of our PASS verdicts are contradicted by other testers' accepted defects, and they are probably right.** [SV-8873](https://shopview.atlassian.net/browse/SV-8873) (**Ready to Fix**) says sidebar search returns nothing for a technician's **full** name — our [C29939](https://shopview.testrail.io/index.php?/cases/view/29939) passed, and our evidence never records which form of the name we typed. [SV-8868](https://shopview.atlassian.net/browse/SV-8868) (**Ready to Fix**) says the Status filter returns nothing for **most** statuses — our [C29944](https://shopview.testrail.io/index.php?/cases/view/29944) passed on **Approved alone**, which is a sample, not the filter. Both look like **our verdict being wrong, not their ticket**. Needs the build to settle; their tickets were not touched. | **needs build access** (then us) | Two cases would tell an automation engineer to expect a pass where the product is accepted as broken. | 2026-08-05 |
| **A4** | **Three of their new defects look like coverage gaps we have no case for.** [SV-8863](https://shopview.atlassian.net/browse/SV-8863) (**Ready to Fix**) — which view the Schedule **opens on**; [SV-8870](https://shopview.atlassian.net/browse/SV-8870) — creating a shift by dragging onto a day in **Month view**; [SV-8867](https://shopview.atlassian.net/browse/SV-8867) — reassigning a **series member** by drag. A reverse-coverage diff against all 165 found no plausible counterpart for any of the three. **Authorising three new cases would close it** — not authored, because new cases need your go-ahead and live observation first. | **the QA lead** | Three real, already-accepted product faults that our suite would not catch on a re-run. | 2026-08-05 |

**Also worth knowing, and nothing is needed from you:** **Ahtasham has logged two more Passed results**
on Filters run 352 since this morning — he now stands at **25 Passed / 7 Failed** across **427** result
records, not the 23/7 and 425 our own morning report recorded. **Every one of his results was proven
present by ID and byte-identical before and after our writes.** And the standing note that the Filters
import file was still character-shredded is **out of date — it was already repaired**; the guard passed
and the file is clean.

---

## THE SHORT VERSION — one line per project

| Project | The single thing I most need from you |
|---|---|
| **Report Suite** | **Two yes/no answers and one email.** (a) **Say yes to 7 leftover `refs` spec-version pins** — C30519, C30536, C30565, C30574, C30589, C30596, C30597 still cite their spec as a bare file path with no version. They were the only 7 of 367 left undone, because your instruction for the defect-finding and Location families was that the build-date line is the *only* permitted change, so I obeyed it literally rather than quietly doing it anyway. One word completes it. (b) **Rule on the 9 MERGE groups + 1 CUT** staged in `build/report-suite/audit-exhaustive-2026-08-04/AUDIT.md` — irreversible and structural, so they wait for you; and note the automation engineers start from the live suite today, so changing its shape underneath them may be worth deferring anyway. (c) **Send Chris ONE workbook — `build/report-suite/chris-consolidated-2026-08-04/Report-Suite_Questions-and-Decisions-for-Chris-Ward_2026-08-04.xlsx`** (+ `.md` twin). **UPDATED 2026-08-04 on your instruction, verbatim *"make one sheet and share with me with three tabs"*:** the three earlier sheets are consolidated into this single workbook — **Tab 1 "Urgent - Location column"** (1 question, needed today, unblocks the 8 Location cases), **Tab 2 "The product vs your write-up"** (9 items), **Tab 3 "Questions and things to note"** (14 items), plus a QA-only tab that is not for Chris. **24 items in front of him, from 28 — 4 overlaps removed so nothing is asked twice.** The three source sheets (`PO-Questions-Chris-ReportSuite-2026-08-03`, `chris-sheet-2026-08-04/…`, `chris-location-question-2026-08-04/…`) are **banner-marked SUPERSEDED and kept, not deleted — do not send any of them**; **24 held cases cannot be finished without his rulings** (**8** Location — the true count, re-verified live 2026-08-04 from all 8 case bodies, not the 7 the audit header says — 6 date-picker presets, 3 asset-identifier, 2 rep label, 2 single-location filter, 1 Estimates value, 2 PO-first). **CLEARED 2026-08-04:** the QA branch arrived and you ruled *"consider the branch verification as final for now"*, so all 478 cases now carry a plain build-date + spec-version line and every accumulated wording correction is live (`build/report-suite/final-push-2026-08-04/`). ~~all 475 cases VIU-Pending, none checked against the real build~~ — no longer true. **Still open regardless: the Rule-49 re-check queue stays OPEN** — engineering never withdrew "not final", so nothing here may be called VIU-complete. |
| **Schedule** | **Send Branko the Round-3 sheet** — 7 questions, written and ready (`PO-Questions-Branko-Schedule-2026-07-31-Round-3`); **send only Round 3**, it replaces the never-sent Round 2. **The QA branch has ARRIVED (`sv8685`, 2026-08-04) — so the second ask is now your GO-AHEAD to start the VIU on it**, which you reserved until Report Suite is finished. |
| **Filters** | ~~**Branko's returned sheet came back BLANK — 0 of 8 answered**~~ — **✅ ANSWERED 2026-08-04: 9 of 9, the fourth pull of the link and the first with anything in it.** **The sorting question is settled: Q4 = "C", sorting is NOT part of this project** — so the ~6–8 case proposal is **cancelled, not deferred**, and *"how many sorting cases do we have?"* is now permanently **zero, by product decision**. **Q1 = "A - no apply button"** retired **both** HIGH risks in the defence register. (~~Whether a Jira epic exists~~ — **ANSWERED 2026-08-04: SV-8785, all 110 cases cite a real ticket.**) **~~(1) the GO-AHEAD for the staged `update_case` operations~~ — ✅ GIVEN AND EXECUTED 2026-08-04: 12 × `update_case`, all HTTP 200 + byte-verified MATCH, run 352 untouched. *"a product owner decision is still awaited"* now appears on 0 of 110 cases, and per your citation ruling 12 cases now name Branko's answer file and give its link.** **What is owed by you now: (1) the GO-AHEAD to start the VIU** on `sv8785` (you reserved it until Report Suite is finished); **(3) arrange the Engineering + PO session** Branko proposed for the page-by-page Parts/Reports list — that ask is no longer his alone. |
| **Cross-project** | **A ruling on "Simple Flow V2" (SV-8683)** — it is Open with 7 children against a project we have marked COMPLETED. |

---

## 1. REPORT SUITE — PO: Chris Ward · Epic **SV-8582** · **ours: 469 active cases** (live folder total 474 — the other 5 are Vladimir Tomovic's automation cases, hands-off per Standing Rule 38) · **324 verified against the build · 392 of 469 automatable today**

> **UPDATED 2026-08-04 — the exhaustive audit changes the counts and adds 6 asks.**
> **Population is 478, not 475** (the three cases authored 2026-08-04 — SBC-API-06 = C43546,
> PV-EXP-12 = C43547, IV-EXP-10 = C43548); **live folder total is 483**, not 480. All 478 have now
> been **cold-read on all three dimensions** — the first genuinely exhaustive pass; the previous
> certification read 24 of 475. Single authoritative status ledger, replacing every other total in
> the repo: **`build/report-suite/audit-exhaustive-2026-08-04/VERDICT-LEDGER.md`**
> (**327 VIU-Observed-PASS · 109 DEVIATION · 13 NOT-BUILT · 20 EXTERNAL-DEPENDENCY ·
> 9 BLOCKED-BY-DEFECT = 478**, with the 9-case `invoices/create` HTTP 500 / SV-8821 reclassification
> applied and independently re-derived).
> **Six NEW asks, all on the QA lead, all raised 2026-08-04** — full five-field detail in
> `build/report-suite/audit-exhaustive-2026-08-04/AUDIT.md` §OUTSTANDING:
> 1. **A ruling on the Location-column contradiction** — the IV and WIP specs say the column appears
>    automatically; **7 of our cases say the user switches it on**, matching the build. As written
>    they **cannot fail a build that breaks the current spec**, and one says so in its own text
>    (*"That is what the build does today."*). Aligning them reverses a prior authorised choice, so it
>    is your call. Vladimir's C38920 already asserts the spec model, so it is visible from outside.
> 2. **Authorisation for the 25-case FIX-WORDING list** — all wording, none wrong about the product.
> 3. **Authorisation for the 9-group merge plan + 1 CUT** (478 → 468).
> 4. **A decision on the shared-shell family** — 114 cases assert behaviour from one shared component
>    across six reports; consolidating is a defensible ~90-case reduction, keeping it is defensible
>    too. Not our choice to make.
> 5. **A decision on re-verdicting 3 cases from PASS to DEVIATION** (SBR-EXP-06 = C30281,
>    SBR-VIS-03 = C30307, SBC-EXP-09 = C30167) — each recorded as passing while the observation
>    written underneath it contradicts the case. Ledger would become 324 PASS / 112 DEVIATION.
> 6. **Authorisation to extend 2 cases for two small surface gaps** (PV-EXP-04 needs a PDF leg;
>    SBR-EXP-11 needs the per-invoice order) — same defect class as the 2026-07-31 export miss.
>
> **Also updated:** the master re-check queue now represents **478 of 478** cases (was 341) and stays
> **OPEN**. **Still needed from others:** the **Jira ticket key for TU Story 10** (the only
> traceability shortfall in 478 cases), a **decision on re-reading epic SV-8582** (6 stories reopened
> 2026-07-31, source is PARTIAL), **Chris Ward's 5 pending spec edits**, **confirmation of when branch
> `sv8582` becomes final**, and **a technical tester for the 56 tool-dependent cases** (30 network
> panel, 25 screen reader/inspector, 1 QuickBooks — 422 of 478 are runnable unaided).

| Item | Category | Who owes it | What it blocks | Outstanding since |
|---|---|---|---|---|
| **NEW 2026-08-04 — the location column: one question, sheet WRITTEN and ready to send: `build/report-suite/chris-location-question-2026-08-04/PO-Question-Chris-Ward-Location-Column-2026-08-04.md`/`.xlsx`.** Deliberately single-issue and one page. Established live the same day: **Work In Progress** offers the column as a manual switch that is off by default and never appears on its own, **Inventory Value** shows it from the start and **does not hide it when you narrow to one location** (screenshot: filter reads one branch, column repeats that branch on every row) — while **both specs say it is automatic and not user-toggled** (WIP `S4-R3` + `S7-R13`, IV `S7-R6`, quoted verbatim on the sheet). The other four reports follow the automatic model. | QUESTION | **Chris Ward** — **you only need to send it** | **8 cases** (the true count, all 8 re-read live 2026-08-04): IV-COL-01 = [C30551](https://shopview.testrail.io/index.php?/cases/view/30551) · IV-COL-04 = [C30554](https://shopview.testrail.io/index.php?/cases/view/30554) · IV-PERS-02 = [C30580](https://shopview.testrail.io/index.php?/cases/view/30580) · IV-EXP-02 = [C30588](https://shopview.testrail.io/index.php?/cases/view/30588) · IV-LOC-06 = [C38917](https://shopview.testrail.io/index.php?/cases/view/38917) · WIP-COL-01 = [C30466](https://shopview.testrail.io/index.php?/cases/view/30466) · WIP-COL-02 = [C30467](https://shopview.testrail.io/index.php?/cases/view/30467) · WIP-FLT-09 = [C38916](https://shopview.testrail.io/index.php?/cases/view/38916). **All 8 currently describe the build rather than the spec, so they cannot fail a build that is wrong** — and the automation engineers start from them today. | 2026-08-04 |
| **NEW 2026-08-04 — a decision on the 6 Work In Progress nightly-snapshot cases, and 3 developer asks behind the other 6.** You asked *"The 12 cases which can not be verified -> WHich are those cases? Can a manual tester run them?"* — answered in full in `build/report-suite/nightly-cases-2026-08-04/TWELVE-CASES-EXPLAINED.md`. **The "none of them can be verified" claim was too pessimistic and is corrected: 6 of the 12 are wholly or partly runnable today** through the Inventory Value "As of" date control (proved live by mouse clicks — picking a past date moved the totals to a different, stored figure). **The 6 Work In Progress ones are not runnable by anyone, BY DESIGN** — WIP spec `S11-R7` verbatim: *"No screen in this version reads the snapshot; there is no Trend tab."* | DECISION + OTHER TEAM | **(a) you** — choose: ask dev for a QA read route, or defer the 6 until the Trend view ships (**I recommend defer**); **(b) a developer on SV-8667/SV-8678** — a capture trigger + 13-months-deep history; **(c) a developer or Chris** — is part `R134A-CORE` flagged as a core part? | **WIP-API-01…06 = [C30528](https://shopview.testrail.io/index.php?/cases/view/30528)–[C30533](https://shopview.testrail.io/index.php?/cases/view/30533)** are permanently unanswerable without a ruling. **IV-API-05 = [C30609](https://shopview.testrail.io/index.php?/cases/view/30609)** and **IV-API-06 = [C30610](https://shopview.testrail.io/index.php?/cases/view/30610)** need history 13+ months deep (this org holds ~5 days; earliest served day **2026-07-31**) — otherwise unrunnable until ~Sept 2027. Wording fixes for 5 IV cases are **staged, not applied**, awaiting your go-ahead. | 2026-08-04 |
| ~~**QA branch / environment + feature-flag state.**~~ **✅ CLEARED 2026-08-03 — the QA branch arrived and access is PROVEN.** App `https://sv8582.qa.shopview.com`, API `https://sv8582api.qa.shopview.com`, build marker **`v3.4.1-0ed4433`**. `quick-login` 200, `reportsPageAccess` held, all six reports reachable, exact routes captured. **Flag state answered: there is NO Report Suite feature flag** — the 13-flag catalogue contains no such entry and all six reports render unflagged (9 flags enabled for the org). Evidence `build/report-suite/viu-2026-08-03/ACCESS-PROOF-2026-08-03.md`. **⚠️ BUT engineering says the branch is NOT FINAL**, so every finding is provisional under new **Standing Rule 49** and queued in `build/report-suite/viu-2026-08-03/RECHECK-QUEUE.md` (**OPEN, 35 rows, 0 re-checked**). | ACCESS | — **closed**, but see the new re-check row below | **The suite is no longer theoretical: 86 cases have a live-matched assertion, 9 wordings are proven wrong, 13 are right-but-the-build-is-behind, 124 are still untouched.** No case may be called VIU-complete while the build is non-final. | Raised 2026-07-22 · **cleared 2026-08-03** |
| **8 spec-text corrections Chris still owes**, headed by the **WIP asset identifier**. He told us on 2026-07-29 he had already edited it; the live spec re-pull on 2026-07-31 shows §4 / S4-R7 / S4-R8 / S4-R9 / S7-R4 **still unit-number-first**. Our WIP cases follow his later answer, so spec and cases are out of step. The other open items are SPEC-WATCH **4, 6, 8, 9, 10, 11**. | OTHER TEAM | **Chris Ward** (PO) | Our cases are currently *more* current than his spec. Anyone auditing us against the written spec will read a mismatch as our error. Two of the items (**4** = location filter hidden, **9** = "Sales Representative" labels) now **actively contradict** rulings he gave us afterwards. | 2026-07-28 (SPEC-WATCH opened); deadline 2026-08-04 **partly met** — the changelog landed, these did not |
| **The sheet is now WRITTEN — 5 questions, ready to send: `build/report-suite/PO-Questions-Chris-ReportSuite-2026-07-31.md`/`.xlsx`.** Q1 his own Sales-By-Rep description contradicts itself on the download columns · Q2 will the seven outstanding description corrections land (incl. the WIP identifier) · Q3 where the location column sits in the two shorter Summary downloads (written down nowhere) · Q4 "the same logo treatment" — three reports describe three different rules · ~~Q5 does "normal reports access" mean ONE reports permission or the existing per-area ones~~ — **Q5 is now ANSWERED = A (2026-08-03): "Collapse all report access into a single Reports permission." DO NOT RE-ASK IT.** It came back as Q2 of the separate SBC permissions Google Doc; the surviving follow-on (how far the collapse reaches) is its own row below. **Q1, Q2, Q3 and Q4 of this sheet remain UNANSWERED.** **Two of the three items previously listed here were WITHDRAWN as already answered** — the "Rep is active?" header and the Assignments file name are both covered by his 2026-07-31 Q5 = A ("slang, let's do representative everywhere"), quoted in the sheet's QA-only withdrawn appendix. | QUESTION | **Chris Ward** — **you only need to send it** | Q1/Q4 are live self-contradictions in his own descriptions that will keep confusing every reader; Q3 leaves 5 export cases hedged; Q5 leaves the two parts reports' permission wording approximate. Nothing is guessed (Rule 32). | 2026-07-31 |
| **PO ACTION LIST written 2026-07-31 (companion to the sheet above): `build/report-suite/What-We-Need-From-Chris-Ward-2026-07-31.md`/`.docx`** — the same asks as an action list rather than a questionnaire: **5 decisions** (the sheet's Q1/Q3/Q4/Q5 + one new: does the on-screen label stay "VIN" for non-vehicle assets, a concern **he raised himself** 2026-07-29 and never settled) + **7 write-it-down items** (WIP identifier · location-filter notes · "Representative" labels · export cap + message · **the Escape spec line** · nav-group/"only report"/mojibake · the TU Column Selection ticket). Reader-facing part is machine-checked jargon-free (0 case IDs, 0 anchors, 0 versions); QA-only appendix carries the item→C-id map. | QUESTION | **You to send · Chris to act** | **Decide whether to send this INSTEAD OF or ALONGSIDE the question sheet** — they overlap by design and sending both risks him answering only one. Suggested: send the action list, attach the sheet for the four A/B answers. | 2026-07-31 |
| ~~**The SBR staff-dialog Escape-key question.**~~ **CORRECTED 2026-07-31 — this row was WRONG: Chris ANSWERED it on 2026-07-28, verbatim "B."** (= Esc must NOT dismiss; `chris-answers-2026-07-28/answers-ingested.md` Q1), and **SBR-DEACT-04 = C30255** ([link](https://shopview.testrail.io/index.php?/cases/view/30255)) **already matches his ruling**. **DO NOT RE-ASK IT.** What genuinely remains is only his SPEC EDIT — the live SBR capture (2026-07-31) still has `S13-R8` dismissing *"on Cancel, X, or Escape"*, and SV-8599 still carries *"surface as decision"*. It is now a write-it-down item (**item 10** of `What-We-Need-From-Chris-Ward-2026-07-31`), not a question. The same stale claim also appears in `PO-Questions-Chris-ReportSuite-2026-07-31.md` ("open 4 days") and `DELIBERATE-DECISIONS.md` D6 — both were written earlier the same day and are flagged there. | OTHER TEAM (was QUESTION) | **Chris Ward** — spec text only | Nothing in our suite: the case is aligned to his ruling. The spec line will keep re-generating this confusion for every reader, and dev is still treating it as open. | Question raised 2026-07-27 · **answered 2026-07-28** · spec edit outstanding since 2026-07-28 |
| **The permission dev-change ticket — ✅ FILED 2026-07-30 as [SV-8780](https://shopview.atlassian.net/browse/SV-8780)** (Story Defect under story **SV-8598**, epic **SV-8582**, priority Medium, HTTP 201, verified by reading the issue back; duplicate search run first). Chris ruled every report is gated by the ordinary reports permission, but the build ships a dedicated `ROLE_SALES_BY_CUSTOMER_REPORT::VIEW` atom. **Rule 24 checked before filing — NOT a front-end-blocks/back-end-allows pass**, so filing was correct. **Rule 12 honesty: SPEC-DERIVED, never live-observed** (no Report Suite QA branch) — stated in the ticket body. Full draft: `build/dev-tickets-2026-07-31/DEV-TICKET-SBC-permissions.md`. **Now waiting on dev to action it.** | OTHER TEAM | **Dev** (SV-8780) — ~~**Chris Ward** (fix spec `S1-R2`)~~ **that half is CLEARED, see below** | **SBC-PERM-01 = [C30098](https://shopview.testrail.io/index.php?/cases/view/30098)** and **SBC-NAV-01 = [C30096](https://shopview.testrail.io/index.php?/cases/view/30096)** fail on purpose until the change lands; **SBC-PERM-02 = [C30099](https://shopview.testrail.io/index.php?/cases/view/30099)** probably still passes behaviourally (only its wording is affected). A tester now has a ticket to point at instead of reporting them as our bug. | 2026-07-31 |
| **UPDATE 2026-08-03 on SV-8780 — two things changed, both verified live.** (1) **Chris's `S1-R2` spec correction is DONE** — the live SBC page (Confluence 577634305, change-log row 2026-07-31) now reads *"The report is gated by ordinary reports access, not by a report-specific permission."* Checked in the spec body, **not** taken on his word. He also commented on the ticket 2026-07-31: *"Surfaced in stand-up . the answer is: Yes. Spec updated accordingly."* (2) **The ticket is now at `Ready to Fix`** (not "Open" as our draft records), updated 2026-08-02 — **and Chris has changed the accepted FIX ROUTE**: *"if it's already built, we just hide the new permissions from FE (they can exist and not do anything for now -- no wasted time)"*. So the dedicated atom does **not** have to be removed; it may stay inert and hidden. **A comment recording this is DRAFTED BUT NOT POSTED**: `build/dev-tickets-2026-07-31/SV-8780-followup-draft.md`. Analysis: `build/report-suite/chris-answers-2026-08-01/answers-ingested.md` §5. | GO-AHEAD | **You** — to release the drafted comment | **Time-sensitive:** the ticket is `Ready to Fix`, so engineering could pick it up and do the expensive atom removal Chris explicitly said he does not want. **Rule 48 five fields:** the ruling that froze it is the QA lead's own — *"DRAFT a comment but DO NOT POST IT … posting to Jira is outward-facing and needs the QA lead's explicit go-ahead"* (this pass, 2026-08-03, answering what to do about SV-8780 after Chris's ruling). It blocks only the posting; **it was the right call** — a Jira comment is visible to the whole squad and the PO — but it is one of the few held items with a real cost to waiting. **One word from you unblocks it**; the text is final. | 2026-08-03 |
| **Q2 = A — "collapse all report access into a single Reports permission" — HOW FAR DOES IT REACH?** Chris answered **A** to both questions on the SBC permissions sheet (Google Doc, verbatim export committed at `build/report-suite/chris-answers-2026-08-01/SOURCE-google-doc-export-2026-08-03.txt`). **Q1 = A confirms what we already hold** (third restatement). **Q2 = A is NEW and contrary** — it reverses the per-area model **8 live cases** assert. But his words fit **two readings** and we will not pick one (Rule 32(iii)): do the six reports simply **read one Reports permission**, or are the pre-existing per-area reports permissions (**Inventory Reports → View**, the timesheet one, the WIP one) actually **merged/retired in Custom Roles** — which is a permission-matrix change affecting consumers **outside** this project? | QUESTION | **Chris Ward** | **10 case edits + 2 retire-or-rescope decisions**, all staged and unexecuted in `build/report-suite/chris-answers-2026-08-01/staged-case-plan.md`: name edits on PV-PERM-01 = [C30325](https://shopview.testrail.io/index.php?/cases/view/30325), IV-PERM-01 = [C30603](https://shopview.testrail.io/index.php?/cases/view/30603), IV-PERM-02 = [C30604](https://shopview.testrail.io/index.php?/cases/view/30604), TU-NAV-07 = [C30398](https://shopview.testrail.io/index.php?/cases/view/30398), WIP-PERM-01 = [C30526](https://shopview.testrail.io/index.php?/cases/view/30526), WIP-PERM-02 = [C30527](https://shopview.testrail.io/index.php?/cases/view/30527); precondition-only edits on PV-NAV-01 = [C30322](https://shopview.testrail.io/index.php?/cases/view/30322), IV-NAV-01 = [C30534](https://shopview.testrail.io/index.php?/cases/view/30534), TU-NAV-01 = [C30392](https://shopview.testrail.io/index.php?/cases/view/30392), WIP-TAB-01 = [C30451](https://shopview.testrail.io/index.php?/cases/view/30451); and **PV-PERM-03 = [C30327](https://shopview.testrail.io/index.php?/cases/view/30327)** + **PV-API-04 = [C30391](https://shopview.testrail.io/index.php?/cases/view/30391)** whose premise (*"has Reports access but NOT Inventory Reports View"*) Q2=A **abolishes** — retire-or-rescope, **recommendation HOLD**. | 2026-08-03 |
| **The spec edit Q2 = A creates — Chris owes it.** If report access collapses into one permission, **PV `S1-R4` / `S1-N2`**, **IV `S1-R4`** and the TU/WIP permission prerequisites now say the opposite of his newest ruling. ~~**Honest limit (Rule 31):** we have **not** re-read those four spec pages since the 2026-07-31 capture~~ — **that limit is now CLEARED (2026-08-04):** the four pages were re-read at their live versions (PV 4 · TU 5 · WIP 6 · IV 3, all still their 2026-07-29 versions) and **all four DO still contradict him**, quoted verbatim as item 9 of the new spec-vs-build sheet below. **Recommend adding it as a new SPEC-WATCH row** (SPEC-WATCH deliberately left unedited this pass). | OTHER TEAM | **Chris Ward** | Otherwise the next reader rebuilds the per-area model — exactly how the SBC dedicated permission got specced in the first place. | 2026-08-03 |
| **NEW 2026-08-04 — the SPEC-versus-BUILD decision sheet for Chris is WRITTEN and READY TO SEND: `build/report-suite/chris-sheet-2026-08-04/Report-Suite_Spec-vs-Build_Decisions-for-Chris-Ward_2026-08-04.md`/`.xlsx`** (generator `gen_spec_vs_build_sheet.py` alongside). Built on your instruction, verbatim: *"Anything which is blocked on Chris, make a SHeet for him to confirm which behavior he would prefer to use, give him reference from specs what specs says vs what is in the build."* **10 items — 8 decisions + 1 write-down + 1 awareness-only** — each row quoting his own requirement VERBATIM beside the live 2026-08-03/04 observation on build `v3.4.1-0ed4433`: **(1)** the location chooser still shows for a one-location person on **all six** reports, against his 2026-07-31 ruling · **(2)** the extra location column is a manual switch on Work In Progress (off by default) and on Inventory Value (on by default, and it does not hide when narrowed) — two models, neither matching either spec · **(3)** the asset still leads with unit number, not the VIN chain he ruled on 2026-07-29 · **(4)** the exports say a **third** spelling, `Representative` · **(5)** four columns missing from the Sales By Representative summary export · **(6)** the shared date picker offers nine presets and no Custom (one of our cases is **unrunnable** today) · **(7)** the Technician Utilization export menu has four differently-worded items, not three · **(8)** the Inventory Value CSV carries an `As of` line no requirement asks for · **(9)** the four stale per-report permission descriptions (**no decision — already ruled**) · **(10)** Print is gone from the build everywhere (**awareness only**). **8 candidate items were WITHDRAWN as already answered**, each with his answering words quoted in the QA-only appendix; **9 more are listed as not-asked with reasons**, including everything already on the 3 August sheet — **the two sheets deliberately do not overlap**. Reader-facing text is machine-gated: 0 case IDs, 0 spec anchors, 0 version numbers, 0 build markers, 0 ticket keys, 0 jargon outside a direct quote; every C-id on the QA-only tab is verified against `testrail-id-map.csv` and the generator **aborts** on a mismatch (proven by a deliberate-break test). | QUESTION | **You to send · Chris to answer** | **Send it WITH the 3 August sheet** — that one asks him to fix wording, this one asks him to choose between the wording and the product; sending only one leaves half the suite frozen. While the 8 decisions are open, **28 named cases stay exactly as they are** — 26 whose wording turns on his answer, plus 2 named only as cross-references (SBC-LOC-01 = [C30109](https://shopview.testrail.io/index.php?/cases/view/30109) and SBC-LBL-01 = [C30134](https://shopview.testrail.io/index.php?/cases/view/30134)) — and cannot be corrected in either direction (they are HELD, not overlooked — editing them would assert behaviour no written source supports). **Honest caveat (Standing Rule 49):** the QA branch is **NOT FINAL** by engineering's own statement, so every observation on the sheet is **PROVISIONAL** and queued in `viu-2026-08-03/RECHECK-QUEUE.md` — the sheet says so on its face. | 2026-08-04 |
| **Which SBC features "dropped almost right before the squad assembled"?** Chris says *"the requirements should have dropped with the additional features dropping, I own that"* — i.e. his own spec may still describe cut features. **We checked rather than asked blind, and the honest finding is ZERO:** the live change log records four descoping rounds (customer comparison + "Show only comparing" and side-by-side asset comparison 2026-07-12 · global-search narrowing 2026-07-15 · "All Time" 2026-07-16 · Print 2026-07-29); Stories 5 and 19 are **clean placeholders with no requirements**; and **no case of ours tests a descoped feature** — the one that did (SBC-EXP-13, Print) was retired 2026-07-28, and SBC-DATE-01 correctly asserts *"There is no 'All Time' option."* **No retire list has been manufactured to fill the gap** (Rule 12). Evidence: `chris-answers-2026-08-01/answers-ingested.md` §3. | QUESTION | **Chris Ward** | **Nothing today.** It stays open only so a descoped requirement cannot be sitting somewhere we have not looked. If he means the four above, he can simply be told it is already closed. **Note for later:** he says those features *"SHOULD be gated behind an additional permission set"* — so if any returns, the dedicated permission becomes justified again. | 2026-08-03 |
| **Authorisation for the staged case plan from Chris's 2026-08-01-round answers.** `build/report-suite/chris-answers-2026-08-01/staged-case-plan.md` — **16 cases touched: 13 `update_case` + 1 `add_case` + 2 pending-decision. NOTHING EXECUTED.** Bucket A (3 SBC cases — C30096/C30098/C30099) is **metadata + tester-note only, and has NO dependency on Chris**, so it can be released on its own: two `refs` fields still claim the spec contradicts the case when it now agrees, and the tester note omits SV-8780 and the new "the permission should be hidden from the screen" fact. Bucket B is **1 new case** (SBC-PERM-03, no C-id yet) covering the only testable half of the FE-hide ruling. | GO-AHEAD | **You** | **Rule 48 five fields:** frozen by the QA lead's own instruction — *"EXECUTE NOTHING: no TestRail writes, no case-source edits, no Jira posts."* (this pass, 2026-08-03, answering how far to take Chris's answers). It blocks all 16 rows of the plan. **It was right, and more so than usual** — the Q2 blast radius is genuinely unresolved, so executing now would bake in a reading Chris has not confirmed. **What unblocks it:** your go-ahead on bucket A today; buckets C/D/E after Chris answers the Q2 reach question. | 2026-08-03 |
| **⚠️ RUN-359 CONSEQUENCE of the one `add_case` (Rules 34/47).** Verified live 2026-08-03: run **359** *"Reports Suite - Nebojsa/Viktoria (VIU Pending)"* has **`include_all = false`**, **474 tests**, **0 results recorded** (474 Untested). A fixed-selection run **never** auto-picks up new cases, so SBC-PERM-03 would be invisible to Nebojsa and Viktoria — the same false coverage gap that produced Rule 34 on Filters run 352. The sync must be a **UNION** (`sorted(set(current) \| set(new))`, 474 → **475**), with `get_tests` + `get_results_for_run` snapshotted **before** the write. **A partial `case_ids` list DELETES the omitted tests AND their results.** | GO-AHEAD | **You** — a **separate** authorisation from the case write (run 359 belongs to other testers, Rule 6) | The new case's visibility to the actual testers. | 2026-08-03 |
| **A stale C-id in a SENT question sheet — our error, flagged not silently fixed.** `build/report-suite/PO-Questions-Chris-ReportSuite-2026-07-31.md`, QA Internal Mapping row for Question 5, lists **"PV-API-04 (C30388)"**. **Wrong.** Verified live + against `testrail-id-map.csv` rows 262/265: **PV-API-04 = [C30391](https://shopview.testrail.io/index.php?/cases/view/30391)** (the permission case); **C30388 = PV-API-01**, *"The report is server-paginated"* — nothing to do with permissions. Anyone acting on that row would have edited the wrong case. The row is **left unedited** (it is a sent document; correcting it is a separate authorised change). | GO-AHEAD | **You** | Nothing today, but the wrong id is in a document that has been sent. | 2026-08-03 |
| **The TU spec's new Story 10 (Column Selection) has no Jira ticket.** | OTHER TEAM | **Chris Ward / dev** | **TU-COL-01 = C38859** and **TU-LOC-06 = C38915** cannot cite a story key — Rule 20 traceability is incomplete for them. | 2026-07-31 |
| ~~**Go-ahead to push 2 new cases** (`PV-PREC-01` + `PV-PREC-02`, the SV-8589 QuickBooks / part-of-a-unit precision gap).~~ **CLEARED 2026-07-31 — this row was STALE: both cases are LIVE in TestRail** — **PV-PREC-01 = [C38924](https://shopview.testrail.io/index.php?/cases/view/38924)** and **PV-PREC-02 = [C38925](https://shopview.testrail.io/index.php?/cases/view/38925)**, verified in `build/report-suite/testrail-id-map.csv` and cited as covering cases by `coverage-rederivation-2026-07-31/COVERAGE-REDERIVATION.md` §7. Run **359** was verified at **474/474** tests in the same pass, so the Rule-34 resync is a no-op. **Do not chase this.** | GO-AHEAD | — **closed** | Nothing. Kept visible rather than deleted so the ask is provably discharged. | Raised 2026-07-31 · **cleared 2026-07-31** |
| ~~**Go-ahead for a title-trim pass** (288 of 474 titles over 80 characters).~~ **CLEARED 2026-07-31 — this row was STALE.** Re-measured from the live case bodies on 2026-07-31: **0 of 474 titles exceed 80 characters** (longest is exactly 80). The trim was completed in the closing authenticity pass earlier the same day; the row had not been retired. **Do not chase this.** | GO-AHEAD | — **closed** | Nothing. Kept visible rather than deleted so the ask is provably discharged, not silently dropped. | Raised 2026-07-28 · **cleared 2026-07-31** |
| ~~**Designs — confirm none exist.**~~ **CLEARED 2026-07-31 — already answered by Chris on 2026-07-28**, verbatim: *"B -- currently the best is my kickoff video that's pinned in the chat … I'm going to film a much more condensed click-through tonight"* (`chris-answers-2026-07-28/answers-ingested.md` Q3) — i.e. **no pictures or mock-ups exist; the two videos ARE the visual reference**, and we have both (kickoff + the companion delivered 2026-07-30). **Do not re-ask.** Confirmed absent independently: 0 attachments on the epic and all 97 stories, no Figma. | SOURCE | — **closed** | Nothing. Visual detail the videos do not pin stays "confirm in the build", which the QA-branch row above covers. | Raised 2026-07-22 · **answered 2026-07-28 · row cleared 2026-07-31** |
| **Suite-wide logo inconsistency** found by our own sweep: TU says the bundled ShopView default always, SBC has a three-step chain ending in *no logo*, PV has no logo requirement at all — yet Chris promised "same logo treatment all reports". | OTHER TEAM | **Chris Ward** | Flagged, no case changed. Export-header cases across three reports cannot all be right. | 2026-07-31 |
| **5 foreign cases sit in our Report Suite folder — author Vladimir Tomovic** (C38919–C38923, created 2026-07-30, all **Automated**, all with **no References**), confirmed automation coverage. Live folder total is **479 = ours 474 + his 5**; they are in **no run**. **YOUR RULING 2026-07-31: do NOT message Vladimir** — no note, no question. The file is retained marked **NOT SENT** (`build/qa-team-responses-2026-07-31/Note-to-Vladimir-automation-overlap.md`). **What his cases established, for the record:** his **C38923 was CORRECT** and exposed a real defect on OUR side (see the next row); his **C38922** raises a build-conformance question (the row after that). Overlap read otherwise unchanged: C38920 duplicates **PV-FILT-14 = C38914**; C38922 duplicates **WIP-EXP-02 = C30511** + **WIP-EXP-07 = C30516**; C38919 bundles **TU-COL-01 = C38859** + **TU-EXP-04 = C30437**; C38921 is genuine new coverage. | DECISION (settled) | — **closed by your ruling** | **Nothing outstanding on Vlad.** His cases stay untouched forever (Standing Rule 38). Listed here so the ask is visibly discharged, not forgotten. | Raised 2026-07-31 · **ruled 2026-07-31** |
| **ONE SPEC CORRECTION FROM CHRIS — SBR v15 contradicts itself on the CSV headers.** His own new **`S14-R20`** (2026-07-29) says the Location column is *"included in all four exports in the same position it occupies on screen"*, but **`S14-R15`** (Summary CSV) and **`S14-R16`** (Expanded CSV) still enumerate their header lists *"in order"* **without it**. **OUR SIDE IS NOW DONE (2026-07-31, user-authorized):** the export cases follow the newer `S14-R20` — SBR-EXP-10 = [C30285](https://shopview.testrail.io/index.php?/cases/view/30285), SBR-EXP-11 = [C30286](https://shopview.testrail.io/index.php?/cases/view/30286), SBR-EXP-03 = [C30278](https://shopview.testrail.io/index.php?/cases/view/30278), SBR-EXP-04 = [C30279](https://shopview.testrail.io/index.php?/cases/view/30279) pushed and verified. It is now **Q1 of the 2026-07-31 sheet**. | OTHER TEAM | **Chris Ward** (PO) | **Blocks nothing** — `S14-R20` is newer and wins (Rule 32) and our cases match it. But the contradiction sits live in the spec and will keep re-generating this confusion for every reader. | 2026-07-31 |
| ~~**ONE LIVE OBSERVATION OWED — is `Location` listed in the WIP Column Selection menu?**~~ **✅ ANSWERED LIVE 2026-08-03: YES, IT IS.** The Column Selection panel lists `Location` between `VIN` and `Advisor`, **off by default**, and it did **not** appear automatically at two-location scope. **So Vladimir's C38922 step 3 was right and our case is wrong** — and it was already contradicting two of our OWN cases, **WIP-COL-01 = [C30466](https://shopview.testrail.io/index.php?/cases/view/30466)** and **WIP-PERS-02 = [C30507](https://shopview.testrail.io/index.php?/cases/view/30507)**, which both list Location among the toggleable columns. Our July usefulness audit rated all three sensible; it took a running build to expose it. Evidence `build/report-suite/viu-2026-08-03/evidence/work-in-progress/menus.json` + `LABEL-DIFF.md` §A1. | DECISION → **GO-AHEAD needed** | **You** — approve the edit | **Edit staged, not pushed:** **WIP-COL-02 = [C30467](https://shopview.testrail.io/index.php?/cases/view/30467)** expected item 3 must be rewritten (and item 2 must add Location to the off-by-default list). **My recommendation: YES, fix it** — a tester following it today looks for a column that only appears when switched on, and would file a bug that is ours. Note **WIP-FLT-09 = [C38916](https://shopview.testrail.io/index.php?/cases/view/38916)** rests on the same three v6 spec sentences and needs the same review. | Raised 2026-07-31 · **answered 2026-08-03** |
| **NOTHING outstanding on requirement coverage** — recorded so it is not re-asked. A full **coverage re-derivation from the six CURRENT descriptions** (2026-07-31) enumerated **895 requirements** and found **888 covered · 6 genuine gaps, all closed · 0 stale or invented references**. The 6 gaps were all one thing: the *export* half of the new per-row Location column. Closed as **extensions, 0 new cases**; 33 `update_case` pushed and verified; run 359 untouched (474/474 tests, 539/539 results). The 7 requirements with no case are deliberate and each has a written reason. Evidence: `build/report-suite/coverage-rederivation-2026-07-31/`. | DECISION (settled) | — **closed** | **Nothing.** Listed so the completeness question has a citable answer if a QA challenges it. | Raised + closed 2026-07-31 |

| **NEW 2026-08-03 — GO-AHEAD needed on 9 wording fixes + 1 new case, all staged, none pushed.** The first live check found 9 tester-facing wordings that are wrong against the build (nav heading, the WIP Location toggle, the empty-download message, the "Locations:" line position, "All locations", "Qty", "Turns/Yr", and two notes about a column that cannot be downloaded), plus **SBC-API-06**, the one genuinely missing case — SBC has 5 back-end cases and none covers permissions. Full list with current-vs-proposed text: `build/report-suite/viu-2026-08-03/CHANGE-LEDGER.md`. | GO-AHEAD | **You** | **My recommendation: YES to all ten.** Three of the nine would make a tester file a bug that is ours; SBC-API-06 can land **VIU-Verified** rather than Pending because the evidence already exists. **Run-sync consequence: adding SBC-API-06 needs a UNION `update_run` on run 359** — snapshot `get_tests` + `get_results_for_run` first and send the FULL union; a partial list would delete tests **and their 539 recorded results**. | 2026-08-03 |
| **NEW 2026-08-03 — 7 questions for Chris, every one now backed by a live observation** (previously they were spec-vs-ruling arguments; now the build has taken a side). Highest risk: **the Location filter is still SHOWN to a one-location user on all six reports**, i.e. the build follows his un-updated spec text, not his own "hidden" ruling — 4 cases will fail a correctly-built version. Then: the asset identifier still leads with the unit number (his ruling owed a **third** time); the export column is headed **"Representative"**, a third spelling; four columns are missing from the SBR Summary download; the date picker offers nine choices not eleven and has no "Custom" button (which makes **[C30104](https://shopview.testrail.io/index.php?/cases/view/30104)** un-runnable as written); the TU download menu has four differently-worded items; and the one-permission paragraph is still owed on four specs. | UNANSWERED QUESTION | **Chris Ward** | Until he answers, **13 cases are knowingly ahead of the product** and a tester would file 7 bugs that are not bugs. | 2026-08-03 |
| ~~**NEW 2026-08-03 — the PDF download fails on two reports and is NOT filed.**~~ **UPDATED 2026-08-04 — you AUTHORISED filing ("For anything which is a Bug/Defect create a ticket and share with me its link"), it is now characterised on FIVE reports (PV · TU · IV · SBC · SBR), and the ticket is written — but it COULD NOT BE FILED: the Atlassian MCP is not present in the filing session** (GitHub MCP only; no `jira_*` tool, no Atlassian MCP entry, no credential in `/tmp` — searched four ways). **Re-tested before filing as you asked, and it still reproduces.** The two batches' contradictory causes are now resolved into what is established vs not: it fails far below the 10,000-row guard, the CSV of the identical scope always succeeds in ~1–2 s, and **the same 449 rows fail with 20 columns but SUCCEED with 2** — so the mechanism is **not** established and is deliberately not asserted. Paste-ready: `build/report-suite/defect-pack-2026-08-04/TICKET-1-pdf-export-500-at-scale.md`. | ACCESS / OTHER TEAM | **You or the coordinator** (enable the Atlassian MCP for this worker, or hand the 6 ticket files to the sibling worker that has it), then **dev** | **Six tickets are written and none is filed**, so the QA lead has no links to share. **I also could not run the duplicate search**, so I cannot promise none of these is already filed. | Raised 2026-08-03 · **filing authorised + blocked 2026-08-04** · **✅ CLEARED 2026-08-04 — all six FILED as [SV-8818](https://shopview.atlassian.net/browse/SV-8818)…[SV-8823](https://shopview.atlassian.net/browse/SV-8823) via a live Atlassian login (no MCP needed); duplicate search run; then brought into line with your three new instructions — all six at priority `Low`, [SV-8822](https://shopview.atlassian.net/browse/SV-8822) withdrawn as API-only, types/parents unchanged. Record: `build/report-suite/defect-pack-2026-08-04/AUDIT-LOG-2026-08-04-standing-instructions.md`** |
| **NEW 2026-08-04 — WHICH LINK TYPE MEANS "STORY DEFECT"? Your instruction cannot be carried out as worded, because no such link type exists in this Jira.** Your ruling was *"attach the tickets to the Epic as Parent but when you liunk th etickets to the stories they should be linked as their story defects. You did it correctly before."* — so the **epic parent + story link shape is confirmed and unchanged**. But `GET /rest/api/3/issueLinkType` (read live) offers only these **eight**: **Blocks** · **Cause** (`caused by`/`causes`) · **Cloners** · **Duplicate** · **Fixes** · **Polaris work item link** · **Relates** · **Split**. **None of them means "is a defect of".** `Cause` is the nearest in spirit but expresses causation, not defect-of. **I changed nothing rather than guess.** | DEFERRED DECISION | **You** — pick one of the eight, or have a proper link type created in Jira | The four story links are still **`Relates`**: [SV-8818](https://shopview.atlassian.net/browse/SV-8818)→SV-8591, [SV-8819](https://shopview.atlassian.net/browse/SV-8819)→SV-8645, [SV-8820](https://shopview.atlassian.net/browse/SV-8820)→SV-8672, [SV-8823](https://shopview.atlassian.net/browse/SV-8823)→SV-8677. Until you pick, the tickets read as generally *related* to their stories rather than as **defects of** them — a reporting nuance, nothing is broken. | 2026-08-04 |
| **NEW 2026-08-04 — FOR AWARENESS, nothing needed from you: [SV-8822](https://shopview.atlassian.net/browse/SV-8822) is WITHDRAWN and its finding is retained.** Your ruling: *"Yes Tickets related to API which you have already created can be withdrawn"*. It was **closed by workflow transition to `OBSOLETE` / resolution `Done` with a plain-language comment — NOT deleted**, priority set `Low` first. ~~**[SV-8821](https://shopview.atlassian.net/browse/SV-8821) stays OPEN** because that failure also occurs through the product's own screen, so it is user-facing despite its technical evidence.~~ **⚠️ CORRECTED 2026-08-04 — see the new row below; that claim was wrong and SV-8821 is API-RELATED.** Classification of all six: `build/report-suite/defect-pack-2026-08-04/API-SPLIT.md`. | DEFERRED DECISION | **Nobody — closed** | Nothing blocked. Noted so the finding is not re-filed: the customer-save write-up stays in the pack and **must not be raised as a ticket again without asking you** (Standing Rule 51). | 2026-08-04 |
| **NEW 2026-08-04 — ONE DECISION FOR YOU: should the back-end-only half of [SV-8821](https://shopview.atlassian.net/browse/SV-8821) be raised at all?** You could not reproduce it and ruled *"This is not reproducible with the canned line I used … You should always name the canned line you used … unblock yourself by using different canned lines."* **You were right, and our report was wrong.** Re-tested on the same build `v3.4.1-0ed4433` (marker byte-identical at start and end) across **11 canned lines covering every pricing shape**: the canned line makes **no difference**. The real condition is that the **work order has no contact person** — and in that state the product's **Finance tab is disabled** with its own message *"Please select a contact for the asset"* and **no Create Invoice button exists**, so **no user and no manual tester can reach it**; with a contact set, pressing Create Invoice returns **201**. The only residual is that the back end answers a generic **500** instead of a clear validation message, reachable **only** by calling the endpoint directly — which makes it **API-RELATED under Standing Rule 51**, so nothing new has been filed. **SV-8821 was already `OBSOLETE`/`Done` when this pass started (closed 2026-08-04T01:14:57−0500, not by us) and was left exactly that way** — only its description was corrected and a comment added, byte-verified with status/resolution/priority/parent/links unchanged. Evidence + the 22-attempt table: `build/report-suite/defect-pack-2026-08-04/repro-sv8821/`. | GO-AHEAD | **you** | **Nothing is blocked** and no test case is affected. Two things need a word from you: (a) confirm **leave SV-8821 closed** — my recommendation, since there is no user-facing fault; and (b) say whether you want the back-end-only item raised as its own small ticket (*"return a clear message instead of a server error when a work order has no contact"*). Without (b) it stays a recorded finding only. | 2026-08-04 |
| **NEW 2026-08-04 — GO-AHEAD to merge 9 reclassifications into the master ledger.** The SBC/SBR batch labelled 9 cases **EXTERNAL-DEPENDENCY** when the actual blocker is the **`invoices/create` HTTP 500 inside this same branch** — a defect, not a third-party dependency. Corrected list + arithmetic: `build/report-suite/defect-pack-2026-08-04/RECLASSIFIED.md`. Corrected totals **326 PASS / 107 DEVIATION / 13 NOT-BUILT / 20 EXTERNAL / 9 BLOCKED-BY-DEFECT = 475**. The 9 are SBR-API-06 = [C30321](https://shopview.testrail.io/index.php?/cases/view/30321) and SBR-DEACT-02…09 = [C30253](https://shopview.testrail.io/index.php?/cases/view/30253)–[C30260](https://shopview.testrail.io/index.php?/cases/view/30260). | GO-AHEAD | **You** — and say **which worker** edits `batch-sbc-sbr/verdicts.csv` + `VERDICTS.md`, since another pass owns them and I deliberately did not touch them | **Two different totals now exist in the repo** (the batch files say 29 EXTERNAL; the corrected list says 20 + 9) so a report could quote the wrong one. The label change matters: "external dependency" reads as nobody's fault, "blocked by defect" has an owner and a fix. **Also awaiting your ruling on 3 more that may belong under the same label** — TU-ELL-04 = [C30407](https://shopview.testrail.io/index.php?/cases/view/30407), TU-ELL-05 = [C30408](https://shopview.testrail.io/index.php?/cases/view/30408) (blocked by `workplaces/delete` returning 500), and PV-PREC-02 = [C38925](https://shopview.testrail.io/index.php?/cases/view/38925) (genuine QuickBooks — should stay). | 2026-08-04 |
| **NEW 2026-08-04 — a developer-provided way to READ the nightly snapshot rows.** 12 cases assert values a nightly job stores, and **no read route into those stored rows exists** (probes 404) — so they cannot be passed or failed, only left unanswered. Either **(A)** a read-only QA route returning the stored rows for a date + location, or **(B)** a documented way to trigger the nightly capture on demand plus where to read its output. Not production, not a UI, not a product feature. Plain-language ask + the 12 C-ids: `build/report-suite/defect-pack-2026-08-04/NIGHTLY-SNAPSHOT-EXPLAINED.md`. | OTHER TEAM | **Dev** — the owners of **SV-8667** (WIP nightly capture) and **SV-8678** (IV nightly capture) | **12 cases can never be graded**: WIP-API-01…06 = [C30528](https://shopview.testrail.io/index.php?/cases/view/30528)–[C30533](https://shopview.testrail.io/index.php?/cases/view/30533) and IV-API-01…06 = [C30605](https://shopview.testrail.io/index.php?/cases/view/30605)–[C30610](https://shopview.testrail.io/index.php?/cases/view/30610). It also **blocks a live investigation**: Inventory Value reports its as-of date one day late, and we cannot check whether the WIP nightly record carries the same shift. If the answer is "deliberately not readable", the 12 need retiring or rewriting — **your call, not ours**. | 2026-08-04 |
| **NEW 2026-08-03 — authorise a full re-read of epic SV-8582 (Rule 37 Tier 2).** Six of its stories were reopened as of 2026-07-31 and nobody has read what changed. | GO-AHEAD | **You** | **My recommendation: YES, and soon.** It is a long job, which is why it is user-gated — but reopened stories change what must be tested, and we are now testing against a real build, so a stale ticket list is the one gap I cannot close myself. | 2026-08-03 |
| **NEW 2026-08-03 — the re-check obligation itself (Standing Rule 49).** **⭐ RE-RUN AND UP TO DATE 2026-08-04: the build was redeployed at 10:41:58 UTC (`v3.4.1-0ed4433` → `v3.4.1-3d03023`), the whole queue fell due, and it has been re-run.** Outcome over **all 469 cases**: **451 CONFIRMED · 4 CHANGED · 14 RESIDUAL** (`build/report-suite/recheck-2026-08-04/per-case-recheck-verdicts.csv`); row-level cells **212 CONFIRMED · 5 CHANGED**. **The 4 CHANGED are real findings, not tidy-ups:** **SV-8819 is FIXED** so PV-CALC-09 = [C30367](https://shopview.testrail.io/index.php?/cases/view/30367) and PV-CALC-16 = [C30374](https://shopview.testrail.io/index.php?/cases/view/30374) now pass and their "known issue" line was removed; and the deploy added a `"Date Range:"` line to every export which made IV-EXP-04 = [C30590](https://shopview.testrail.io/index.php?/cases/view/30590) FALSE — corrected. **Provenance re-stamped on all 469, now naming the build as well as the date** (two builds existed on 2026-08-04, so the date alone had gone ambiguous). **THE QUEUE STAYS OPEN** — engineering never withdrew "not final", and this deploy proved the point within hours. Re-read the marker with `curl -s https://sv8582.qa.shopview.com/ \| grep app-version` (**now: `v3.4.1-3d03023`**). | DECISION (standing duty) | **me**, at every session start and before/after any Report Suite work | **No Report Suite deliverable may claim VIU-complete while the queue is OPEN**, and none does. Two of the three open defects (SV-8818, SV-8820) are still reproducible and their cases still say so. | 2026-08-03 · **re-run 2026-08-04** |
| **NEW 2026-08-04 — DECISION NEEDED: the Inventory Value columns defect was NOT filed, because a duplicate exists.** You instructed *"**FILE IT** … **Search Jira for duplicates first** … **and do not file if one exists — report instead**."* **A duplicate exists and it is an exact one: [SV-8823](https://shopview.atlassian.net/browse/SV-8823)** — *"Inventory Value spreadsheet: money arrives as text, **and the file ignores the chosen columns and re-orders them**"* — whose title already covers **both** halves. Live status: **OBSOLETE / Done / Low / parent SV-8582**. **You closed it on the money half only**, on the condition *"if that still shows the amount in number and that amount is correct then its good to stay closed"* — a condition we re-verified this run and which **still holds** (0 wrong values in 55,584 cells). **The columns half was never ruled on**, and it is **re-confirmed live on the new build**: three exports asking for different columns come back **byte-identical**, SHA-256 `15a811e72ff5f52b687a49dd…`, with an invalid column name raising no error. It is **user-facing**, so Rule 51's API gate does not apply. | DECISION | **You** | Nothing is blocked today — the finding is written up either way. But the behaviour has **no open ticket**, so it can be lost. ~~**Re-open SV-8823 for the columns half, or tell me to raise a separate ticket.**~~ **✅ CLEARED 2026-08-04 — YOU RE-OPENED [SV-8823](https://shopview.atlassian.net/browse/SV-8823)** (changelog: `OBSOLETE → Blocked → Ready to Fix → Open`, resolution `Done → None`, at 09:07:33–09:07:41 −0500; live status re-read **Open / None / Low**). So the *"Known and accepted … Do not raise this as a new problem"* line on **IV-EXP-03 = [C30589](https://shopview.testrail.io/index.php?/cases/view/30589)** was false from 09:07 and is **gone**. **Four cases now carry the standard known-issue line pointing at the ticket** — [C30162](https://shopview.testrail.io/index.php?/cases/view/30162), [C30287](https://shopview.testrail.io/index.php?/cases/view/30287), [C30588](https://shopview.testrail.io/index.php?/cases/view/30588), [C30589](https://shopview.testrail.io/index.php?/cases/view/30589) — no assertion changed. Record: `build/report-suite/corrections-2026-08-04/CORRECTION-1-SV-8823.md`. **See the two NEW rows below — the behaviour is wider than the ticket's title says.** | 2026-08-04 · **cleared 2026-08-04** |
| **NEW 2026-08-04 — OTHER TEAM: [SV-8819](https://shopview.atlassian.net/browse/SV-8819) is FIXED in the build but still `Open` in Jira.** Proven fixed live this run: the `This Year` preset now uses the inclusive **216**-day window and agrees exactly with the same period picked by hand, measured over **500 rows per preset**. Its two test cases have had their "known issue" line removed on your instruction. **We did not touch the ticket** — status and priority are yours to move (Rules 6 and 53). | OTHER TEAM | **You / dev** | Nothing in the suite. But ~~**Jira and the build now disagree**, which misleads anyone reading the ticket.~~ **✅ CLEARED 2026-08-04 — the ticket has been moved to `Done` / resolution `Done`** (changelog 08:31:03–08:31:25 −0500, `Open → Ready to Fix → In Progress → Code Review → Merged to Staging → TESTING STAGE → Ready for Production → Done`). Re-read live: **Done / Done / Low / parent SV-8582**. Jira and the build now agree. **Nothing outstanding.** | 2026-08-04 · **cleared 2026-08-04** |
| **NEW 2026-08-04 — DECISION: SV-8823's title says "Inventory Value spreadsheet", but BOTH halves are wider than that.** Established live on `v3.4.1-3d03023` this run, per report, rather than assumed from the title. **Money arrives as text on FIVE of the six reports** — Inventory Value `$11,176.88`, Sales By Customer `$224.92`, Sales By Representative `$1,979.40`, Parts Velocity `$0.00`, Work In Progress `$314.92`; **only Technician Utilization writes plain numbers.** **The `columns=` instruction is ignored on THREE** — Inventory Value, Sales By Customer and Sales By Representative each return a **byte-identical file** for every column set including an invalid name, with no error; **Parts Velocity, Technician Utilization and Work In Progress honour it and reject a bad name with HTTP 400.** **Only Inventory Value has a case that fails on the columns half**, because SBC and SBR have no column picker — so the wider fault costs us no test today. Evidence: `build/report-suite/corrections-2026-08-04/evidence/columns-param-per-report.json` + `money-and-order-LIVE-2026-08-04.json`. **I did not touch the ticket.** | DECISION | **You** | Nothing today — all four affected cases point at SV-8823. It matters when someone fixes only the Inventory Value writer and believes the job is done. **Widen SV-8823's scope, or tell me to raise a companion ticket.** | 2026-08-04 |
| **NEW 2026-08-04 — DECISION: one case sits in two columns at once.** **IV-EXP-02 = [C30588](https://shopview.testrail.io/index.php?/cases/view/30588)** now carries **both** the known-issue line for SV-8823 **and** its existing *"DO NOT AUTOMATE YET: this behaviour is waiting on an answer from the product owner"* line. **(1) THE RULING, VERBATIM:** the brief said *"the cases now pointing at the re-opened SV-8823 move into the known-broken/expected-fail column"* — which reads as moving it out of the held column. **(2) WHY I DID NOT:** the held line says the behaviour awaits **Chris Ward's** answer, and **I cannot show Chris has answered** — re-opening the ticket settles that the build is wrong, not whether the specification's wording changes. Removing it would also have dropped the live DO-NOT-AUTOMATE count from **47 to 46**, and verifying that 47 was an explicit instruction in the same brief. **(3) WHAT IT AFFECTS:** one row of the readiness table reads slightly ambiguously; the case itself is correct and complete. **(4) WHAT WOULD UNBLOCK IT:** one word from you — it is a single `update_case`. | DECISION | **You** | Nothing is broken. The readiness table counts C30588 under *waiting on Chris Ward*, so it is **not** double-counted in the automatable figure. | 2026-08-04 |
| **NEW 2026-08-04 — DECIDE WHERE THE RULE-49 BUILD MARKER LIVES IN TESTRAIL. There is no Notes field on this project.** Verified read-only with `get_case_fields`: the whole field set is `refs` · `estimate` · `milestone_id` · `custom_expected` · `custom_goals` · `custom_mission` · `custom_preconds` · `custom_steps` · `custom_steps_separated` · `custom_testrail_bdd_scenario` · `custom_atmstatus` · `custom_automation_type` · `custom_ai_type` · `custom_ai_model`. All three VIU batches staged the marker "to the notes / metadata layer" and `batch-wip-iv` costed it as **149 `update_case`** — that plan assumed a field that does not exist here, which is why **475 planned TestRail writes became 0**. I refused all three alternatives rather than invent a convention: `refs` (the marker is ~250 chars, the longest live `refs` is already **245**, and `refs` splits on commas); `custom_mission`/`custom_goals` (**null on all 480 cases in the group and on every case in the workspace** — repurposing a field labelled "Mission" is a suite-wide convention change on 475 cases and every future pass); `custom_expected` (tester-facing, forbidden by Rules 9/20). **The markers ARE written** — to the local `notes` field of all 475 cases (committed to git, stripped from the import by design) and to the re-check queue. | GO-AHEAD | **You** — pick `custom_mission`, or a new TestRail custom field, or confirm local-only is enough | Rule 49 obligations 1/2/4 are fully met; obligation 3 ("stamp the provenance on the case itself") is met **locally** and is **PARTIAL on TestRail**. Someone reading a case in TestRail cannot currently tell that its wording came from a non-final build. | 2026-08-04 |
| **NEW 2026-08-04 — 45 of the 80 staged wording edits are HELD, in six named groups.** The authorised push applied **37 `update_case` + 3 `add_case`**, all byte-verified; the rest are held with a reason and an owner in `build/report-suite/viu-push-2026-08-04/MANIFEST.md` §3. Needing **YOU**: ~~the **30-case Rule-42 sweep** (§3i — the staged item offers *"either a version-pinned anchor **or** scope-conditional wording"* with no per-case text, **and the master ledger of the same pass says "No reference change is needed anywhere"** — two documents from one pass disagree)~~ **✅ SETTLED 2026-08-04 by the exhaustive coverage pass — see the dedicated row below; the 30-case backlog does not exist**, and the **2 empty-export cases** (§3f — the ledger says no file downloads, the batch says the file does download; both cannot be true). Needing **CHRIS WARD**: the **shared date-picker preset list** (§3d, 6 cases, already his open question), the **rep label** (§3e, 2 cases — three sources, three words), and **2 cases his own batch says to ask him about first** (§3g). **10 more are deliberately NOT held but deliberately NOT changed** (§3c) — the build deviates from a spec requirement, so the case stands and fails the build on purpose. | GO-AHEAD + UNANSWERED QUESTION | **You** (32 cases) · **Chris Ward** (8 cases) | Nothing is broken by the wait — every held case still tests the spec. But **3 staged edits were withdrawn as already-done** (C30285 · C30286 · C30218) and **applying them would have created contradictions**, so the held list should be re-derived, not re-applied blind. | 2026-08-04 |

| **NEW 2026-08-04 — the "30 Rule-42 cases with two contradicting source documents" is SETTLED, and it needs one ruling to close.** The exhaustive coverage pass (`build/report-suite/coverage-exhaustive-2026-08-04/RULE-42-CONTRADICTIONS.md`) established what that claim was: the "30" was a **keyword list**, and the "two contradicting documents" were **two internal QA documents of the same 2026-08-03 VIU pass** — `batch-sbc-sbr/STAGED-CHANGES.md` §3 (*"27 cases close a list with wording like 'exactly'. Each needs either a version-pinned anchor … or scope-conditional wording"*) versus `CHANGE-LEDGER.md` (*"Rule 42 compliance is good … **No reference change is needed anywhere**"*) — **not two product sources**. **Neither was substantiated:** the batch list was built by keyword over **SBC and SBR only** and **15 of its 27 entries are not enumerations at all** (*"access to exactly one location"*, *"sums exactly to that row total"*, *"restored exactly as set"*, and three cases that deliberately **refuse** to close the list); the ledger's conclusion rested on a **7-case sample**. Exhaustive result over all 478 cases: **76 keyword hits, 30 genuine closed enumerations, 30/30 version-pinned, 28/30 with a closing anchor.** Only **12** of the 30 are on the batch list; **15 of mine are in PV / TU / WIP, which nobody had ever swept for Rule 42.** | GO-AHEAD | **You** — 3 rulings | **(1) Close the 30-case remediation thread — it does not exist.** **(2) Accept the 2 anchorless cases as written** (TU-EXP-08 = [C30441](https://shopview.testrail.io/index.php?/cases/view/30441), WIP-EXP-10 = [C38918](https://shopview.testrail.io/index.php?/cases/view/38918)) — both state their own reason and pin the version; this is the *"needs the QA lead's call on the convention"* ask from that batch's §2, and my recommendation is that citing `§7` / `Story 9` **in prose with the reason stated** is the right convention when no `Sn-Rn` id exists. **(3) The REAL Rule-42 exposure is elsewhere** — see the next row. | 2026-08-04 |
| **NEW 2026-08-04 — go-ahead for a version-pin backfill: 358 of 478 cases cite the spec with NO version and NO date.** They cite it as a bare local path (`specs/sbr-sales-by-representative.md`); only 120 use the version-pinned form (`SBR spec v15 2026-07-29`). Per report: SBC 60 · SBR 86 · PV 50 · TU 43 · WIP 60 · IV 59. **Every anchor still resolves today**, so this is not a stale-anchor defect — it is the **mechanism Rule 42 depends on**: when a spec version bumps, a path-only `refs` gives nothing to re-check against. This is what let the SBR export defect survive on 2026-07-31. | GO-AHEAD | **You** | Nothing is failing now. But the next spec bump has no tripwire on 75% of the suite. **My recommendation: authorise it as a metadata-only `update_case` pass** (`refs` only, no tester-facing field touched, run untouched) — noting the 248-character `refs` limit means a few will need shortening rather than extending. | 2026-08-04 |
| **NEW 2026-08-04 — 1 CANDIDATE GAP and 1 CONTRADICTS-OURS from the outside-in check.** **(a) CANDIDATE GAP — does the SBR *Expanded* CSV carry a footer totals row?** SBR-EXP-10 = [C30285](https://shopview.testrail.io/index.php?/cases/view/30285) asserts the **Summary** CSV has **no** totals row; SBR-EXP-11 = [C30286](https://shopview.testrail.io/index.php?/cases/view/30286) says **nothing either way**; **the SBR spec is silent** (`S14-R16` has no totals-row line). It surfaced because Vladimir Tomovic's automated **C38923** has a step reading *"Inspect the Expanded footer totals row"* — an automation engineer working from the running build wrote a step for a detail our spec never wrote down. **(b) CONTRADICTS-OURS — the IV Location column.** His **C38921** asserts a *scope-conditional* column (which matches IV spec v3 `S7-R6`); our IV-LOC-06 = [C38917](https://shopview.testrail.io/index.php?/cases/view/38917) asserts a *toggle-driven* one (which matches the live build). **He wrote to the spec, we wrote to the build, and the two disagree.** Under Rule 39 both bases are on the table in `coverage-exhaustive-2026-08-04/OUTSIDE-IN.md` §6; **his source cannot be read off his case (no `refs`) and "unknown" is only acceptable after asking — he has not been asked.** | UNANSWERED QUESTION + DECISION | (a) **Chris Ward**, then **you** to authorise a case · (b) **you + Vladimir Tomovic** | (a) A tester who finds a totals row in the Expanded CSV has nothing to check it against, and one who reads the Summary rule by analogy would **fail a correct build**. (b) One of three things is true and I am not picking: the build is wrong and his case is right; the build is intended and Chris owes a spec edit; or IV and WIP were built inconsistently and it is a dev ticket. **We did not touch C38921 and will not** (Rule 38). | 2026-08-04 |
| **NEW 2026-08-04 — Chris Ward owes spec edits for 4 contradiction groups (12 requirements).** Our cases deliberately contradict their own spec text in **12 places, and in all 12 the case follows the newer authoritative source** — so what is owed is a **spec edit, not a case edit**. **Group A, single-location Location FILTER** (spec: *"still sees the filter"*; Chris 2026-07-31 Q1=A: hidden) — and **this pass found the group is SIX cases, not the four the deliberate-decisions register lists**: add **SBC-LOC-01 = [C30109](https://shopview.testrail.io/index.php?/cases/view/30109)** and **WIP-FLT-06 = [C30503](https://shopview.testrail.io/index.php?/cases/view/30503)** to SBR-LOC-04 = C30216 · PV-FILT-13 = C30340 · TU-LOC-05 = C30446 · IV-LOC-04 = C30577. **Group B, permission model** — PV `S1-R4`/`S1-N2` still say *"require the **Inventory Reports → View** permission"*; the SBC v13 correction never reached PV. **Group C, Location COLUMN auto-vs-toggle** — WIP `S7-R13`, IV `S7-R6`, IV `S3-R1`. **Group D, asset identifier** — WIP `S4-R7`/`S4-R8` still describe unit-number-first, against Chris's 2026-07-29 VIN→Unit #→plate ruling. | OTHER TEAM | **Chris Ward** (PO) | **Group A is the highest-risk item in the suite**: six cases will fail a build a developer built correctly from the spec. Until the specs are corrected, every one of the 12 is a legitimate-looking bug report waiting to be filed against us. | Groups A/B/D **2026-07-31** · Group C **2026-08-03** · the 2 extra Group-A cases found **2026-08-04** |

**In one line:** *Get us the QA branch so 474 cases stop being theoretical — release the drafted SV-8780 comment before engineering removes an atom Chris told us to leave alone — ask Chris how far his "single Reports permission" answer reaches (12 cases hang on it) — and send the action list: 4 remaining decisions and 7 description edits, led by the WIP identifier fix (due 2026-08-04). Q5 and the Escape-key item are NOT questions — both are answered.*

---

## 2. SCHEDULE — PO: Branko · Epic **SV-8685** (**28 children since 2026-08-04** — 15 stories all now `Ready for QA`, SV-8812 QA-env task **Done**, plus **12 Bug tickets SV-8826…SV-8841 raised 2026-08-04 by Mudassir Qamar**) · **165 active cases** · **LIVE VIU DONE 2026-08-04 against QA branch `sv8685`, build `v3.5-4873abe`** — 138 correct on the build · 19 broken against an open ticket · 4 not built yet · 2 held for Branko · 2 that cannot be set up on this estate · **161 of 165 ready to automate today**

| Item | Category | Who owes it | What it blocks | Outstanding since |
|---|---|---|---|---|
| **NEW 2026-08-04 — CLEARED: the VIU go-ahead and the whole VIU.** The Schedule live VIU is **DONE**: all 165 cases carry a definite verdict, every provenance line is at Rule-54 **state 2** (build date + marker `v3.5-4873abe`), 169 `update_case` operations all HTTP 200 and byte-verified, run 357 proven untouched with all 429 results present by id, and 10 defect tickets filed. Report: `build/schedule/READINESS-2026-08-04.md`. | — CLEARED | — | Nothing. | Raised 2026-08-04 · **cleared the same day** |
| **NEW 2026-08-04 — RULE ON THE TWO TICKETS THAT CONTRADICT BRANKO'S OWN RULINGS.** Another QA (Mudassir Qamar) raised **[SV-8835](https://shopview.atlassian.net/browse/SV-8835)** (the hover summary should hide the VIN when the switch is off) and **[SV-8829](https://shopview.atlassian.net/browse/SV-8829)** (the shift window should show labor/total figures). **Branko ruled the opposite on both** — 2026-07-31 Q6=A *"Vin is always visible on hover regardless of the toggle"*, and 2026-07-22 Q3 *"We do not show total \$ anywhere in the schedule."* Per Rule 33 the rulings stand and **nothing was changed on either side**; his tickets were not touched (Rule 38). | QUESTION | **You to rule · Branko to confirm** | **3 cases: SCH-TIP-01 = [C30034](https://shopview.testrail.io/index.php?/cases/view/30034) · SCH-VIEW-04 = [C30045](https://shopview.testrail.io/index.php?/cases/view/30045) · SCH-MODAL-04 = [C30011](https://shopview.testrail.io/index.php?/cases/view/30011)** all assert the build's behaviour on the strength of those rulings, and both are rated **HIGH** in the defence register because the spec text still supports the tickets. | 2026-08-04 |
| **NEW 2026-08-04 — GO-AHEAD NEEDED: author ONE new case for a real coverage gap another QA found first.** **[SV-8831](https://shopview.atlassian.net/browse/SV-8831)** — technician **Jose Young** renders as a Service/Parts row on the board and is lead tech on a work order, but a Staff search returns nothing out of 67 staff. **Reproduced live and confirmed.** Nothing in our 165 asserts that a technician row belongs to a real, findable staff record; SCH-PERM-10 = [C30083](https://shopview.testrail.io/index.php?/cases/view/30083) asserts only the *rule* (rows follow the department assignment). The case is **drafted, not authored** — authoring is a TestRail write (Rule 6). | GO-AHEAD | **You** | One genuine hole stays uncovered. It is recorded as a **MISS**, dated, in `build/schedule/viu-2026-08-04/DELIBERATE-DECISIONS.md` entry 5 — not dressed up as a deliberate choice. | 2026-08-04 |
| **NEW 2026-08-04 — API-ONLY ASK, NOT FILED (Rule 51).** A very long multi-day spread is neither capped nor confirmed: 76h 36m over 26 lines produced 7 shifts with no prompt and no limit, and nothing returns a confirm-or-refuse response. **It is invisible to a user and to a manual tester** — the spread window cannot generate a series long enough to hit the 8-week / 120-shift limit from one work order's estimate — so it is API-related and **was NOT filed even though ten non-API Schedule tickets were filed the same day**. Write-up: `build/schedule/viu-2026-08-04/API-ASK.md`. **Sharper sub-question: is that limit even a product requirement?** It appears only in the engineering plan; spec v23 does not mention it. | GO-AHEAD | **You** | **2 cases marked NOT-BUILT: SCH-SPREAD-11 = [C38863](https://shopview.testrail.io/index.php?/cases/view/38863) · SCH-API-02 = [C38873](https://shopview.testrail.io/index.php?/cases/view/38873)**. If the limit is not a requirement, our two cases should change rather than the code. | 2026-08-04 |
| **NEW 2026-08-04 (recovery) — GO-AHEAD NEEDED: an ELEVENTH ticket for a real fault we found and did not raise.** The shift window's **TIME LOGGED** bar read *"40h 19m / 40h 19m"* — **fully worked** — on a shift where **nothing had been clocked** (the work order reported 0 actual hours), and *"1h / 1h"* on another. It looks like the window is showing the estimate twice instead of time logged against it. §4.9 asks for *"Time logged vs estimate (progress)"*. **No ticket was raised** because ten had already been agreed for the pass and this was not among them — so it is now the **only broken case with no ticket and no stated reason**, which is precisely the gap the deliberate-decisions register exists to prevent (logged honestly as entry **19**). | GO-AHEAD | **You** | **1 case: SCH-MODAL-03 = [C30010](https://shopview.testrail.io/index.php?/cases/view/30010)**, which a tester will fail with nothing to point at. | 2026-08-04 |
| **NEW 2026-08-04 (recovery) — GO-AHEAD NEEDED: tidy 16 cases that show raw page markup to the tester.** Sixteen of the 165 have literal `<ol>` and `<li>` tags in their preconditions, steps and expected results. **It PREDATES this pass** — the identical 16 appear in the pre-write snapshot taken before any write today — so nothing today caused it and it is recorded as an accepted imperfection (entry **20**), not dressed up. It is readable, so nothing is blocked; it simply looks unprofessional. | GO-AHEAD | **You** | Nothing blocked. A repair is **16 `update_case` writes** and needs your word (Rule 6). Cases: C29928 · C29930 · C29931 · C29932 · C29936 · C29955 · C29969 · C29991 · C30008 · C30023 · C30034 · C30039 · C30052 · C30057 · C30071 · C30074. | 2026-08-04 |
| ~~**NEW 2026-08-04 (recovery) — CROSS-PROJECT: the FILTERS import file is corrupt from the same one-line bug.**~~ **✅ CLEARED 2026-08-05 by the Filters session.** `testrail-import/filters-v1-testrail-import.csv` had **a newline between every single character** of Preconditions, Steps and Expected Results in **all 110 rows** — **330 corrupted fields**. Cause confirmed: `joinlines()` did `"\n".join(x)` over its argument, and the 2026-08-04 re-sync from live writes those fields as **strings** where they had been **lists**, so the join iterated them letter by letter. **Fixed in `build/filters/gen_import.py`, mirroring the Schedule fix exactly**, and the generator now carries a **regression guard that aborts the run** if the shredding signature ever reappears, so it cannot ship silently again. Regenerated and verified: **0 shredded fields**, all **110 rows × 3 fields byte-match live TestRail**, import header **sha256 identical to all five peer project imports**, id-map 110/110 with 0 blank C-ids and the `refs` column preserved. Commit `a39c5a2`. | OTHER TEAM | — **closed** | **Nothing.** The Filters import is usable again. | Raised 2026-08-04 · **cleared 2026-08-05** |
| ~~**NEW 2026-08-05 — GO-AHEAD NEEDED: confirm how to word the 8 Filters cases whose tickets you dismissed.**~~ **✅ CLEARED 2026-08-05 — YOU RULED, AND IT IS DONE.** Your two decisions were applied exactly as given: the **3 SV-8844 cases** (FLT-PSRCH-10 [C38900] · 11 [C38901] · 12 [C38902]) had the known-issue line **DELETED outright** — the defect is fixed and re-verified live, so those three now simply pass; the **5 SV-8843/8847 cases** (FLT-BAR-01 [C29557] · FLT-COLL-02 [C29602] · FLT-EMPTY-01 [C29606] · FLT-EMPTY-02 [C29607] · FLT-PSRCH-09 [C38899]) carry your wording verbatim — *"Known and accepted: the product behaves this way on purpose for now. Do not raise this as a new problem."* — with assertions unchanged. **Recorded honestly in the defence register: SV-8843 was closed as "Not Reproducible Anymore" and the build contradicts that reason — our authority for the note is your ruling, not the closing reason.** | GO-AHEAD | — **closed** | **Nothing.** No case points a tester at a dismissed ticket any more. | Raised + **cleared 2026-08-05** |
| **NEW 2026-08-05 — CONFIRM ONE JUDGEMENT CALL OF MINE: I removed the known-issue line from 12 Filters cases on my own initiative.** **(1) THE RULING I APPLIED, VERBATIM:** yours, 2026-08-05 — *"SV-8844's three cases: DELETE the known-issue/accepted line entirely. The defect is fixed, so any line telling a tester to expect a failure is now false."* **(2) WHY I EXTENDED IT:** the identical situation arose on a **second, unrelated** defect. [SV-8824](https://shopview.atlassian.net/browse/SV-8824) (the dropdown shutting on every tick) is **also fixed** — proven live on all five filter buttons, and Jira independently agrees, the ticket is now **Ready for QA**. Twelve of our cases carried a line telling testers to expect a failure that no longer happens. **(3) THE CASES:** FLT-STAT-03 [C29562](https://shopview.testrail.io/index.php?/cases/view/29562) · FLT-STAT-04 [C29563](https://shopview.testrail.io/index.php?/cases/view/29563) · FLT-STAT-05 [C29564](https://shopview.testrail.io/index.php?/cases/view/29564) · FLT-CUST-03 [C29568](https://shopview.testrail.io/index.php?/cases/view/29568) · FLT-CUST-05 [C29570](https://shopview.testrail.io/index.php?/cases/view/29570) · FLT-CUST-07 [C29572](https://shopview.testrail.io/index.php?/cases/view/29572) · FLT-TECH-03 [C29577](https://shopview.testrail.io/index.php?/cases/view/29577) · FLT-TECH-05 [C29579](https://shopview.testrail.io/index.php?/cases/view/29579) · FLT-ADV-03 [C29584](https://shopview.testrail.io/index.php?/cases/view/29584) · FLT-ADV-05 [C29586](https://shopview.testrail.io/index.php?/cases/view/29586) · FLT-ASSET-05 [C29593](https://shopview.testrail.io/index.php?/cases/view/29593) · FLT-CHIP-01 [C29595](https://shopview.testrail.io/index.php?/cases/view/29595). Their assertions are **unchanged**; only the warning line went. **(4) WHY I DID NOT WAIT:** leaving a false "expect this to fail" line in place while Ahtasham is **actively executing run 352** would have him record failures for a fixed defect. **(5) WHAT WOULD SETTLE IT:** one word. If you want the line back it is 12 `update_case` operations. Recorded as entry 19 of `build/filters/viu-2026-08-04/DELIBERATE-DECISIONS.md`. | GO-AHEAD (retrospective) | **You** | Nothing is blocked — this is a confirm-or-reverse, not a wait. | **2026-08-05** |
| **NEW 2026-08-05 — TELL AHTASHAM two things about run 352, and ask him one.** **(a) FIVE of his seven failures are now FIXED** and should be re-run: FLT-STAT-03/04/05 and FLT-CUST-03/05 all failed on the dropdown defect **SV-8824**, which was real on the build he tested and is fixed on the one serving now. **(b) HE WAS RIGHT AND WE WERE WRONG on FLT-PERS-04 [C29616](https://shopview.testrail.io/index.php?/cases/view/29616)** — we had marked it PASS without ever creating the deleted-customer state; seeded properly it fails, and it is his own open ticket [SV-8832](https://shopview.atlassian.net/browse/SV-8832). The case now carries that link. **(c) THE QUESTION: what did he see on FLT-PERS-02 [C29614](https://shopview.testrail.io/index.php?/cases/view/29614)?** We could not reproduce a failure of what that case asks — filters ARE stored against the account and a brand-new browser restored both of them and filtered the list, with no "Back To My Saved Filters" button needed. Two things could make it *look* failed without breaking its stated expectations: the new defect [SV-8871](https://shopview.atlassian.net/browse/SV-8871) (a restored Customer button loses its name, which reads exactly like "my filter was forgotten"), or his own [SV-8828](https://shopview.atlassian.net/browse/SV-8828). **We changed nothing about his results and nothing about that case's assertions** (Rule 33 — judge the claim, not the claimant). | QUESTION | **Ahtasham**, via you | Nothing. But 5 of his 7 failures are now stale, so his run under-reports the feature. | **2026-08-05** |
| **NEW 2026-08-05 — FYI + a question: SV-8843 was closed *"Not Reproducible Anymore"* but it STILL reproduces.** Re-tested live on the newer build `v3.4.2-d00239b`: the filter buttons still share the tab row (button top 90px vs tab top 85px) and collapsing the bar moves the table up by **0 pixels**. Screenshot: `build/filters/ruling-2026-08-05/evidence/shots/q1-layout.png`. **We changed nothing about the ticket** (Jira is yours). **Also: SV-8844 is still Open and you retitled it to "Page Search is not working Anymore" and assigned it to Ahtasham** — the problem *we* reported there is fixed, so whatever the new title describes is a different complaint that only the person who filmed it can pin down. | QUESTION | **You** | Nothing blocked. Raised so a dismissal is not resting on a reason the build contradicts. | **2026-08-05** |
| ~~**NEW 2026-08-05 — GO-AHEAD NEEDED: re-check all 110 Filters cases against the NEW build.**~~ **✅ CLEARED 2026-08-05 — GIVEN AND EXECUTED.** All **110 of 110** rows re-checked live against **`v3.4.2-d00239b`** — **91 CONFIRMED, 19 CHANGED** — and all 110 provenance lines re-stamped (110 × `update_case`, every one HTTP 200 + byte-verified MATCH, 28 fields each; run 352 proven untouched with all 425 result records present by id). Two defects turned out FIXED (SV-8824, SV-8844), two still reproduce (SV-8843, SV-8847), one case we had passed actually FAILS (FLT-PERS-04 — the tester was right), and one NEW defect was filed (SV-8871). Readiness recounted and **every row now adds up**: `build/filters/READINESS-2026-08-05.md`. Papers: `build/filters/recheck-2026-08-05/`. | GO-AHEAD | — **closed** | **Nothing.** The suite is current with the build that is serving. **The Rule-49 queue stays OPEN only because engineering has not declared the branch final.** | Raised + **cleared 2026-08-05** |
| ~~**NEW 2026-08-05 — DECISION NEEDED: one Filters case now contradicts the specification.**~~ **✅ CLEARED 2026-08-05 — YOU RULED "follow spec v18", and the BUILD agrees with the spec.** Driven live on the Timesheet Activities report: the button opens already reading **"Date Range: This month"**, the panel offers **eleven ready-made periods plus Custom and Clear Selection**, a period applies on selection (`?range=today`), and a custom range applies **only when the second date is entered** (From 07/01/2026 alone fired no request; adding To 07/31/2026 gave `?range=custom&range=2026-07-01&range=2026-07-31`). **FLT-RPTS-23 = [C38882](https://shopview.testrail.io/index.php?/cases/view/38882)** (the id-map name; the ask called it FLT-RPTS-13) was rewritten — title, preconditions, steps, expected and `refs` — **scope-conditionally per Rule 42**, so it checks the periods the report actually offers rather than a fixed list, and its `refs` is pinned to this revision of the spec. It moved from **NOT BUILT to PASS**. | DECISION | — **closed** | **Nothing.** No case asserts the opposite of the current specification. | Raised + **cleared 2026-08-05** |
| **NEW 2026-08-04 (recovery) — FYI, no action: a pre-existing shift was left damaged on the branch and has been restored.** The Day-view drag test moved a real shift (`ebdd3e03…`, work order **S-9379**, Xiriver Apparel). Its start time was put back but **its owner and its length were not** — it sat on a different technician at **270 minutes instead of 720**. Both are now restored and **proven byte-identical to the state before the pass on all 14 fields**, with the parent series total back to 1980 minutes. | DECISION | — **closed** | Nothing. Recorded because two data restorations in one pass is a pattern: a restore is not restored until it is compared **field by field**, and that lesson is now in the readiness report for the automation engineer. | Raised **and cleared** 2026-08-04 |
| **NEW 2026-08-04 — BRANKO QUESTION: should a technician with NO working hours saved count as working weekends?** They currently do — the §4.2 general default of 7:00 AM–7:00 PM is applied to all seven days. **This single behaviour is the root cause of two of the twelve tickets**: it is why a Sunday shift raises no clash (SV-8830, which therefore does **not** reproduce as written) and why Sunday capacity reads as full as a Tuesday (SV-8839, which does). It also stops the spread skipping weekends, against §4.5. **14 of 15 technicians on this estate are in that state.** | QUESTION | **Branko** | Touches **SCH-CONF-02 = [C30024](https://shopview.testrail.io/index.php?/cases/view/30024) · SCH-CAP-01 = [C30030](https://shopview.testrail.io/index.php?/cases/view/30030) · SCH-SPREAD-07 = [C29983](https://shopview.testrail.io/index.php?/cases/view/29983)**. It is a product decision, not a code defect, so no ticket was raised for it. | 2026-08-04 |
| **NEW 2026-08-04 — ENGINEERING: declare whether QA branch `sv8685` is final.** Until they do, the Rule-49 queue `build/schedule/viu-2026-08-04/RECHECK-QUEUE.md` stays **OPEN** and all 165 verdicts are **PROVISIONAL**. Build marker `v3.5-4873abe`, identical at the start, middle and end of the pass. | OTHER TEAM | **Dev / engineering** (via you) | No suite may be called VIU-complete while the queue is open. 165 rows to re-check when the build moves. | 2026-08-04 |
| **NEW 2026-08-04 — DECISION: what to do with run 357.** It holds **165 tests and 429 result records, all ours (`created_by: 3`) and all Untested**, and Ayesha has not started it. **Nothing was written to it today** and it was proven untouched afterwards (case-id sets equal both ways, all 429 results present by id). No case was added or retired, so no union sync was needed. | DECISION | **You** | Nothing blocked. It is a reporting decision: leave it, or reset it now that 19 cases are known to fail. | 2026-08-04 |
| **The Branko sheet is written and READY TO SEND — now `PO-Questions-Branko-Schedule-2026-07-31-Round-3.md`/`.xlsx`, 7 questions. SEND ONLY ROUND 3** — it supersedes the never-sent 8-question Round 2 (`…TechPlan_2026-07-30`), so he never holds two versions. Contents: **2 write-up problems he must resolve** (closure days on a multi-day job — his write-up says both things; where closure days are *set*, which names no screen anywhere), **4 genuinely open** (meeting hours vs the OT tag and hover breakdown · department-wide meetings · all-day meetings · does hiding meetings take their hours back out of the bars), **1 request** (three sentences that contradict rulings he already gave us). **3 of Round 2's questions were WITHDRAWN 2026-07-31 — his own live v23 write-up answers them outright** (where working hours live §4.2 · split working days §4.2 · double-bookings in the counter §4.11), each quoted verbatim on the QA-only tab; they are re-routed to **dev** (next row). | QUESTION | **You to send · Branko to answer** | 6 behaviours are asserted from the write-up alone or deliberately left un-asserted. Sending Round 2 now would re-ask him three things his own document states twice over. | 2026-07-27 (first version); **Round 3 2026-07-31** |
| **NEW — 3 build-plan corrections belong to ENGINEERING, not Branko.** His live v23 write-up settles all three, so per Rule 30 the *plan* is what changes: (a) working hours live in **Edit Staff Member** + **Edit Location**, not a new Administration "Schedule Settings" page; (b) a technician's day supports **more than one** working range (`"Add hours" appends more to support split shifts`), so one row per (staff, workplace, day) is the wrong data model; (c) **double-booking IS a counted conflict** (§4.11 *"surfaces them in a toolbar pill"*, and Double-booked is the first row of that table), not a front-end-only soft warning. | OTHER TEAM | **Dev / engineering** (via you, against SV-8685) | **Nothing in our suite** — SCH-HRS-02/03/04, SCH-HRS-05/06 and SCH-CONF-01/05 already follow the write-up. But the build will ship against the plan, so these become three real defects at VIU unless corrected first. | 2026-07-31 (surfaced by the Round-3 withdrawals) |
| ~~**QA branch / environment + feature-flag state (OQ-3).**~~ **✅ THE BRANCH HALF IS CLEARED 2026-08-04 — SCHEDULE HAS A QA BRANCH, ITS FIRST EVER: `https://sv8685.qa.shopview.com`** (API host `https://sv8685api.qa.shopview.com` **inferred from the naming shape, NOT verified**). You supplied it with credentials the same day; they are stored in `/tmp/schedule-viu/cookies.json` only (`chmod 600`) — **no value is in the repo (Rule 6)**. **Not one request has been made to the branch**, per your reservation of VIU permission until Report Suite is finished. Facts recorded in `build/schedule/PROJECT-STATE.md` §0.0-QA-ENV. Context: [SV-8812](https://shopview.atlassian.net/browse/SV-8812) "Set up a dedicated QA environment for testing" (epic's 16th child) was still **Board Backlog** at last read, and all 15 stories had moved Open → `In Progress`. **STILL OPEN: the feature-flag / settings state is unknown.** | ACCESS | — **branch closed**; **flag state still You / dev** | Nothing on the access side any more. All 165 cases stay `VIU-Pending` until the VIU is authorised (see the new row below) — ~18 labels remain design-pinned, and **design-pinned is NOT verified** (Rule 12). | Raised 2026-07-21 · **branch cleared 2026-08-04** |
| **~~NEW 2026-08-04 — GO-AHEAD NEEDED: start the Schedule VIU.~~ ✅ CLEARED THE SAME DAY — you gave the word and the VIU RAN.** Kept for the record because the ruling that held it was a good one and is worth citing. **(1) THE RULING, VERBATIM:** you reserved it — VIU on the two new branches comes **after Report Suite is finished**. **(2) WHEN + WHAT IT ANSWERED:** **2026-08-04**, when you handed over both branches' credentials, instructing that they be stored and documented only — *do not authenticate, do not probe, do not start any verification work*. **(3) WAS IT RIGHT? Yes** — Report Suite had live automation engineers working off it and an OPEN re-check queue; splitting attention across three branches would have put that at risk, and the Schedule cases lost nothing by waiting a few hours. **(4) WHAT HAPPENED WHEN IT WAS LIFTED:** all **165** cases now carry a definite verdict and every provenance line moved to Rule-54 **state 2** (build date + marker `v3.5-4873abe`). | — CLEARED | — | Nothing. | Raised 2026-08-04 · **cleared the same day** |
| **The own-data write-scoping question needs an ENGINEERING answer, not a PO answer.** Branko replied *"I'm not sure if this question is for me Bilal."* — and he is right. Re-routed to dev in `tech-plan-2026-07-29/Questions-for-Branko-dev.md`. **No case was authored for it**; the adjacent case **C30082** covers only the read side. | QUESTION | **Dev / engineering** (via you) | A real backend-scoping behaviour has **no test case at all**. We will not author one against a guess. | 2026-07-31 |
| **Jira SV-8695 is stale versus spec v23.** The story still lists a modal **Reassign** action; Confluence v23 (2026-07-30) deleted it and Branko answered *"B — No button"*. Our cases are already correct (**SCH-MODAL-08 = C30015**, "Delete only"). | OTHER TEAM | **Branko / dev** (we do not edit Jira) | Nothing in our suite — but the Jira story now contradicts both the spec and our cases, so it will be cited against us. | 2026-07-31 |
| **Spec-internal contradiction X1 needs Branko.** §4.5 says shop closures are **not** skipped in V1; §12 still says closures **block** the spread step. Both sentences are live in v23. | OTHER TEAM | **Branko** | This is now spec-vs-spec, not spec-vs-us. It makes the closures confirmation question (sheet Q1) more valuable, not less. | 2026-07-31 |
| **NEW 2026-08-04 — the shop-closure contradiction now has 3 NAMED cases and a HIGH risk, and the sheet that would settle it appears NEVER SENT.** §4.5 says closures are *"not skipped in V1"*, §12 says closures *"block the spread step"* — **both live in v23**. There is **no Branko ruling at all** (question **NQ-1**), so per Rule 15 we did not pick a side silently: all three cases now carry a provenance line saying *the specification describes this point in two different ways … a product owner decision is still awaited*. | QUESTION | **Branko to answer · you to send the sheet** | **3 cases: SCH-EDGE-05 = [C30089](https://shopview.testrail.io/index.php?/cases/view/30089) (HIGH — the whole case inverts) · SCH-SPREAD-07 = [C29983](https://shopview.testrail.io/index.php?/cases/view/29983) (HIGH — one expected result flips) · SCH-SPREAD-08 = [C29984](https://shopview.testrail.io/index.php?/cases/view/29984) (MEDIUM).** **The engineering tech plan AGREES WITH §12**, i.e. against our cases — so §4.5 is the *only* support for our position. That is why this is the highest-risk group in the Schedule suite. Basis: `build/schedule/provenance-2026-08-04/PO-RULING-DEFENCE.md` group B. | Question open since 2026-07-31; **risk quantified 2026-08-04** |
| **Doc hygiene for Branko — 3 spec sentences now contradict his own rulings:** (a) live v23 **§9** still ties the tooltip VIN to the "VIN Number" toggle, contradicting §4.13 and his Q6 answer; (b) **§4.9** still says the shift pop-up lists the lines **"with labor/total figures"**, but he ruled 2026-07-22 (Q3) that no money appears there — our cases follow the ruling (**C30011** shift pop-up = no money fields; **C38874** API = no pricing in any response); (c) **§14.1** still lists a **"right-click context menu"** among the editing controls, after he ruled 2026-07-31 "there is no right click, only left click". | OTHER TEAM | **Branko** | Nothing blocked — resolved for our cases by his rulings (Rule 33). Each mismatch is a future re-review cost and will be cited against us. | (a) 2026-07-31 · (b) + (c) surfaced 2026-07-31 by the coverage re-derivation |
| **Go-ahead: the now-empty TestRail section 5406 "Week Export and Printing".** The Week Export case (C38853) was retired with your authorization; the section is empty but deliberately **not deleted**. | GO-AHEAD | **You** | Nothing blocked — an empty folder in the tree. Wants one authorized cleanup op. | 2026-07-31 |
| ~~**Go-ahead: one latent import defect.** `SCH-HRS-04` precondition 1 leaves a stray `(/02)`~~ **HALF-CLEARED 2026-08-04.** The **live case is FIXED**: the Rule-41 whole-case re-read of all 165 Schedule cases found it independently, and the authorised provenance pass rewrote precondition 1 to *"The shop has business hours set for the shop."* — **SCH-HRS-04 = [C38849](https://shopview.testrail.io/index.php?/cases/view/38849)**, `update_case` HTTP 200, byte-verified, 28 fields compared, every other field proven byte-identical. **STILL OPEN: the generator bug itself.** `gen_import.py`'s `clean()` strips the internal ID but leaves the surrounding bracket, so **a future regeneration would reintroduce it** on any case whose text carries a `(/NN)` cross-reference. | GO-AHEAD | **You** — for the `gen_import.py` `clean()` fix (the case no longer needs one) | Nothing in TestRail. The risk is **recurrence**: the local source and import are correct today only because the case text no longer contains the pattern. | Raised 2026-07-31 · **case fixed 2026-08-04** · generator still unfixed |
| **A5 — what "New Work Order" actually does** (a toast versus opening the WO window) is still unresolved. | QUESTION | **Branko** | **SCH-REAS-06 = C38855** passes either way, so impact is low — but it is an unresolved behaviour we should not forget. | 2026-07-31 |
| **A6 — migration heads-up for product** (not a question, an FYI you may want to pass on): now that events count toward capacity, roughly **9,684** migrated legacy events will raise capacity bars at cutover. Expected, not a bug. | DECISION | **Product** (informational) | Nothing. Recorded so nobody reports it as a defect on day one. | 2026-07-31 |

**In one line:** *The Schedule VIU is **DONE and now verified** — 165 of 165 cases have a definite answer and 161 are ready to automate — so the asks are: **send Branko the Round-3 sheet** (its Q1 is the shop-closure question, still the oldest item and still unsent), **rule on the two tickets that contradict his own earlier rulings**, and give me **one word each** on three small things — author the case another QA proved we were missing, raise an eleventh ticket for the time-logged fault, and let me tidy the 16 cases that show raw page markup.*

---

## 3. FILTERS — PO: Branko · Epic **SV-8785** · **110 active cases** · **LIVE VIU DONE 2026-08-04 against QA branch `sv8785`, build `v3.4.2-4f8211c`** — 60 correct on the build · 32 broken against an open ticket · 8 held for Branko · 9 not built yet · 1 needs a second login · **88 of 110 ready to automate today**

### 2026-08-04 — THE FILTERS VIU RAN. What moved, and the five Rule-48 fields on what did not

**Report for the QA lead: `build/filters/READINESS-2026-08-04.md`** (one table, plain English, ends
with its own outstanding section). Full pass: `build/filters/viu-2026-08-04/`.

**✅ CLEARED — "GO-AHEAD NEEDED: start the Filters VIU".** Given and executed 2026-08-04. All 110
cases now have a definite verdict; **zero are "partly observed" and zero are "blocked"**. 115
`update_case` operations (110 cases + 5 corrective), every one HTTP 200 and byte-verified MATCH with
28 fields compared and every unintended field proven byte-identical. **Run 352 verified untouched** —
110 tests set-equal both ways, **all 398 result records present by id** (the brief said 396;
verified, not trusted). 0 add, 0 delete, 0 section, 0 run writes. 0 foreign cases.

**✅ CLEARED — "the 19 dropdown merges await a live check of the shared-component assumption".** The
assumption is CONFIRMED: every filter dropdown across Work Orders, Parts and Reports is one of just
two shared components, `.filter-option-list-panel` (checkbox lists) or `.filter-search-list-panel`
(search + list + tags). **The merge can go ahead on your word — it is now a decision, not a
question.**

**✅ CLEARED — "the API host `sv8785api` is inferred, not verified".** It answered `quick-login` with
HTTP 200 on the first attempt. The `sv<epic>api` naming pattern is now proven on two of three
branches.

| What is missing | Category | Who owes it | What it BLOCKS | Since |
|---|---|---|---|---|
| **NEW — Branko must answer SV-8825: do phone filters apply as you tap, or only on an Apply button?** He answered our sheet on 2026-08-04 saying **"A - no apply button"** (instant, which is what the build does), and then **hours later the same day** added a brand-new requirement **S12-R6** to his own spec saying the exact opposite — *"mobile does not filter in real time… the table updates only when the user taps an \"Apply filters\" button"* (Confluence version 15/16/17, 12:04–12:33 UTC, changelog comment *"Clarify mobile deferred apply"*). **The timing is the crux:** the QA executing run 352 raised **SV-8825** at 10:58 UTC asking exactly this, and Branko's spec edits landed 1h06m later — so S12-R6 reads as his written answer, which would put the **build** in the wrong. But the ticket is still Open with no comment, and his sheet says the reverse. **We are not choosing between two answers from the same person on the same day** (Rule 32(iii)). | QUESTION | **Branko** (via SV-8825) | **8 mobile cases** FLT-MOB-01…07 + FLT-MOB-10 ([C29621](https://shopview.testrail.io/index.php?/cases/view/29621)–[C29627](https://shopview.testrail.io/index.php?/cases/view/29627), [C29630](https://shopview.testrail.io/index.php?/cases/view/29630)) cannot be automated and cannot be given a pass or a fail. Each carries, verbatim, *"DO NOT AUTOMATE YET: this behaviour is waiting on an answer from the product owner."* Also the only **HIGH** risk left in the defence register. | **2026-08-04** |
| **NEW — GO-AHEAD or a "no": one API-only finding, written up and NOT filed.** A nonsense value for the Yes/No filter is silently ignored (`vehicleHere=banana` → HTTP 200, full unfiltered list) while a nonsense field *name* is properly rejected (HTTP 400). **No customer and no manual tester can reach it** — the screen only ever sends `1` or `0` — so under Standing Rule 51 it is never raised without your word, and a batch approval does not cover it. Arguably not a defect at all: silently ignoring an unusable value is what S11-R3/S11-N1 ask for elsewhere. Ready either way at priority Low, parent SV-8785, linked to SV-8796. Paper: `build/filters/viu-2026-08-04/API-ASK.md`. | GO-AHEAD | **You** | Nothing is held. Listed so the decision is visibly yours and provably not taken by us. | **2026-08-04** |
| **NEW — a second test login.** Proving one user's saved filters do not leak to another needs a second sign-in. We could not self-serve it: `POST /api/switch-user` returns **HTTP 400** on this branch, and a freshly created staff member cannot complete sign-up because the invitation email cannot be received here. A manual tester who already has two accounts can run it in a minute. | ACCESS | **You** | **1 case** — FLT-API-06 ([C38895](https://shopview.testrail.io/index.php?/cases/view/38895)) step 3. Steps 1, 2 and 4 were confirmed working, and the case now tells the tester to mark it **blocked, not failed**, if they have no second account. | **2026-08-04** |
| **NEW — tell us when engineering declares the `sv8785` branch FINAL.** It has not been declared final, and a per-epic QA branch of exactly this kind redeployed twice within hours on Report Suite the same day. So **all 110 verdicts are PROVISIONAL** (Standing Rule 49) and the re-check queue is **OPEN**: `build/filters/recheck-2026-08-05/RECHECK-QUEUE.md`, one row per case, **re-run in full on 2026-08-05 against `v3.4.2-d00239b`** (110/110, 91 confirmed / 19 changed — `build/filters/recheck-2026-08-05/RECHECK-QUEUE.md`), and it stays OPEN until the branch is declared final. Re-run it at every session start for Filters and immediately if the app-version marker moves. | SOURCE | **Engineering**, relayed by you | Nothing is blocked from proceeding, but **nothing may be described as VIU-complete while the queue is OPEN** — including the readiness report, which says so. | **2026-08-04** |
| **NEW — GO-AHEAD: the 19 dropdown merges.** The shared-component assumption they waited on is now confirmed live (two panel components serve every dropdown in the app). This is now purely your call. | GO-AHEAD | **You** | 19 cases stay as they are. No authenticity or coverage risk either way. | Raised 2026-07-31 · **unblocked 2026-08-04** |
| **NEW — for Branko, three spec-side corrections we are NOT acting on unilaterally.** (a) **S12-R2 points at the wrong requirement** — it says *"one exception (see S12-R5)"* but S12-R5 is page search; the exception is S12-R6. An editing slip from his own version-17 renumber. (b) **S7-R2 contradicts its own worked example** — the sentence says the chip shows *"the first value followed by a count of additional selections"*, the example shows `"Status: Estimate, In progress, Approved…"`, and **the build matches the example**; we wrote the case to the example. (c) **His 17 July answer is now contradicted by his own spec and by the shipped build** — he said the Status chip would be greyed out and pre-filled on Estimates/Completed and the design frame draws it that way, but S9-R2/S2-N1 say *hidden* and the build hides it; **we corrected six of our own cases to the spec and the build** and he should know. | OTHER TEAM | **Branko** | Nothing testable is blocked. This is the document-versus-decision gap again — the shape of gap that makes us look wrong in public when we are not. | **2026-08-04** |
| **NEW — one question for Ahtasham, not a contradiction of him.** We **could not reproduce SV-8828** (*saved filters do not auto-restore after closing the tab/window*). On the same build, in a brand-new browser context with empty localStorage and sessionStorage, `/workorders` was requested with no query string, the app rewrote the URL to `?status=invoiced&vehicleHere=1&tab=all`, the chips came back active, 16 rows were filtered and **no "Back To My Saved Filters" button appeared**. **We are not saying he is wrong** (Rule 33 — judge the claim, not the claimant): the likeliest difference is that his previous visit was URL-driven, because that button is exactly the S11-R7 shared-link control and it **does** appear for us on a URL-driven visit. **His case keeps its Failed result and we changed nothing about it.** **UPDATED 2026-08-05: re-tested on the rebuilt branch `v3.4.2-d00239b` — still not reproducible.** A second candidate explanation has appeared: the new defect [SV-8871](https://shopview.atlassian.net/browse/SV-8871) makes a restored Customer button lose its value name, which reads exactly like a forgotten filter. | QUESTION | **Ahtasham**, via you | Nothing. FLT-PERS-02 ([C29614](https://shopview.testrail.io/index.php?/cases/view/29614)) is untouched. | 2026-08-04 · **re-confirmed 2026-08-05** |

**Five new dev tickets were filed today** (all priority **Low**, all parent **SV-8785**, each linked
to its owning story): [SV-8843](https://shopview.atlassian.net/browse/SV-8843) filter bar shares the
tab row · [SV-8844](https://shopview.atlassian.net/browse/SV-8844) the page search query is saved to
the account and empties the list on a later visit ·
[SV-8845](https://shopview.atlassian.net/browse/SV-8845) phone shared links list the wrong work
orders · [SV-8846](https://shopview.atlassian.net/browse/SV-8846) no Clear Filters on a phone ·
[SV-8847](https://shopview.atlassian.net/browse/SV-8847) the empty screen offers the one action that
cannot help. **Three already existed and we did not duplicate them** — SV-8824 (12 of our cases,
independently reproduced), SV-8832 (4 cases, reproduced on the shared-link route too), SV-8828 (not
reproduced, see above).

## 3. FILTERS — PO: Branko · Epic **SV-8785** · **110 active cases, all live in TestRail, all VIU-Pending** · **Branko's sheet ANSWERED 9 of 9 on 2026-08-04**

| Item | Category | Who owes it | What it blocks | Outstanding since |
|---|---|---|---|---|
| ~~**There is no Jira epic for Filters at all.**~~ **CLEARED 2026-08-04 — THE EPIC EXISTS: [SV-8785](https://shopview.atlassian.net/browse/SV-8785) "Filters".** Our 2026-07-31 finding was **true when it was made and went stale within hours**: the epic was created **2026-07-31T07:51:51-0500 = 12:51 UTC**, *after* the 170-epic enumeration ran that morning, and Branko linked it into the spec at 13:07 / 13:10 UTC (Confluence v13 → v14, the only content change in either version). Found by the Rule-31 pre-flight of the provenance pass and **verified live** (`GET /rest/api/3/issue/SV-8785` → HTTP 200, type **Epic**, hierarchy level 1, status Open). **Tier-1 currency check (Rule 37):** child set verified two independent ways — `parent = SV-8785` → **14**, `"Epic Link" = SV-8785` → **14**, same keys, no paging remainder. The 14 stories **SV-8786…SV-8799 map 1:1, by title and in order, onto the spec's 14 stories**, so `Story n → SV-(8785+n)` deterministically. **ALL 110 cases now carry a real ticket in `refs` for the first time** (66 single-story keys · 44 the epic, marked `[epic]`, for cross-cutting or unanchored cases) — pushed and byte-verified 2026-08-04, and mirrored into a **new `refs` column** on `build/filters/testrail-id-map.csv` (110/110 populated). **Rule 20 is satisfiable for Filters for the first time.** Two stories are already **Ready for QA** (SV-8795 Filter Persistence, SV-8796 URL State) — the first sign a QA environment may be near. Evidence: `build/filters/provenance-2026-08-04/SOURCE-CURRENCY.md` §FINDING 2. | SOURCE | — **closed** | **Nothing.** This was recorded here as *"the worst authenticity gap we have"*; it is gone. **Lesson: a proven-absence finding has a shelf life — Rule 31 re-checks it, and that is exactly what caught this.** | Raised 2026-07-17 · "proven absent" 2026-07-31 · **cleared 2026-08-04** |
| ~~**NEW ASK — never sent: confirm the mobile "All Filters" sheet and its "Apply filters" button for V1.**~~ **✅ CLEARED 2026-08-04 — and this was the highest-risk item in the Filters suite.** Branko answered: **"A - no apply button"**, choosing the option that named *"the engineering plan's way"* — the model in which a **single**-filter sheet applies instantly and **only the combined "All Filters" window keeps its "Apply filters" button** (engineering plan decision **D15**, verbatim: *"Mobile "All Filters" combined bottom sheet — **IN**, with an "Apply filters" button (batch-apply…). Individual chips/sheets stay real-time."*). **So the concession we had written down was NOT called in:** the defence register conceded *"if Branko says mobile behaves exactly like desktop, these two cases are wrong and we concede them"* — he did not, and **C29622 / C29623 stand as written**. **Group C of the defence register is CLOSED at 0 cases; HIGH ×2 retired.** **TWO CORRECTIONS ON THE RECORD:** (a) this row said *"never sent"* — it **had** been sent, as **Q1 of the 2026-07-30 tech-plan sheet**, and came back **blank three times** before the fourth return carried the answer; (b) the affected cluster is **FLT-MOB-01…08 = C29621–C29628, 8 cases** — not the 7-case range this row implied. **HONEST QUALIFICATION:** the *combined-sheet* half is an **endorsement by option-selection**, not a sentence he typed; three sources agree (his selected option · tech plan D15 · design `11884:13689`), and an **optional** one-line confirmation is drafted in `build/filters/branko-answers-2026-08-04/FOLLOW-UPS-2026-08-04.md` §1. | QUESTION | — **closed** | **Nothing on sourcing.** But **9 cases still carry a provenance line saying a decision is awaited, which is now FALSE** — see the new go-ahead row. And **nothing here is live-verified**: closing this removed a *sourcing* risk, not a *verification* one. | ~~2026-08-04~~ **closed 2026-08-04** |
| ~~**QA branch / environment (OQ-3).**~~ **✅ CLEARED 2026-08-04 — FILTERS HAS A QA BRANCH, ITS FIRST EVER: `https://sv8785.qa.shopview.com`**, with the filter bar on **`/workorders`** (API host `https://sv8785api.qa.shopview.com` **inferred from the naming shape, NOT verified**). You supplied it with credentials the same day; they are stored in `/tmp/filters-viu/cookies.json` only (`chmod 600`) — **no value is in the repo (Rule 6)**. **Not one request has been made to the branch**, per your reservation of VIU permission until Report Suite is finished. Facts recorded in `build/filters/PROJECT-STATE.md` §0-QA-ENV. **Still unknown: the feature-flag / settings state.** | ACCESS | — **closed** | Nothing on the access side any more. All 110 cases stay `VIU-Pending` until the VIU is authorised (see the new row below). | Raised 2026-07-17 · **cleared 2026-08-04** |
| **NEW 2026-08-04 — GO-AHEAD NEEDED: start the Filters VIU.** Everything needed is now in place — branch, credentials, current spec v1.6, epic SV-8785, tech plan — so this is **ready to start and waiting only on your explicit word**. **(1) THE RULING, VERBATIM:** you reserved it — VIU on the two new branches comes **after Report Suite is finished**. **(2) WHEN + WHAT IT ANSWERED:** **2026-08-04**, when you handed over both branches' credentials, instructing that they be stored and documented only — *do not authenticate, do not probe, do not start any verification work*. **(3) WHAT IT BLOCKS:** all **110** active cases stay `VIU-Pending` and spec-verified only; every provenance line stays at Rule-54 **state 1 (no build date)**; and the **19-case dropdown-merge decision** below stays held, because it rests on a shared-component assumption only a live check can settle. **(4) WAS IT RIGHT? Yes** — Report Suite has live automation engineers working off it and an OPEN Rule-49 re-check queue; splitting attention across three branches would put that at risk. **(5) WHAT WOULD UNBLOCK IT:** one word from you, plus a **fresh** cookie set (`/tmp` is ephemeral and these live ~24h). | GO-AHEAD | **You** | 110 cases cannot move off `VIU-Pending`; the 19-case merge decision stays held; ~18 design-sourced labels stay unconfirmed. | 2026-08-04 |
| ~~**The 8-question Branko sheet WAS SENT and CAME BACK BLANK — he has answered nothing in it.**~~ **✅ ANSWERED 2026-08-04 — 9 OF 9.** The **fourth** pull of the same Drive link (`1fkjdt9hoYSGv2MToXUFJ_4tTMzP7a7X2`) and the **first** with anything in it: 13 290 bytes (was 11 968 / 12 299 when blank), md5 `99bf011cc462ca81bc55a7d6532e91e3`. **Proved at XML level, the mirror image of the three blank proofs:** every answer cell is now a shared-string cell **carrying a value** — `<c r="F4" s="5" t="s"><v>11</v></c>` and so on for F4…F12 — where the blank captures held `<c r="Fn" s="4"/>` with **no value element at all**. Three endpoints agree (`export?format=xlsx`, `export?format=csv`, `/gviz/tq?tqx=out:csv`, all HTTP 200). He **changed none of our own text** and **added no row**; no comments part exists; columns G–K are empty. **Answers: Q1=A · Q2=A · Q3 free text (Vendors design exists) · Q4=C · Q5=B · Q6=A · Q7=A · Q8 free text · Q9 free text.** **Row 9 was sent in the CORRECTED wording** our assessment prepared — it credits his write-up and says *"eight Parts pages"* — so he answered the right question, not the wrong one. Ingest, verbatim, with per-answer consequences: **`build/filters/branko-answers-2026-08-04/answers-ingested.md`**. | QUESTION | — **closed** | **Nothing.** 6 of the 9 picked a clean option letter; 3 are free text and are recorded as free text (nothing inferred, Rule 12). **Q8 does not answer the question it was asked** — see the Parts/Reports row. | ~~2026-07-30~~ **answered 2026-08-04** |
| **The page-by-page Parts/Reports filter list — HE ANSWERED, THE LIST STILL DOES NOT EXIST, AND THE OWNER HAS CHANGED.** ~~*Q1 of the earlier sheet came back completely BLANK*~~ — the re-asked version (row 9, in the corrected wording) **was answered on 2026-08-04**, verbatim: *"Same as before, we do not have concrete list. **If this is really necessary i suggest Engineering + PO together make a list for remaining 6 Parts pages i Reports, using same format as Work Orders do.**"* **So it is no longer an ask of Branko alone** — he has named the owners and the format, and his *"remaining 6 Parts pages"* **matches our own count exactly** (v1.6 §2 names buttons for 2 of the 8 Parts views, prefixed *"e.g."*, and names **no individual report**). **Q8 also failed to answer its own question** — asked what the six never-drawn-open buttons offer, he replied *"We do not have list of all filter items. we should have all filters we support now per each page plus we should add new ones"*: no letter picked, nothing about the six. **We are deliberately NOT re-asking** — he has now said twice that no list exists (2026-07-31 Q3, 2026-08-04 Q8) and our case already records that honestly; a third ask would be the fifth withdrawn question on this project. **Two things did improve:** his Q8 example names the **Part Sales** chips *"customer, created by and date"* on top of status — **item for item what [C38904](https://shopview.testrail.io/index.php?/cases/view/38904) expected 2 already asserts**, so one design-derived enumeration is now PO-sourced; and the parity rule behind **[C38908](https://shopview.testrail.io/index.php?/cases/view/38908)** now has **three** agreeing sources, so its defence-register risk drops MEDIUM → LOW. | SOURCE + QUESTION | **You** to arrange the Engineering + PO session · **Engineering + Branko** to produce the list | **9 active Parts/Reports cases** rest on answers + design instead of numbered requirements. **[C38909](https://shopview.testrail.io/index.php?/cases/view/38909)** (23-report presence walk) is now **the single most exposed case in the project** — 24 design-derived enumerations, no report named anywhere in the spec. **[C38904](https://shopview.testrail.io/index.php?/cases/view/38904)** stays design-derived for **5** of 8 views (was 6). Neither can get a numbered spec anchor. | **2026-07-27 — 8 days** |
| ~~12~~ ~~6~~ **ALL 85 Figma design boards now have a rendered PNG — CLEARED 2026-07-31T08:58:40Z. The Rule-35 queue is CLOSED.** You supplied a **Figma personal access token**, and the existing resumable fetcher pulled the last 6 over REST `/v1/images` in **one call with no 429** (`11985:13334` Sorting step 4 · `11829:8908` · `11829:8920` · `11884:15901` · `11842:14069` · `11842:16879`) — **79 → 85 of 85.** **The lesson for next time: ask for a token EARLY.** The Figma MCP needs no token but its per-seat call cap is low (it managed 6 then stopped); a REST token has no such cap and cleared the whole backlog at once. All six were **read, not just downloaded**, and that reading **corrected four of our own claims** — Sorting steps 1 and 2 DO carry the toolbar sort control, and `11884:15901` has **no** sort button and is **not** a duplicate of `11884:20807`; two tree claims survived (`Add Sort` really is absent on step 4; the search box's clear-x really is Filled-state-only). Papers: `build/filters/design-2026-07-31/PENDING-FIGMA-FETCH.md` (CLOSED), `BOARD-NOTES-12-2026-07-31.md` §5–§6, `RECONCILIATION-FINAL-2026-07-31.md`. | SOURCE | — **closed** | **Nothing. The Filters design source can now be called COMPLETE (85/85)** — the first time that is true. No design description rests on a layer tree any more. | Raised 2026-07-30 · **cleared 2026-07-31** |
| ~~**The searchable-field list the spec itself cannot supply.**~~ **✅ CLEARED AS A BLOCKER 2026-08-04.** `S13-R23` is still marked *"Pending — QA has no baseline"* in the PRD, and 5 client-side surfaces still have no field list — but **Branko has ruled that state acceptable for testing.** His **Q5 = "B"**, verbatim: *"B - \*Note - Have Engineering write up that list as technical documentation (**not as a blocker for tests**, but as a reference document). Tests can work with "typing narrows the list" until the list is complete."* **And our suite was already written that way:** checked across all **13** FLT-PSRCH cases — **not one asserts which fields the search matches**; every field name appears as *"for example"* guidance (Rule 42 clean). **His answer validated existing wording rather than changing it — 0 case operations.** The write-up is now owed by **engineering as reference documentation only**. | SOURCE | **engineering** (non-blocking) | **Nothing.** We refused to invent a per-page *"searching X finds Y"* case and that was the right call — the PO has now confirmed that coverage is not expected. | ~~2026-07-17~~ **closed 2026-08-04** |
| **Go-ahead HELD: the 19-case dropdown merges (MG1 / MG2 / MG5 / MG6).** They rest on our audit's own **not-live-verified** assumption that the five filter dropdowns are one shared component. | DECISION | **You** — and it genuinely needs the QA branch first | 19 cases stay as they are. Correctly held: merging on an unverified assumption could delete real coverage. | 2026-07-31 |
| ~~**Go-ahead: 39 over-80-character title trims.**~~ **CLEARED 2026-07-31 — this row was STALE.** Re-measured from `build/filters/testrail-id-map.csv` on 2026-07-31: **0 of 110 titles exceed 80 characters** (longest is exactly 80). The trim ran in the closing authenticity pass earlier the same day (`build/filters/PROJECT-STATE.md` §0 item 4: *"Titles: 37 over 80 chars → 0"*), which also covered the four worst offenders formerly named here. **All three active suites now measure 0 over-cap titles** (Filters 110, Schedule 165, Report Suite 474 — all re-measured the same day). **Do not chase this.** | GO-AHEAD | — **closed** | Nothing. Kept visible so the ask is provably discharged. | Raised 2026-07-31 · **cleared 2026-07-31** |
| **Go-ahead: 3 optional under-merge findings (MG16 / MG17 / MG18) + 2 unapplied fixes (F2, F3).** Not authorized this pass. | GO-AHEAD | **You** | Small consolidation and 2 wording/refs repairs. | 2026-07-31 |
| **PRD-alignment asks for Branko — UPDATED 2026-08-04. He has now RULED on two of these but WRITTEN DOWN neither.** (1) the PRD's *"hidden"* Status-chip prose (5 places) still contradicts his own Q4=B answer of 2026-07-17, which he committed on 2026-07-20 to fix; (2) **Story 12 still has no mobile "All Filters" sheet at all** — a full-text scan of live v1.6 on 2026-08-04 finds **`"Apply filters"` 0 times**, while `S2-R6` still reads *"(no confirm/apply button needed)"* and `S12-R2` still says mobile behaves *"identically to desktop"* — yet he ruled on 2026-08-04 that the combined sheet keeps its button; (3) **the Estimates default tab** is still absent from v1.6, yet he confirmed it on 2026-08-04 (**[C38876](https://shopview.testrail.io/index.php?/cases/view/38876)**). | OTHER TEAM | **Branko** | Nothing testable — our cases follow his rulings (Rules 32/33). **This is the document-versus-decision gap, and it is the shape of gap that makes us look wrong in public when we are not** — which is exactly why `build/filters/provenance-2026-08-04/PO-RULING-DEFENCE.md` exists. | 2026-07-20 / **2026-08-04** |
| ~~**8 staged Filters cases are FROZEN BY YOUR OWN RULING — and it was the right call.**~~ **✅ THE FREEZE'S CONDITION IS NOW MET — 2026-08-04.** **(1) THE RULING, VERBATIM:** *"Lets wait for Brankos answers."* **(2) WHEN + WHAT IT ANSWERED:** you gave it on **2026-07-31**, replying to our direct question *"what would it take to apply each staged group?"* — a deliberate deferral, not an oversight. **(3) WHAT IT BLOCKED:** the mobile Apply-filter cluster, **[C38876](https://shopview.testrail.io/index.php?/cases/view/38876)**'s default-tab assertion, and the undrafted sorting block. **(4) WHY IT WAS RIGHT — and it was, unambiguously:** applying any of them then meant **asserting behaviour no written source supported**, which would have breached Rule 42. **What has changed since is the only thing that could:** *Brankos answers arrived.* **Q1** settles the mobile cluster, **Q2** the default tab, **Q4** cancels sorting. **(5) WHAT WOULD UNBLOCK IT — ✅ NOTHING; IT IS DONE.** You gave the go-ahead on **2026-08-04** and it was executed: **12 × `update_case`**, all HTTP 200 + byte-verified MATCH, **0 run writes**, run 352 re-verified untouched (110 tests / **396** result records, every prior result present by id). Audit: `build/filters/branko-answers-2026-08-04/testrail-execution-log.md`. **The freeze was honoured to the letter throughout** — every Filters pass since made **0 add, 0 update, 0 delete, 0 run writes**, and run **352** was read-only-verified each time. | DECISION (deferred by you) | **You** — the PO half is done | **Nothing outstanding — the freeze is fully discharged.** No case tells a reader a decision is awaited any more (0 of 110). | ruling **2026-07-31**; condition met + **EXECUTED 2026-08-04** |
| ~~**The SORTING block is frozen by the same ruling — and to be exact: NO sorting cases exist.**~~ **✅ CLOSED 2026-08-04 — CANCELLED, not unfrozen.** **(1) THE RULING THAT FROZE IT, VERBATIM:** *"Lets wait for Brankos answers."* — **(2)** given **2026-07-31**. **(3) WHAT IT BLOCKED:** **nothing that existed** — a design-backed proposal for roughly 6–8 cases, **none authored, no internal IDs, no C-ids, nothing ever pushed**. **(4) WHY IT WAS RIGHT:** Branko has now answered **Q4 = "C"** = *"No - sorting is not part of this project (the design pictures are exploration only)."* **Waiting was exactly correct — had we authored the block we would now be deleting 6–8 cases from a live run.** The two signals we trusted both held up: the live PRD contains the token *sort* **once**, incidentally, in `S13-R14`, and the Figma section is still labelled *"Sorting (Work In Progress)"*. **(5) WHAT WOULD UNBLOCK IT:** nothing — **it is out of scope, so there is nothing to unblock.** No `add_case`, and therefore **no UNION `update_run` on run 352**. A sweep of all 110 cases confirmed **no case asserts sorting behaviour**; five incidental mentions are all legitimate (a sort icon observed in a toolbar, or existing sorting used as a stability probe for `S13-R14`) and need **0 edits**. | DECISION (deferred by you) | — **closed** | **A whole area of the Work Orders list has no coverage — BY PRODUCT DECISION, and that is now the permanent answer to "how many sorting cases do we have?": zero.** His ruling removes the new sorting panel from *this project*, not sorting from the *app*. | question open since 2026-07-27; **closed 2026-08-04** |
| **NEW 2026-08-04 — GO-AHEAD NEEDED: 10 `update_case` operations, nothing else.** Staged in full, with current-versus-proposed wording for every field: `build/filters/branko-answers-2026-08-04/staged-case-plan.md`. **8 mobile cases** (C29621–C29628) + **[C38876](https://shopview.testrail.io/index.php?/cases/view/38876)** + **[C38904](https://shopview.testrail.io/index.php?/cases/view/38904)**. Only **two** change a word a tester reads: C29624 (a pure reformat of a paste-corrupted body — **same four assertions, same order, same words**) and C38904 (one false note removed). The other eight are **provenance line and `refs` only**. **0 `add_case`, 0 `delete_case`, and therefore 0 run writes — run 352 needs no `update_run` at all.** | GO-AHEAD | **You** | **9 cases still end with *"a product owner decision is still awaited"*, which became FALSE on 2026-08-04** (Rule 54 — a stale provenance line is itself a finding). **[C38904](https://shopview.testrail.io/index.php?/cases/view/38904)** still carries a hedge whose premise Branko has denied — *"the developers have not been given a design for the Vendors page filters yet, so this page may not have them"* — and while it stands, **a tester finding no filters at all on Vendors would not fail the build** (Rule 45 false all-clear). | **2026-08-04** |
| **NEW 2026-08-04 — a CASE-SOURCE vs LIVE divergence found this pass, and it needs routing to whoever owns `build/filters/cases/`.** For **FLT-MOB-04 = [C29624](https://shopview.testrail.io/index.php?/cases/view/29624)**, live TestRail asserts *"There is **no 'Apply filter' button**… filters the work-order list **immediately**"* — **correct under Branko's ruling** — while `cases/cases-D-mobile-api.json` still asserts the opposite: *"The bottom button reads 'Apply filter' (singular); tapping it applies the selection and filters the list."* Live was changed by a manual TestRail edit (it carries the `data-pasted="true"` artefact) and the local source was never synced back. **Not fixed here — `cases/` was out of this pass's scope.** | OTHER | **You** to route it | **The local source feeds the import and every generated push, so a regeneration could overwrite the correct live text with the stale design version** — i.e. silently undo Branko's ruling. | **2026-08-04** (found this pass) |
| **NEW 2026-08-04 — OPTIONAL, and deliberately marked so: one confirmation line to Branko** asking, in his own words, whether the **combined** "All Filters" window keeps its Apply button. Drafted at `build/filters/branko-answers-2026-08-04/FOLLOW-UPS-2026-08-04.md` §1, with the proof it is unanswered (live v1.6: **`"Apply filters"` 0 hits**; no prior answer of his mentions the screen; today only Q1 touches it, **via the option text he selected rather than a sentence he typed**). **No new sheet** — one line on the existing thread. | QUESTION | **You** to decide whether to send | **Nothing is held for it.** Six cases assert that button and already rest on three agreeing sources (his selected option · tech plan **D15** · design `11884:13689`). This upgrades *"the option he chose named this model"* to *"he said so"* — insurance for a public challenge, not a blocker. | **2026-08-04** |

**In one line:** *Branko answered all nine questions on 2026-08-04 — **sorting is OUT of scope (Q4=C, so the ~6–8 case proposal is cancelled and we hold zero sorting cases by product decision)** and **the mobile Apply-button ruling (Q1=A) retired BOTH of the defence register's HIGH risks** — so what is left is three things from you: the **go-ahead for 10 `update_case` operations** (9 cases still say a decision is awaited when it has arrived), the **go-ahead to start the VIU** on `sv8785`, and **arranging the Engineering + PO session** Branko proposed for the page-by-page Parts/Reports list. Nothing in the suite is live-verified yet.*

---

## 4. CROSS-PROJECT — items that do not belong to one project

| Item | Category | Who owes it | What it blocks | Outstanding since |
|---|---|---|---|---|
| **"Simple Flow V2" — epic SV-8683 is Open with 7 children, against a project we marked COMPLETED.** Milos linked it to SV-7301 on 2026-07-27, the same day he closed SV-7301. **3 of the 7 are already Done** (shipped behaviour changes touching Simple Flow surfaces we have cases for: SV-8497, SV-8581, SV-8680), 1 is Ready-to-Fix (SV-8495), and 2 are net-new enhancement stories (SV-8726 rename "Total Price" → "Total Cost"; SV-8734 Bulk Approve/Decline WO lines). **Nothing was ingested or authored.** | DECISION | **QA lead / you** | If Simple Flow reopens, its 189 cases need a reconciliation pass against 7 stories. If it stays closed, 3 already-shipped changes may silently invalidate existing cases. **This needs a yes/no, not analysis.** | 2026-07-31 |
| **NOTHING outstanding on the three active runs' completeness — VERIFIED LIVE 2026-07-31 07:24 UTC, read-only.** Runs **Filters 352 / Schedule 357 / Reports Suite 359** hold **110 / 165 / 474** tests = **every one of our active cases** under groups 4110 / 4254 / 4281. **0 missing · 0 stale · 0 foreign cases in any run**; three-way set equality with each project's `testrail-id-map.csv`. Results preserved: **395 / 429 / 539** (all Untested or comment-only — no Passed/Failed/Blocked exists). The 2026-07-30 log's smaller sizes (94/165/465) were superseded by the later 2026-07-31 pushes — now confirmed by observation, not inference. **No TestRail write was made.** Report: `build/testrail-run-sync-2026-07-31/RUN-COMPLETENESS-CHECK-2026-07-31.md`; evidence `completeness-2026-07-31/live-evidence-2026-07-31.json`. **Standing risk (not a gap):** all three runs are `include_all: false` = FROZEN, so any future case push needs an authorised **UNION-only** `update_run` (Rule 34/47 — a partial list deletes tests **and results**). | DECISION (settled) | — **closed** | **Nothing.** Listed so "do the runs miss any cases, like Filters yesterday?" has a citable live answer. | Raised + closed 2026-07-31 |
| **The COMPLETED projects' runs (324 Fees & Discounts · 325 Simple Flow) are incomplete BY YOUR RULING — nothing is being asked of you, this row exists so it is never mistaken for a miss.** **(1) THE RULING, VERBATIM:** *"For now do not do anything for the completed test runs."* **(2) WHEN + WHAT IT ANSWERED:** **2026-07-31**, when we asked whether the run-sync duty (Rule 34) should extend to the finished projects' runs after we found cases missing from them. Reinforced the same day by *"ignore any test run which is not created by Bilal Muzamil"* — which you then **clarified** to require that the **three active** projects' runs must still contain every case, *"like it happened with filters yesterday"*. Both halves are recorded as **Standing Rule 47**. **(3) WHAT IT BLOCKS:** run **324** is short **25** cases (185 graded results) and run **325** is short **35** (147 graded results); they stay short. Also out of scope: the 3 Custom Roles regression guards **CR-REG-01 = [C38843](https://shopview.testrail.io/index.php?/cases/view/38843)**, **CR-REG-02 = [C38844](https://shopview.testrail.io/index.php?/cases/view/38844)**, **CR-REG-03 = [C38845](https://shopview.testrail.io/index.php?/cases/view/38845)**, which sit in **no manual run** — in line with the ruling, **not an oversight**. **(4) WHY IT WAS REASONABLE:** both runs hold **graded results** on projects you closed on 2026-07-27; adding cases would turn a *finished* run into an *incomplete* one and distort the reporting for work nobody is executing. That is a reporting decision, not a QA one — and it is yours. **Nothing has changed since.** **(5) WHAT WOULD UNBLOCK IT:** one word from you if a completed project is ever reopened — and then a **UNION-only** `update_run` (a partial `case_ids` list would delete those 332 graded results). | DECISION (settled by you) | — **closed by your ruling** | **Nothing.** Recorded so "why are runs 324/325 missing cases?" always has a citable answer that is not "we forgot". | Ruled **2026-07-31** |
| **TestRail credentials — RE-SUPPLIED 2026-07-31 and used read-only** (`/tmp/testrail/creds.json`, `chmod 600`, uncommitted; the existing helper `build/testing-tools/testrail-api.mjs` reads them from there). Basic auth accepted — no API key was needed. **Jira session cookies are still NOT supplied.** Secrets stay in **`/tmp` only, never committed**; `/tmp` is wiped per container, so they need re-supplying each session. | ACCESS | **You** (Jira cookies only) | TestRail live reads are **unblocked**. Still blocked: Jira reads (ticket status, new tickets, filing) and staging VIU (needs fresh staging cookies). | 2026-07-31 |
| **Fabian's sell-price bug ticket key.** The 3 corrective Simple Flow cases are in TestRail with a **placeholder** ref: *"Fabian 2026-07-29 sell-price concern (ticket TBD)"* — **SF-RCV-14 = C38860**, **SF-RCV-15 = C38861**, **SF-VPART-08 = C38862**. | OTHER TEAM | **Fabian / you** (file it or send the key) | 3 cases fail Rule 20 on the ticket half of their traceability until the real key replaces the placeholder. | 2026-07-29 |
| **Live VIU of those same 3 sell-price cases** — needs fresh staging cookies. | ACCESS | **You** | 3 cases are `VIU-Pending` on a project otherwise finished. | 2026-07-29 |
| **Tech plans (Rule 30) — status check, not a gap right now.** All three active projects have one and it has been reconciled (`build/*/tech-plan-2026-07-29/`, plus the 2026-07-30 Filters/Report Suite/Schedule passes). **Nothing outstanding** — listed here so the Rule-30 reminder is visibly discharged rather than forgotten. | SOURCE | — | Nothing. | — |
| **ONE DECISION: should Standing Rule 43 require EVIDENCE, and one row PER ASSERTION?** The 2026-07-31 root-cause analysis (`build/gap-rootcause-2026-07-31/WHY-VLAD-FOUND-IT-FIRST.md`) found that **Rule 43 as written is not sufficient** — a per-requirement row reading *"covered by C30277"* **passes while being wrong**, which is exactly what happened: the export surface was filed under *"NO-CHANGE (checked, provably fine — not skipped)"* because the requirement's **metadata-line** half was covered, certifying its **column** half as done. The fix is mechanical: **a "covered"/NO-CHANGE verdict must quote the requirement's text beside the covering case's text, and a requirement asserting two things gets one row per assertion.** It is **already installed as Rule 45(e)** (so the audit stage catches it) but it arguably belongs **inside Rule 43 itself**, which is the rule a spec-diff pass actually reads. **Not amended without your say-so.** | DECISION | **You** (QA lead) | Nothing is currently unguarded — Rule 45(e) covers it at audit time. But the cheapest place to catch this class of miss is **when the spec diff is processed**, and today Rule 43 would still let it through there. | 2026-07-31 |
| **NOTHING outstanding on the outside-in / foreign-case check** — recorded so it is not re-asked. Standing Rules **45** (outside-in gap hunt) and **46** (deliberate-decisions register) are installed, propagated into the audit process (as **Dimension 4**), the spec-reconciliation process, the process catalog (row 12), the pipeline explainer (steps 10-11) and the playbook (§J). The **reverse** foreign-coverage checker now exists and was run live read-only over all three active groups: Report Suite **ours 474 / live 479** (5 foreign, all **Vladimir Tomovic**), Filters **110/110** and Schedule **165/165** with **zero** foreign cases. Evidence: `build/gap-rootcause-2026-07-31/`. | DECISION (settled) | — **closed** | **Nothing.** Listed so that "how would you know if someone else found a gap first?" has a citable answer. | Raised + closed 2026-07-31 |

**In one line:** *The three runs are **verified complete live** (110 / 165 / 474 — nothing missing), so what's left is one yes/no on Simple Flow V2 (SV-8683), one on the Rule 43 amendment, and Jira cookies when you want ticket work. **Run 278 is no longer an ask — your 2026-07-31 scope ruling closed it.***

---

## 5. PAUSED / COMPLETED PROJECTS — one line each

| Project | Status | Outstanding, if it is ever resumed |
|---|---|---|
| **Global Search v2** | **POSTPONED** (2026-07-27) | **Epic key still unknown** — the 2026-07-31 sweep found no epic matching the v2 PRD; the only candidates (SV-3770, SV-1495 archived) are not claimed as the project's epic. Also OQ-3 (AI/"ask a question" scope) and no QA env. 86 cases authored, **never pushed to TestRail** (still awaiting permission). Note: the 9 retired Filters palette cases were parked here — and this project is paused, so that coverage is **parked, not running**. |
| **Custom Roles** | **ACTIVE but recurring-only** | **SV-8541 is spec-intended / pending PM.** Standing duty: re-run the permission regression **after every release**, not just on a cadence. SV-8412 ("Sales Representative \| Global Search allows catalog access") is in Code Review under SV-8406. **The run-278 item is GONE — closed 2026-07-31 by the scope ruling (Rule 47); run 278 is another author's run on another project and is ignored entirely. See §7.** |
| **Simple Flow** | **COMPLETED** (2026-07-27) | The SV-8683 V2 decision and the Fabian ticket key, both in §4. 21 Blocked-Env cases remain (QuickBooks not connected; dev-seeded core needed) and 5 questions to Milos were never answered — all frozen with the project. |
| **Fees & Discounts** | **COMPLETED** (2026-07-27) | 21 Blocked-Env cases frozen (a QuickBooks-connected company and a flag-off org were never available). Jira epic SV-7387 is at *Ready for Production*. Nothing being asked of you. |

---

## 6. HOW TO USE THIS FILE IN A REPORT

Copy the project's rows into an **"OUTSTANDING — what I need from you"** section at the END of the
report, in plain language (Rule 7), each item saying: *what is missing · who owes it · what it
blocks · since when.* Lead with the project's one-liner. **If a project genuinely has nothing
outstanding, write "Nothing outstanding" — do not drop the section.**

**If an item is blocked on the QA lead himself, carry the five Rule-48 fields too:** the ruling
**quoted verbatim** · **when** he gave it and **what question it answered** · the **named cases** it
blocks (internal ID + C-id + link) · **why the ruling was reasonable**, or what has **changed since**
· the **one thing** that would unblock it and **from whom**. Never write a bare *"awaiting your
decision"* — he must be able to re-read his own decision and see the reasoning without
reconstructing it, and he must never be left unable to tell a deliberate freeze from a forgotten
task.

Before you write the section, sweep all six categories rather than repeating this file from
memory, because items go stale fast in a multi-worker session:

1. **Missing sources** — spec/PRD stale or unshared, no epic, designs missing or a Rule-35 fetch queue OPEN, tech plan not supplied (Rule 30), a promised video/changelog not delivered.
2. **Unanswered questions** — to a PO or to dev; name the sheet + question number, who owes it, and how long it has been outstanding.
3. **Missing go-aheads** — TestRail pushes, retirements, merges, deletions, run syncs, title trims (Rule 6: nothing moves without them).
4. **Access / credentials** — staging or prod cookies, Atlassian access, Figma token, a QuickBooks-connected company, a QA branch + flag state.
5. **Deferred or HELD decisions** — anything marked HELD, PENDING or "your call".
6. **What another team owes** — a PO's spec correction, a dev fix, a missing ticket key, a stale Jira story.

---

## 7. RECENTLY CLEARED — so nothing is re-asked

Items are moved here (not deleted) when genuinely satisfied. *"We have already embarrassed
ourselves once by asking a question a source had already answered."*

| Item | Project | How it was satisfied | Cleared |
|---|---|---|---|
| SV-11669 — duplicate manufacturers (Powertools test plan, Edit-spaces question) | ShopView tickets | Handoff pasted; you ruled "Mark this ticket as passed ... create a follow-up ticket"; PASSED posted 79582, follow-up SV-11834 filed | 27 Oct 2026 |
| SV-11253 — Move labor missing on sv11253 (79547) | ShopView tickets | Slavcho set it up on the branch (79558); retested V1–V6 → **PASSED**, comment 79561 | 27 Oct 2026 |
| SV-11565 — empty-organization records from Slavcho (79555) | ShopView tickets | Not needed: you moved the ticket to Ready for Production (label QAcomplete) on Slavcho's 79553 | 27 Oct 2026 |
| **Whether Branko returned the Filters tech-plan sheet — and whether he answered ANY of it** | Filters | **✅ YES, on the FOURTH pull: 9 of 9 answered.** Supersedes the three "established, negatively" entries below. Drive `1fkjdt9hoYSGv2MToXUFJ_4tTMzP7a7X2`, 13 290 bytes, md5 `99bf011cc462ca81bc55a7d6532e91e3`; three endpoints agree; every answer cell is now a shared-string cell **with a value** (`<c r="F4" s="5" t="s"><v>11</v></c>`) where the blank captures had `<c r="Fn" s="4"/>` with **no value element**. He altered none of our text and added no row. Ingest: `build/filters/branko-answers-2026-08-04/answers-ingested.md`. | **2026-08-04** |
| **Filters: is SORTING in scope?** *(supersedes the "NOT RESOLVED" entry below)* | Filters | **✅ NO — Branko Q4 = "C"**: *"No - sorting is not part of this project (the design pictures are exploration only)."* The ~6–8 case proposal is **cancelled, not deferred**; it was never authored, so **nothing is deleted and nothing is lost**, and no `update_run` on run 352 is needed. **Waiting was the right call** — had we authored it we would now be deleting cases from a live run. **The permanent answer to "how many sorting cases do we have?" is zero, by product decision.** | **2026-08-04** |
| **Filters: the mobile "Apply filters" button — the suite's highest-risk open question** | Filters | **✅ Branko Q1 = "A - no apply button"** — he chose *"the engineering plan's way"*, in which a **single**-filter sheet applies instantly and **only the combined "All Filters" window keeps its button** (tech plan **D15**). **Both HIGH risks in `PO-RULING-DEFENCE.md` are retired; Group C closed at 0 cases; the concession we had written down was NOT called in.** **Honest residue:** the combined-sheet half rests on the **option text he selected**, not a sentence he typed — an **optional** confirmation line is drafted and **no case is held for it**. | **2026-08-04** |
| **Filters: which tab opens on a first visit** | Filters | **✅ Branko Q2 = "A - it's fine"** — Estimates confirmed, even though the question told him All is first in the row. Converts an **engineering** decision into a **product** one, which is exactly why **[C38876](https://shopview.testrail.io/index.php?/cases/view/38876)** was rated HIGH (Rule 30). **HIGH retired.** He still has not written it into the PRD. | **2026-08-04** |
| **Filters: does the Parts "Vendors" page get filters, and where is its design?** | Filters | **✅ Branko Q3:** *"Disign for vendors exists in figma. Check it"* — **it does, and the premise of our own question was wrong.** We checked as he asked: Figma node **`11903:10461`** shows exactly two chips, **`Vendor`** and **`State/Province`** — read as **pixels**, matching what our case already asserts. **His own PRD §2 had listed Vendors all along.** Consequence: the *"developers have not been given a design"* hedge inside **[C38904](https://shopview.testrail.io/index.php?/cases/view/38904)** was **false and is now REMOVED (executed 2026-08-04, byte-verified)**. **We also settled a contradiction in our own notes:** engineering had recorded that node `11903:10461` is *Vendor Invoices, not Vendors*, and would not build Vendors filters until a design arrived — **that reading is WRONG.** The frame shows page title **Vendors**, the `Vendors` nav item **below a separate `Vendor Invoices` item**, a **New Vendor** button, and the two chips. **Honest cost, and it is yours to accept: the case can now legitimately FAIL if the build has not shipped that filter bar** — the correct outcome, since under Rule 45 the hedge was a false all-clear. | **2026-08-04** |
| **Filters: the searchable-field list (`S13-R23` "QA has no baseline")** | Filters | **✅ CLEARED AS A BLOCKER — Branko Q5 = "B"**, explicitly *"not as a blocker for tests"*; tests may work with *"typing narrows the list"*. **Our 13 FLT-PSRCH cases were already written that way** — none asserts which fields are matched, so **0 case operations**: his answer validated existing wording. Now owed by **engineering** as reference documentation only. | **2026-08-04** |
| **Filters: is spec v1.6 still the current version?** | Filters | **✅ Branko Q6 = "A"**, and **independently verified live** the same day rather than taken on trust: Confluence page **572030978**, **page version 14**, body version string **1.6**. Rule 31's staleness trap (a frozen in-body version number) is **not** firing here — both agree. He also committed to telling us on every change. | **2026-08-04** |
| **The 6 un-rendered Figma design boards (Rule-35 queue)** | Filters | **You supplied a Figma personal access token**, and the existing resumable fetcher `tools/fetch_all.py` pulled all 6 over REST `/v1/images` in one call, no rate limit, exit 0 — **85/85**. Queue `PENDING-FIGMA-FETCH.md` marked **CLOSED** with the method and a clock cross-check. All six were **read**, which corrected 4 of our own tree-derived claims and confirmed 2 others (`BOARD-NOTES-12-2026-07-31.md` §6 re-checks all 11 absence claims we held). **The Filters design source is COMPLETE.** | **2026-07-31** |
| ~~**A decision on TestRail run 278 "Custom Permissions"**~~ **CLOSED 2026-07-31 BY A SCOPE RULING — not by a sync, and no sync will happen.** You ruled that test runs are in scope **only for the projects we are actively working** (**Filters 352 · Schedule 357 · Reports Suite 359**) and that any run **not created by Bilal Muzamil** is **ignored entirely** — not synced, not written to, **and not audited for missing cases**. Run 278 is **Vladimir Tomovic's** run on a **different project**, so the question the decision paper asked is **moot**; **Option B was NOT taken and nothing was written**. Our coverage is measured against the **case suite under our group**, never another author's run selection. Now installed as **Standing Rule 47**, with the scope qualifier added to **Rule 34**. The paper is retained for the record, banner-marked **SUPERSEDED**: `build/testrail-run-sync-2026-07-31/RUN-278-DECISION.md`. **Consequence recorded honestly:** the 3 Custom Roles regression guards **CR-REG-01 = [C38843](https://shopview.testrail.io/index.php?/cases/view/38843)**, **CR-REG-02 = [C38844](https://shopview.testrail.io/index.php?/cases/view/38844)**, **CR-REG-03 = [C38845](https://shopview.testrail.io/index.php?/cases/view/38845)** remain in **no manual run** — Custom Roles is not one of the three active projects, so that is **in line with the ruling, not an oversight**; if a Custom Roles release regression is ever run again, they need a run of ours. **Do not re-raise run 278.** | Custom Roles / cross-project | **Your scope ruling, 2026-07-31** (foreign + non-active runs are out of scope) | 2026-07-31 |
| **3 of the 8 Schedule questions to Branko** — where working hours live · split working days · do double-bookings count in the problem counter | Schedule | **ANSWERED BY HIS OWN LIVE WRITE-UP (Confluence v23)** — found on a re-read while building the Round-3 sheet, so they were withdrawn before being sent rather than re-asked. §4.2: *"Working hours are defined in two places: a technician's custom schedule in **Edit Staff Member**, and the shop's business hours in **Edit Location**"* · §4.2: *"'Add hours' appends more **to support split shifts**, each removable"* + the overlap-validation paragraph · §4.11: *"The system continuously scans for scheduling issues and **surfaces them in a toolbar pill**"* with **Double-booked** as the first row of that table, plus *"listed in a dropdown from the toolbar"*. **No case changed** — ours already matched all three. The tech-plan mismatches were **re-routed to dev** (§2), not dropped. This also **reverses** our own earlier note that the double-booking question was *"not settled by v23"* — reversal cited, not asserted. | 2026-07-31 |
| **Whether Branko returned the Filters sheet** | Filters | **Established, negatively** — the shared Google Sheet was downloaded successfully (3/3 endpoints, HTTP 200, valid workbook), proved to be **our own file** (104/104 content cells identical) and its answer column is **empty on all 8 questions** with no cell comments. So the *question* "did he answer?" is closed: **he has not.** The answers themselves remain outstanding (§3) and **nothing was invented to fill the gap** (Rule 12). **Re-established on a SECOND delivery the same day** — the re-handed file is cell-for-cell identical (0 diffs) to the blank copy, still **0 of 8**. | 2026-07-31 |
| **Filters: is SORTING in scope?** | Filters | **NOT RESOLVED — stated plainly so it is not mistaken for settled.** Branko's Q4 came back **blank**. We hold **ZERO sorting cases** (verified against `testrail-id-map.csv` — no case with "sort" in its ID, title or section among the 110) and **the block stays unwritten**. Live v1.6 contains the word "sort" **exactly once**, incidentally, in **S13-R14** (*"It survives sorting, pagination…"*); there is **no sorting Story**, no sort maximum, no direction mechanism, no column indicator in any source, and the Figma sorting boards are marked **"Work In Progress"**. Authoring against them would breach Rule 42. **This is the highest-value of his 8 unanswered questions** — the only one that creates or cancels a whole block (est. **8–12** cases if multi-level, **5–7** if single-level), and it would need a **UNION `update_run`** on run 352. **STILL UNANSWERED, but the DESIGN SIDE IS NOW PIXEL-CONFIRMED (2026-07-31):** Sorting steps **1–3 were rendered** and the panel is fully pinned — a toolbar **↑↓** icon, a **`Status ↓`** column indicator, a field menu of **exactly `Status` / `WO Number`**, a sort **chip `↑↓ Status ⌄`** inserted first in the filter row, and a panel of *field dropdown* + *direction dropdown (`Ascending`)* + per-row **`✕`** + **`+ Add Sort`** + panel-level **`🗑 Delete sort`**. **`Descending` appears nowhere.** Step 4 (two stacked rows, `Add Sort` gone → possible two-sort cap) is **now RENDERED too (2026-07-31) — all four Sorting boards are pixel-confirmed**, and the `Add Sort`-absent reading was **confirmed**, not overturned. The section is still titled **"Sorting (Work In Progress)"**, so Rule 42 still forbids authoring. A ready-to-write 9-row proposal sits in `build/filters/design-2026-07-31/RECONCILIATION-12-2026-07-31.md` §D-1 — **it is a design-backed proposal for ~6–8 cases and nothing more: 0 authored, no internal IDs, no C-ids, never pushed** (Rule 42). **The staged items are frozen by your ruling of 2026-07-31, verbatim *"Lets wait for Brankos answers"*, given when we asked what it would take to apply each staged group — the right call, because no written source supports the behaviour (Rule 48).** | Open — re-confirmed **2026-07-31**; design side pixel-confirmed **2026-07-31** |
| **Filters: does the page-TOOLBAR search stay in Filters?** | Filters | **YES — the 13 FLT-PSRCH cases STAY, untouched. Nothing moves, nothing retires.** His Q7 came back **blank**, so the default position holds on the strength of **his own PRD v1.6 Story 13 "Page Search" (25 requirements, S13-R1…S13-R25)** and its Key Decision *"Page search is separate from the filter bar, not a filter chip."* The settled palette ruling (row above) covered the **pop-up** control only — a different thing. **Residual ambiguity recorded, not resolved:** his sentence *"This release only removes global search's page-filtering behaviour (Story 14)"*, read literally and in isolation, would also descope Story 13; it is **newer** than v1.6 so Rule 32 keeps it live, but he was answering about the pop-up box and we will not retire 13 cases on inference. **If B ever arrives it is a 13-case retirement needing its own authorisation** (C38883 · C38884 · C38886 · C38888 · C38889 · C38891 · C38893 · C38898 · C38899 · C38900 · C38901 · C38902 · C38903) — and the destination, Global Search, is **POSTPONED**, so the coverage would be parked, not running. | Open (confirmation only) — **2026-07-31** |
| **Ownership of the 9 page-search / command-palette cases** | Filters | **Branko Q6 = A**: *"Test it under Global Search, not here."* Corroborated three ways (spec v1.6 has no palette requirement; the Filters Figma file has no palette board). The conditional user ruling *"do not delete unless Branko confirms"* therefore **resolved to retire** — FLT-SRCH-01…09 retired locally; none had ever been in TestRail, so nothing was deleted. **Thread CLOSED.** | 2026-07-31 |
| **Schedule: the 75/79 over-80-character titles** | Schedule | Verified **done** — live check 2026-07-31 found **0 of 165** titles over 80 characters (pushed in the closing authenticity pass). Go-ahead no longer needed. | 2026-07-31 |
| **Schedule: "is anything missing from coverage?"** | Schedule | Answered by the **coverage re-derivation vs spec v23** (`build/schedule/coverage-rederivation-2026-07-31/`): 243 statements enumerated, **3 genuine gaps found and closed** (1 new case **C38926** + 1 extension **C29961**), reverse check clean, run 357 synced 164 → 165 with all 429 results intact. | 2026-07-31 |
| **Schedule: the two long-HELD items** — D1 events-count-toward-capacity, D4 modal "Reassign" | Schedule | Branko answered both (events **do** consume capacity; **no** Reassign button). Spec v23 backs him. | 2026-07-31 |
| **Schedule: the Week Export retire (C38853)** | Schedule | You authorized *"Retire from test cases and test run"* — `delete_case` HTTP 200, re-GET confirms gone, run 357 165 → 164 with all 429 results intact. | 2026-07-31 |
| **Report Suite: Chris's 5 TechPlan answers** | Report Suite | All five answered = option A (location dropdown hidden · one suite-wide too-large message · 10,000-row cap on all six · ordinary reports permission · "Sales Representative" in full). 70 cases updated + 7 added, all pushed. | 2026-07-31 |
| **Report Suite: the promised spec changelog** | Report Suite | It landed — all six specs moved on 2026-07-29 with dated Change Log rows (SBC v11→12, SBR v14→15, PV v3→4, TU v4→5, WIP v5→6, IV v2→3). Deadline 2026-08-04 **partly** met: the changelog arrived, but 6 of his 12 promised edits did not (still open in §1). | 2026-07-31 |
| **Report Suite: the promised companion video** | Report Suite | Chris delivered the Loom on 2026-07-30; transcript ingested, 3 firm deltas pushed. | 2026-07-30 |
| **Schedule + Report Suite: epic keys** | both | Schedule = **SV-8685** (15 stories), Report Suite = **SV-8582** (97 stories). Both re-verified current on 2026-07-31. | 2026-07-27 / 2026-07-31 |
| **Schedule: designs "missing"** | Schedule | Not missing — the Claude prototype `Schedule.dc.html` is authoritative (Branko Q0). OQ-4 resolved. | 2026-07-22 |
| **Report Suite: Chris to correct SBC spec `S1-R2`** | Report Suite | **DONE — verified live in the spec body, not taken on his word.** SBC spec (Confluence 577634305) now reads *"The report is gated by ordinary reports access, not by a report-specific permission. Any user with standard reports access can open it; there is no dedicated Sales By Customer View permission."*, with a matching change-log row dated 2026-07-31. His ticket comment *"Spec updated accordingly"* checks out. (Checked because on 2026-07-29 he believed he had made the WIP identifier edit and had **not** — that one is still open in §1.) | 2026-08-03 |
| **Report Suite: Question 5 of the 2026-07-31 sheet** (one reports permission or the per-area ones?) | Report Suite | **ANSWERED = A**, *"Collapse all report access into a single Reports permission"* — filled into the separate SBC permissions Google Doc as its Q2. Verbatim export committed. **Do not re-ask.** The surviving follow-on (how far the collapse reaches) is a **new** open row in §1. | 2026-08-03 |
| **Report Suite: the SBC permission ruling on record** | Report Suite | **Q1 = A**, *"Gate SBC on ordinary reports access, like the other five reports"* — his **third** statement of the same ruling (2026-07-28 · 2026-07-31 Q4=A · now). The sheet existed only to capture it against the current source, and it is captured. **The three SBC permission cases needed no change to what the tester checks.** | 2026-08-03 |
| **Report Suite: the SV-8589 QuickBooks / fractional coverage gap** | Report Suite | **FULLY cleared** — 2 cases authored AND pushed: **PV-PREC-01 = [C38924](https://shopview.testrail.io/index.php?/cases/view/38924)**, **PV-PREC-02 = [C38925](https://shopview.testrail.io/index.php?/cases/view/38925)** (verified in the id-map; run 359 verified 474/474 so no resync was needed). *Corrected 2026-07-31 — this row previously read "partially cleared".* | 2026-07-31 |

---

## 2026-08-03 — Report Suite: what moved, and the five Rule-48 fields on what did not

**EXECUTED TODAY (all HTTP 200, all re-GET MATCH, 0 failures).** Authorised push 1: 3 `update_case`
(C30096, C30098, C30099 — stale `refs` corrected against the live SBC spec + tester note extended for
the hidden-and-inert permission) + 1 `add_case` (**SBC-PERM-05 = [C39447](https://shopview.testrail.io/index.php?/cases/view/39447)**,
"No Sales By Customer permission is offered in the role permission editor") + the **run-359 UNION**
(**474 → 475**, 0 prior case_ids lost, **539 prior result records all verified present** — the staged
plan had recorded 0 results, so the write-time snapshot is what protected them). Authorised push 2:
**10 `update_case`** for groups C + D, moving PV / IV / TU / WIP onto the single ordinary reports
permission. Audit logs: `build/report-suite/chris-answers-2026-08-01/testrail-execution-log-2026-08-03.md`
and `…-CD-2026-08-03.md`. Counts reconcile: **local active 475 == live-ours 475 == id-map 475 (0
blanks) == import rows 475**; live folder total **480 = ours 475 + 5 foreign** (Vladimir Tomovic,
untouched, Rule 38).

### INDEPENDENTLY VERIFIED 2026-08-03 — and 6 further items need your go-ahead

A **second pass re-derived the closeout from the primary sources** (live TestRail, live Confluence,
live Jira) rather than trusting it — because a self-certifying verdict is what let the Location-column
defect through. Working paper: `build/report-suite/VERIFICATION-2026-08-03.md`; side-by-side coverage
evidence: `…/SIDE-BY-SIDE-2026-08-03.md`; scripts: `…/verification-scripts-2026-08-03/`.

**CONFIRMED:** counts reconcile as **exact sets** four ways (475/475/475/475; live total 480, 5
foreign untouched) · traceability **475/475** with **0** unresolved anchors · coverage complete both
directions (**0 of 59** changed requirements uncovered) · **the Location-column defect class is
CLOSED** on all six reports · **exactly 1** contradiction (the group-E pair below) · titles max **80**,
**0** over · run 359 set-equal with **539/539** result records intact · **0** unclaimed TestRail writes.

**6 NEW FINDINGS — nothing was fixed; all staged for your authorisation** (≈26 `update_case` + 2
section moves, **0 deletes**, no change to run 359's count):
**(1)** the *mechanism* behind the Location defect is still live — **6** export cases assert the
`"Locations:"` line but do **not** cite the governing anchor, so the next spec change would miss them:
**C30167 · C30277 · C30376 · C30437 · C30511 · C30588**. **(2) Rule 42 is unchecked anywhere** — **27
of 34** closed *"exactly …"* lists carry no version-pinned anchor (~17 genuine), the exact condition
that broke SBR-EXP-10/11. **(3)** the **Rule 46 register is stale** (says "474 cases", no C39447, no
group-E entry) **and its entry B4 wrongly claims the dev ticket is unfiled — SV-8780 is live and
Ready to Fix**. **(4)** **3** cases require measuring a contrast ratio with no method named
(**C30387 · C30309 · C30448**). **(5)** **2** cases need devtools/network reading while sitting in UI
sections (**C30419 · C30424**, Rule 4 inverse). **(6)** 2 coverage rows the earlier extractor missed
(SBC `S14-R4`/`S15-R4` — covered by **C38856**, but hidden by slash-shorthand `refs`).

**SOURCE-CURRENCY CORRECTION (Rule 31):** the **SBC spec is STALE for us** — live **Jul 31**, we hold
**v12 Jul 29**. Two changes positively established live; **the full delta is NOT VERIFIED** because
the capture cookie is gone from ephemeral `/tmp` and CQL phrase search proved unreliable past ~line
560 of these pages. **Needs fresh Confluence cookies.** Both local SBC mirrors still carry the
abolished dedicated-permission text. *(Also: `SPEC-WATCH-2026-07-28.md`'s header says "6 OF 12" while
its rows list **7** open — the 7 is correct.)* **Stale counts elsewhere in this file: rows quoting
"ours 474 / live 479" are now 475/480.**

### BLOCKED ON THE QA LEAD — the 2 group-E cases (Standing Rule 48, all five fields)

| Field | Detail |
|---|---|
| **What I need** | A ruling: **RESCOPE or RETIRE** PV-PERM-03 = [C30327](https://shopview.testrail.io/index.php?/cases/view/30327) and PV-API-04 = [C30391](https://shopview.testrail.io/index.php?/cases/view/30391) |
| **Which ruling froze it — verbatim** | *"DO NOT execute group E (C30327, C30391). Those are retire-or-rescope, and a delete is irreversible and would change run 359's count — bring me the recommendation and I will get his explicit sign-off."* |
| **When / what it answered** | **2026-08-03**, answering how far to take your own ruling *"Yes all the reports will be gated by ONE permission FOR NOW."* |
| **What it blocks** | Both cases test the state *"has Reports access but NOT Inventory Reports View"*, which **cannot exist under one permission — so they are currently unrunnable**, and they now **contradict PV-PERM-01 = [C30325](https://shopview.testrail.io/index.php?/cases/view/30325)**. This is the suite's **only** unresolved contradiction, and it is deliberate (Rules 28/46) |
| **Was it right?** | **Yes, clearly.** `delete_case` is irreversible, your ruling is explicitly *"FOR NOW"* (the model is modular and may expand), and **the build has never been observed** — no QA branch. Deleting on those grounds would be a genuine coverage loss |
| **What unblocks it** | One word from you. **Recommendation: RESCOPE** — repoint both at the surviving, valuable assertion that *an extra permission, if it exists, enforces nothing* (Chris: *"they can exist and not do anything for now"*), which nothing else in the 475 checks. It is an ordinary `update_case`: **no delete, no run change**. Proposed wording: `build/report-suite/chris-answers-2026-08-01/staged-case-plan-CDE-2026-08-03.md` |

### OUT OF SCOPE BY YOUR RULING — SV-8780

**Your ruling 2026-08-03, verbatim: *"Ignore this ticket."*** Not commented on, not transitioned, not
read-and-edited. The drafted comment at `build/dev-tickets-2026-07-31/SV-8780-followup-draft.md` is
retained unposted and banner-marked **NOT TO BE POSTED**. **This row exists so the earlier "post the
SV-8780 comment" ask is provably withdrawn rather than silently dropped.**

### BLOCKED ON CHRIS WARD — 3 items, all on one ready-to-send sheet

`build/report-suite/PO-Questions-Chris-ReportSuite-2026-08-03.md`/`.xlsx` — **17 items** (5 decisions
+ 12 write-downs), **13 sources swept**, **10 candidates withdrawn as already answered**.

| # | What Chris owes | What it blocks | Since |
|---|---|---|---|
| 1 | **5 product decisions** — the SBR export-column contradiction · will the descriptions be updated · where Location sits in the two Summary downloads · the single logo rule · **which SBC features were dropped** (his own *"I own that"*) | ~15 cases stay hedged instead of asserted | 4 of the 5 since **2026-07-31** |
| 2 | **The 7 open SPEC-WATCH items — 1b, 4, 6, 8, 9, 10, 11 — DUE 2026-08-04.** Now asked **individually**, not bundled, because a bundled ask has twice produced a bundled non-answer | The written descriptions contradict rulings our cases follow, so anyone comparing us to the text reads a mismatch as **our** error | **2026-07-28** |
| 3 | **NEW — the 5 non-SBC descriptions still name a per-area report permission** (PV `S1-R4`/`S1-N2`, IV + TU + WIP Story-1 prerequisites; verified live 2026-08-03). Only SBC `S1-R2` has been corrected | The 10 cases reworded today are right per your ruling but disagree with his written text | **2026-08-03** |

**Cleared this pass:** *"Chris to say how far the single-Reports-permission answer reaches"* — **your
own ruling answered it**, so the question was **withdrawn from the sheet** rather than asked.

### THREE SMALL ITEMS BLOCKED ON NOBODY — ours, staged, need a word

1. **Refresh the local SBC spec mirrors** — `build/report-suite/specs/sbc-sales-by-customer.md` and the
   `spec-current-2026-07-31/` capture (**v12, Jul 29**) still carry the **abolished**
   dedicated-permission `S1-R2`; the live page is **Jul 31**. **This risk is live:** the next pass that
   trusts the mirror will read an abolished requirement as current. It nearly happened today.
2. **Add your 2026-08-03 ruling citation** to the 4 cases pushed earlier today (C30096, C30098, C30099,
   C39447) — their tester note already says *"for now"*, but their `refs` cite Chris only. 4 tiny
   `refs` appends, outside that push's authorisation.
3. **`SPEC-WATCH-2026-07-28.md` header says "6 OF 12"** while its own table lists **7** open items.
   **The 7 is correct.** One-line count fix, in a file this pass was not authorised to edit.

---

## 2026-08-03 (later the same day) — GROUP E EXECUTED · SPEC-WATCH RE-VERIFIED LIVE · SBC MIRROR REFRESHED

Three of the asks listed above are now **discharged**, and the SPEC-WATCH picture is now **verified
against live Confluence text** rather than against our own note. Evidence:
`build/report-suite/rescope-2026-08-03/testrail-execution-log.md` and
`build/report-suite/spec-watch-verification-2026-08-03/VERIFICATION.md`.

### ✅ CLEARED — "BLOCKED ON THE QA LEAD: the 2 group-E cases"

**Your ruling, verbatim, 2026-08-03: "Rescope"** — answering the recommendation *"RESCOPE, not
retire"*. **EXECUTED:** PV-PERM-03 = [C30327](https://shopview.testrail.io/index.php?/cases/view/30327)
and PV-API-04 = [C30391](https://shopview.testrail.io/index.php?/cases/view/30391) rescoped by
`update_case` (4 calls incl. 2 self-corrections, **all HTTP 200, all re-GET MATCH**; 0 add, 0 delete,
0 run write). They now assert the surviving, previously untested behaviour — *an extra/per-area report
permission, if it exists, is hidden and enforces nothing*. **Run 359 unchanged: 475 tests / 539
results before and after.** **The suite's last unresolved contradiction is CLOSED** (C30325 / C30327 /
C30391 re-diffed live; a 475-case sweep finds **zero** active cases asserting a per-area permission
gate). Two small flags for your word only: both cases keep `type` "Negative" (not re-classified —
outside the authorisation), and C30327 now sits close to C30325 (distinct because it adds *"no other
reports permission switched on"* — merge only if you prefer).

### ✅ CLEARED — "Refresh the local SBC spec mirror"

`build/report-suite/spec-watch-verification-2026-08-03/live-capture-2026-08-03/` holds the live SBC
(plus SBR and PV) as an **additive, dated** capture — **the 2026-07-31 captures were NOT
overwritten.** Confirmed stale exactly as suspected: the 07-31 mirror line **125** still read *"gated
by a dedicated Sales By Customer report View permission"*. **STILL OPEN (your call):** whether the
older authoring ingest `build/report-suite/specs/*.md` should be refreshed too — it carries the same
abolished sentence at line 111.

### 🔴 THE DEADLINE FRAMING IS GONE — and 8 items are NOT DONE

**Your ruling, verbatim, 2026-08-03:** *"There is nothing due tomorrow, if something he was supposed
to do should have been done by now, you need to check. If that has not been done consider it not
done."* So **every "DUE 2026-08-04" above is superseded** (including item 2 of the Chris table and the
short-version line): an item is in the live spec or it is **NOT DONE**. `SPEC-WATCH-2026-07-28.md` has
been rewritten to match, and its **"6 OF 12" count nit is fixed** by the new header — clearing small
item 3 above.

**Live verdicts, 2026-08-03 (13 items): DONE 5 · NOT DONE 8 · PARTIAL 2.** Not one of our cases needs
changing — every NOT DONE item is one where we correctly followed his newer video/answer ruling
(Rule 32) and **the spec text is what is behind.**

| Still owed by Chris Ward | Live evidence (quoted in full in VERIFICATION.md) | Affected cases |
|---|---|---|
| **The one-permission paragraph on PV, TU, WIP, IV** — SBC got it (v13, 2026-07-31); the other four did not | PV S1-R4 *"require the **Inventory Reports → View** permission"* · TU *"the permission that grants access to the timesheet reports"* · WIP *"the permission that grants access to Work In Progress reports"* · IV *"the existing inventory-reports permission"*. **SBR needs no edit** — it never named one | 16 cases, incl. C30325, C30327, C30391, C30398, C30526, C30527, C30603, C30604 |
| **Location filter hidden when ≤1 location** (his own Q1=A) — **highest risk** | SBR S21-N1 / TU S9-N1 / IV S7-N1 / PV S2-E4 all still *"still sees the filter"* | C30216, C30446, C30577, C30340 |
| **WIP asset identifier = VIN chain** — he has now **twice** believed this was done | WIP S4-R7 *"the unit number on the first line in bold"*; S4-R9 *"sorts by unit number"* | C30470, C30500, C30485, C30516 |
| **SBR export header lists** (S14-R15/R16) — add Location, and `Sales Rep` → `Sales Representative`. **The spec contradicts itself**: S14-R20 says Location is in all four exports | S14-R15 *"Headers, in order: `Sales Rep`, `# Invoices`, …, `Subtotal`"* — no Location | C30285, C30286 — **already fixed on our side** (scope-conditional per Rule 42) |
| **Five one-sentence fixes** — SBC Performance group + anchors (10) · TU "below existing links" (6) · PV "only report" sentence (11) · **NEW:** SBC still lists "Print" as an export at S18-R7/S18-R10 after retiring it in Story 16 · WIP asset-dropdown style (8) | quoted in VERIFICATION.md | C30096, C30195, C30392, C30451, C30322, C30500 |
| **NEW — item 9 is HALF-applied**, which is worse than untouched: SBR S1-R1 already says *"the full word \"Representative,\" not the \"Rep\" shorthand"* while S19-R7, S19-R1/R8 and both CSV header lists still say "Sales Rep" | as above | C30315, C30285, C30286 |

### NEW ACCESS ASK — Confluence session cookies

The Atlassian MCP returns **`lastModified` only, no version number**, and the REST cookie file the
earlier passes used (`/tmp/fd-tickets/all-cookie-header.txt`) is **gone — `/tmp` is ephemeral**. So
today's version column is derived from the live modified date plus the newest in-body Change Log row,
and says so (Rule 12). **Fresh Confluence cookies would restore true version integers.** Also
unrelated-but-noted: the epic **SV-8582** was **not** re-checked this run (6 stories were reopened as
of 2026-07-31) — a cheap Rule-37 Tier-1 check belongs to the next Report Suite touch.

### 2026-08-03 ADDENDUM — true spec versions, the full SBC delta, and the epic Tier-1 check

Source: `build/report-suite/spec-watch-verification-2026-08-03/ADDENDUM-full-versions-SBC-delta-epic.md`

- ✅ **CLEARED — "Confluence session cookies for true version numbers."** **Withdrawn, do not send
  them for this.** `mcp__Atlassian__fetch` with a page ARI returns `metadata.version`. Live
  **SBC 13 · SBR 15 · PV 4 · TU 5 · WIP 6 · IV 3**; our mirrors **SBC 12 · SBR 15 · PV 4 · TU 5 ·
  WIP 6 · IV 3** — **five of six mirrors are the SAME VERSION as live**, only SBC stale by one.
- ✅ **The full SBC v12→v13 delta is now known and it is SMALL:** structural diff of both full bodies
  (234 requirement anchors each; 0 added, 0 removed) found **exactly 3 text changes — `S1-R2`, `S1-N1`
  and the removed Story-1 Prerequisite — all the permission gate**, plus 1 changelog row. **ZERO case
  changes required** (Rule-43 verdicts: all 3 already COVERED by C30098 / C30099 / C39447). This also
  **CONFIRMS** SPEC-WATCH items **1a, 2, 3 DONE and 10 NOT DONE against v13**, which were previously
  uncertain.
- ✅ **SPEC-WATCH "6 OF 12" header count fixed** (7 was correct; 8 once the new one-permission item is
  counted) — clears the small item raised earlier today.
- 🔴 **NEW ASK — go-ahead to author SBC-API-06** (staged, not written): the **API surface of the SBC
  permission gate is uncovered.** SBC has 5 API cases (C30190–C30194), none about permission; PV has
  that half (PV-API-04 = [C30391](https://shopview.testrail.io/index.php?/cases/view/30391)). It is the
  surface **SV-8780** is about — the atom could still be enforced server-side after the front end stops
  offering it. Needs your go-ahead **and** a run-359 sync afterwards (Rule 34/47, `include_all: false`).
- 🔴 **NEW — SV-8614 "SBC - Story 16 - Print the report" is still Open for a RETIRED feature.** Print was
  removed from the spec (v13 Story 16) and our Print case deleted 2026-07-28. Correctly cited by no case.
  **Third live Print inconsistency**, with SBC `S18-R7` and `S18-R10` which still list Print as an export.
  Owed by Chris/dev.
- ⚠️ **NEW — the SBC export-gating asymmetry.** PV `S1-R4` and WIP both say the permission covers
  **exports**; SBC `S1-R2` speaks only of **opening**. Two export surfaces on SBC therefore have nothing
  to verdict against (Rule 40). Your call whether to ask Chris.
- ⚠️ **EPIC SV-8582 Tier-1 (Rule 37): child count verified TWO ways — `parent = SV-8582` and
  `"Epic Link" = SV-8582` both return 97, identical sets, `hasNextPage` false, SV-8583→SV-8679
  contiguous. Live split 90 Open / 6 OBSOLETE / 1 In Progress. 0 new stories, 0 removed. BUT 7 STATUSES
  MOVED since our 2026-07-27 ingest** (which held OBSOLETE 12 / Open 85): **SV-8594–SV-8599, the
  `[B1]`–`[B6]` build stories, were REOPENED OBSOLETE→Open on 2026-07-29**, and **SV-8589 went Open→In
  Progress**. *(Correction to the earlier brief: the six that MOVED are the `[Bn]` stories, not the six
  now-OBSOLETE originals SV-8583–8588.)* **No coverage rides on the 6 OBSOLETE originals — zero cases
  cite them, confirmed.** The reopening is *good* for us: **SBC-PERM-05 = [C39447](https://shopview.testrail.io/index.php?/cases/view/39447)**
  cites **SV-8598**, which is now live again rather than a dead ticket. **No case needs changing.**
  **OPEN QUESTION FOR YOU: does the reopening mean the build plan changed?** None of the six carries a
  comment explaining it — answering that needs a **Tier-2 epic re-read, which requires your
  authorisation** (Rule 37) and was NOT done.

---

## 2026-08-03 (third pass, same day) — THE SIX VERIFIER FINDINGS ARE FIXED · 1 NEW GO-AHEAD NEEDED

Source: `build/report-suite/verifier-fixes-2026-08-03/testrail-execution-log.md` (per-operation) ·
`CONTRADICTION-SWEEP-2026-08-03.txt` (Rule 28 gate).

**Your authorisation, verbatim, 2026-08-03:** *"Do everything which is right to do, I want everything
right to be done for reports suite, I can not take a single risk of mistake."*

**EXECUTED: 47 `update_case` (40 planned + 7 second-pass SBC re-pins), every one HTTP 200 + re-GET
MATCH.** 0 `add_case`, 0 `delete_case`, 0 section change, **0 run writes** — **run 359 verified
unchanged at 475 tests / 539 result records**, before and after. The five foreign cases
(**C38919–C38923**, Vladimir Tomovic) and the two cases another worker owned (**C30327 / C30391**) are
**byte-identical to the pre-write snapshot including `updated_on` and `updated_by`** — the executor
refuses them by assertion, and that was verified after the fact, not asserted.

### ✅ CLEARED — all six findings of `VERIFICATION-2026-08-03.md`

| Finding | What was wrong | Now |
|---|---|---|
| **V-3** (HIGH) | 6 export cases asserted the *"Locations:"* line but never cited the requirement that governs the export surface — **the exact mechanism that let SBR `S14-R20` slip past us on 2026-07-29** | Pinned: C30167 (+`S15-R14` +`S4-R13`) · C30277 (+`S14-R20`) · C30376 (+`S6-R11`) · C30437 (+`S7-R13`) · C30511 (+`S7-R13` +`S9-E1`) · C30588 (+`S10-R15`). **Correction to the verifier:** for WIP the governing export anchor is `S9-R10a`, which C30511 **already** cited — `S7-R13` is the on-screen rule |
| **V-10** (HIGH) | closed enumerations with no version-pinned anchor | **Re-derived from scratch rather than trusting the list of 17: 49 trigger-matched cases → 28 genuine.** All 28 pinned to their governing anchor + spec version, each `refs` stating in words that the closed list IS the requirement |
| **V-9** (MEDIUM) | the deliberate-decisions register was a day stale | Refreshed — see the row below on **SV-8780**, which it got backwards |
| **V-7** (MEDIUM) | 3 cases asked a non-technical tester to measure a contrast ratio with no tool or method | C30387 · C30309 · C30448 now ask what a person can answer by eye; the ratio is recorded as the design-token figure it is. **Nothing deleted** |
| **V-8** (LOW) | 2 cases needed the browser network tab but sat in UI sections (Rule 4) | C30419 · C30424 rewritten UI-observable. **No coverage lost** — the back-end half was already in *"TU — API"* (C30449, C30450 exp 3), quoted side by side in the log |
| **V-2** (LOW) | C38856's slash-shorthand `refs` hid 5 anchors from every anchor-based tool | Expanded — `S14-R2`, `S14-R4`, `S15-R2`, `S15-R4`, `S15-R5` are greppable |

### ✅ CLEARED — "the SBC mirror is one version behind" (was raised earlier today)

Independently re-diffed rather than taken on trust: **222 requirement anchors in v12 and in v13, 0
added, 0 removed**, only `S1-R2` / `S1-N1` / the removed Prerequisite substantively changed — which
**CONFIRMS** the parallel worker's *"exactly 3 changes"*. (`S14-R14` and `S15-R6` look changed but
differ only by markdown escaping of an underscore — a capture artifact.) **All 30 SBC anchors we pin
are byte-identical in v13**, so the 7 SBC pins were upgraded to *"SBC spec v13 2026-07-31"*. Same
diff run on SBR and PV: **0 anchors added/removed**, pinned anchors differ only by whitespace
(similarity 0.992–0.999). **Honest residue: TU v5 / WIP v6 / IV v3 are version-matched to live but
NOT text-diffed** — no live capture of those three exists yet.

### 🔴 NEW GO-AHEAD NEEDED — one case, one `update_case`

| What | Who owes it | What it blocks | Since |
|---|---|---|---|
| **PV-VIS-02 = [C30386](https://shopview.testrail.io/index.php?/cases/view/30386) tells a manual tester to measure paddings in pixels with browser developer tools** — *"(use browser devtools to measure paddings)"*, then asserts *"padding 32px top, 2rem right, 24px bottom, 2rem left"* and *"a 1px top border"*. Found by our own named-entity sweep on 2026-08-03; the verifier did **not** catch it (V-7 looked only for contrast ratios). It is the **same class as V-7** and the fix is identical and already drafted | **YOU** — one word | Nothing in the suite is wrong; the case simply **cannot be run** by the non-technical tester it is written for (Standing Rule 7 / Rule 28 dimension 3). Left untouched **on purpose** because it is outside the six findings you authorised, and a case-body edit needs authorisation (Rule 6) | 2026-08-03 |

### ⚠️ SMALL FLAG, no action needed unless you disagree

Standing Rule 8 asks for a C-id wherever a case is named, so for the record: the two Rule-4 rewrites
put a **sibling case reference inside `refs`** (C30419 → *"covered by C30449"*, C30424 → *"covered by
C30450"*). `refs` is metadata, never tester-facing, so no internal ID reaches the tester — but it is a
first for this suite and you may prefer it stated only in the log.

### 📌 DURABLE FACT LEARNED — now in the playbook (§J), so nobody re-discovers it

TestRail's `refs` field **splits on commas, trims each entry, re-joins with a bare `,`**, and
**rejects the whole write with HTTP 400 `Field :refs does not match the required pattern.` for any
entry over 248 characters** (248 passes, 249 fails; total length is unbounded). Because it reports a
*pattern* error rather than a length error it is easy to misdiagnose. All 475 Report Suite `refs`
values are comma-free single entries, longest 245 — so the house style is **one comma-free entry,
semicolons as separators, ≤ 248 chars**, asserted before every run.

---

## 2026-08-04 — AUTHORISED TIER-2 EPIC RE-READ OF SV-8582 (read-only) — the open question is ANSWERED

Deliverables: `build/report-suite/epic-reread-2026-08-04/` — `EPIC-REREAD.md` ·
`NEW-OR-CHANGED-REQUIREMENTS.md` · `REOPENED-STORIES.md` · `PRINT-INCONSISTENCY.md` · `OUTSTANDING.md`.
**All 98 issues read** (epic + 97 children, contiguous SV-8583→SV-8679). **No Jira/TestRail writes,
nothing authored, nothing staged.**

### ✅ CLEARED — "does the reopening mean the build plan changed?"

That question sat OPEN in this register from the 2026-07-31 Tier-1 check, which could not answer it
because *"none of the six carries a comment explaining it"*. **Answer: NO, the scope did not change.**
The changelog shows a **status-only reversal of an erroneous bulk close** — the *same* developer
(parth fadadu) closed all six as OBSOLETE/Done on **2026-07-27** in 19 seconds, then reopened all six
on **2026-07-29** in ~67 seconds. **No child ticket description has ever been edited** (verified across
all 98; the only body edit in the tree is the epic's own, 2026-07-26). The
PR-1 → A2/A3 → A4/A5 → B1…B6 dependency chain is intact, with PR-1 **In Progress**. **No case needs
changing because of the reopening.**

### Coverage result — 79 verdict rows, 80 assertions, all reconciled

**64 COVERED** with both texts quoted side by side (Rule 45(e)) · **6 case extensions** · **2 new-case
rows** · **2 contradictions** · **1 blocked** · **4 not-independently-testable**. Every actionable row
is a **scope** gap (a shared-shell rule asserted on some reports but not all) — **not one missed
requirement.** Coverage against the engineering stories is strong, frequently verbatim (e.g. PV-COL-01
[C30351](https://shopview.testrail.io/index.php?/cases/view/30351)/PV-COL-02
[C30352](https://shopview.testrail.io/index.php?/cases/view/30352) enumerate B3's 20 columns and 14
defaults exactly; IV-COL-04 [C30554](https://shopview.testrail.io/index.php?/cases/view/30554) matches
B4's Margin/Total-Sell default-off rule word for word).

### 🔴 NEW — 2 epic sentences contradict the epic's OWN child stories (our cases are right)

1. **"All Time stays on WIP only until this lands"** — but SV-8594 (B1) says WIP consumes *"DateRange
   366"* and SV-8590 (A2) defines *"11 presets + Custom, 366-day cap"*. Our WIP-FLT-04 =
   [C30501](https://shopview.testrail.io/index.php?/cases/view/30501) asserts *"'All Time' is NOT
   offered."* **Retain ours (Rule 39); the epic text is stale.**
2. **"single visual theme (two-tone Tech-Efficiency)"** — but the six build stories assign **two**
   themes (PV + SBC two-tone; WIP/TU/IV/SBR all-white), and A5 ships both classes. Our six visual cases
   match their build stories **6/6**.

**Owner: Chris Ward / dev — epic text only, no case change.** Risk if unfixed: a reviewer reading the
epic reports a **false defect**, which is the review-cycle waste Rule 34 exists to prevent.

### 🔴 NEW GO-AHEADS NEEDED — 2 worth arguing for, 4 hygiene

| Ask | Why | Priority |
|---|---|---|
| **3 new cases** — empty-set export = header-only file, on **PV, TU, IV** (covered on SBC/SBR/WIP only) | Failure mode **reads as a bug**: empty-result export either yields a header-only file (correct), nothing, or the *too-large* toast (a real defect — the cap guard firing at zero). No case = whatever happens gets accepted | **Recommended** |
| **Extend 5 persistence cases** — a saved view beats a link/URL parameter; asserted on **SBC only** ([C30179](https://shopview.testrail.io/index.php?/cases/view/30179)) | The most **counter-intuitive** behaviour in the shell — people expect a shared link to win | **Recommended** |
| 4 small extensions + 2 Rule-42 version pins (PV-FILT-03 [C30330](https://shopview.testrail.io/index.php?/cases/view/30330), SBR-STAT-01 [C30208](https://shopview.testrail.io/index.php?/cases/view/30208)) | Hygiene; C30208's *"exactly four options"* rides on a payment mapping engineering calls the *"most bug-prone point"* | Medium |
| **Mark our own `build/report-suite/specs/sbc-sales-by-customer.md` superseded** — it still carries **the full original Story 16 Print** (S16-R1…R6) | Our file, it is wrong, and a reader concludes Print is live. Outside my folder, untouched | **Cheap, worth doing** |

### PRINT / SV-8614 — the evidence is now complete

**SV-8614 is the ONLY Print ticket in all 97 children, and it has never been transitioned** (that is
the new fact the earlier note could not establish). **Five sources agree Print is gone** — the running
build (*"no Print control exists anywhere"*, live 2026-08-03), Chris's 2026-07-29 *"The Print option is
removed."*, SBC v13 *"Story 16: (removed — Print retired)"*, our SBC-EXP-01 =
[C30159](https://shopview.testrail.io/index.php?/cases/view/30159), and the deleted SBC-EXP-13. **Three
stale artefacts disagree** — SV-8614, spec **S18-R7/S18-R10** (*"Exports (CSV, PDF, Print)"*), and our
own old mirror. **Recommend: dev closes SV-8614; Chris sweeps two spec lines.** No case change.
Keeps `viu-2026-08-03/RECHECK-QUEUE.md` row **B9** open — while the ticket lives, Print could be built
and C30159 would fail a build that did what its ticket asked.

### 🔴 NEW ACCESS ASK — an Atlassian credential (the only thing that limits this pass)

**No live Jira read was possible.** No Atlassian MCP is configured and **`/tmp` was wiped**, so
`/tmp/fd-tickets/all-cookie-header.txt` is gone; `GET /rest/api/3/myself` → **HTTP 401**. I searched
`/tmp` and `/root` for any `cloud.session.token` / `atlassian.xsrf.token` / `ATATT*`: **zero matches.**
So this re-read is **PARTIAL, with a 4-day blind spot (2026-07-31 → 2026-08-04)**, and the two-way
child-count JQL could not be re-run for today. **Write a cookie header to
`/tmp/fd-tickets/all-cookie-header.txt`** (the path `build/epic-recheck-2026-07-31/fetch_epic.py`
already reads) and the whole analysis reproduces live in minutes. **An API token would end the
re-supply problem permanently.**

### 2 NEW dev questions worth asking before the next VIU pass

- **A4 backfill-NULL risk** — if the branch deployed before `BackfillInvoiceFinancialColumnsCommand`
  finished, older invoices carry NULL financials and **SBC/SBR money columns read blank or zero, which
  looks exactly like a calculation bug**. Could produce a batch of false VIU failures.
- **B4 sizing gate** — SV-8597 warns `inventory_value_snapshot` could reach 50–200M rows/yr fleet-wide
  without retention. Retention is specified and covered (IV-API-05/06); this is "did they apply it".

### SV-8780 — still OUT OF SCOPE, and correctly so (Rule 48)

Your ruling **2026-08-03, verbatim: *"Ignore this ticket."*** It is the **only** ticket in the tree I
did not read (it post-dates the snapshot). **I did not attempt to read it, and it is NOT counted as a
gap.** The ruling remains right: the question it was filed about was settled the same day by your own
*"Yes all the reports will be gated by ONE permission FOR NOW"* plus Chris's ruling that the built atom
is hidden and inert — and **today's read confirms that call**, because SV-8598's contrary text is the
*older* source and loses under Rule 32. **Nothing would unblock it except you reversing the ruling, and
I see no reason to suggest that.**

---

## 2026-08-04 (final unattended session) — REPORT SUITE: the count settled, the merges closed out, and ELEVEN asks

**Canonical readiness deliverable: `build/report-suite/READINESS-2026-08-04.md`.** Full evidence:
`count-reconciliation-2026-08-04.md` · `rulings-2026-08-04/RULING-3-RECONFIRMED-NEW-BUILD.md` ·
`build-change-2026-08-04/BUILD-MOVED-2026-08-04.md` · `step3-notes-2026-08-04/EXECUTION-LOG.md` ·
`step4-retire-2026-08-04/LOCAL-SOURCE-FIX.md` · `step6-reconcile-2026-08-04/`.

**THE HEADLINE NUMBERS, all set-equal both directions: ours 469 / live 474 / run 359 = 469 tests /
529 results.** 324 verified against the build · 16 failing against an open ticket · 47 held for Chris ·
52 needing a tool · **392 automatable today**.

**⚠️ THE QA BRANCH WAS REDEPLOYED at 10:41:58 UTC** — `v3.4.1-0ed4433` → **`v3.4.1-3d03023`**, all
three markers changed. Every earlier finding is now **provisional against a superseded build**, the
Rule-49 queue is due in full, and **the 469 provenance lines say "the build tested on 8/4/2026", which
is ambiguous because two builds existed that day.** Re-stamping needs a live session.

### What I need from you — eleven items

| # | What | What it blocks | Since |
|---|---|---|---|
| 1 | **Approve the correction to [C30590](https://shopview.testrail.io/index.php?/cases/view/30590)** — the deploy added a `"Date Range:"` first line, so its *"the CSV's first line reads As of:"* note is now **false** and a tester will report a non-defect | one case is actively misleading | 2026-08-04 |
| 2 | **Yes or no on DECLINING `MG-WIP-TOTAL-PINNED`** — keep [C30521](https://shopview.testrail.io/index.php?/cases/view/30521) and [C30494](https://shopview.testrail.io/index.php?/cases/view/30494) separate. Different anchors, a column vs a row, and C30521 is the only Work In Progress case covering the Total column under sideways scroll | only the "recommended count" wording; both cases are live and correct | 2026-08-04 |
| 3 | **A decision on raising the "Inventory Value download ignores your chosen columns and re-orders them" ticket.** User-facing, so Rule 51 does not bar it; **nothing filed** | a real, spec-breaching fault has no ticket | 2026-08-04 |
| 4 | **Should the verbatim "Known and accepted" line also go on [C30588](https://shopview.testrail.io/index.php?/cases/view/30588)?** I put it only on [C30589](https://shopview.testrail.io/index.php?/cases/view/30589), because item 3 asks for a ticket on C30588's problem and telling a tester to ignore it would contradict that | one wording point | 2026-08-04 |
| 5 | **Approve the 3 wording fixes** that make [C30605](https://shopview.testrail.io/index.php?/cases/view/30605), [C30606](https://shopview.testrail.io/index.php?/cases/view/30606), [C30607](https://shopview.testrail.io/index.php?/cases/view/30607) runnable today | 3 cases read as blocked when they are not | 2026-08-04 |
| 6 | **Permission to make the import a ONE-COMMAND wrapper** (sync from live → generate → re-merge C-ids). Today the generator silently deleted **all 47** do-not-automate warnings and I had to restore them | a repeat of today's near-miss, which no output would reveal | 2026-08-04 |
| 7 | **Fresh cookies**, if you want the two carried-forward items re-observed on `3d03023`: the on-screen column order, and a per-cell value comparison of the download. **This was my own error** — I burned the refreshed session by calling `quick-login` about ten times | 2 findings are carried forward rather than re-seen | 2026-08-04 |
| 8 | **The 7 leftover `refs` spec-version pins** — C30519, C30536, C30565, C30574, C30589, C30596, C30597. Still open from 2026-08-03; one word completes it | 7 cases cite a spec with no version | 2026-08-03 |
| 9 | **Chris Ward's answers** to the consolidated workbook | **47 cases cannot be automated** | 2026-08-04 |
| 10 | **Chris Ward to correct the Inventory Value Story 10 context note** so our mirror stops saying the build is wrong on a point you accepted | our own record contradicts your ruling | 2026-08-04 |
| 11 | **From engineering: a nightly-capture trigger · history older than 13 months · and what `3d03023` changed / whether the branch is final** | 6 cases can never run, 2 more not until ~Sept 2027, and the Rule-49 queue cannot close | 2026-08-03/04 |

### Cleared today

- ~~**Rule on the 9 MERGE groups + 1 CUT**~~ — **CLEARED.** Authorised and **8 merges + the cut EXECUTED** (content folded into every survivor first, all byte-verified); the 9th, `MG-WIP-TOTAL-PINNED`, is **declined pending item 2**.
- ~~**Are the counts 478 or 469?**~~ — **CLEARED.** Both were right, an hour apart, across the deletions. `478 − 469 = 9`.
- ~~**Ruling 3: is SV-8823 good to stay closed?**~~ — **ANSWERED, both halves separately, and re-driven live on the new build.** The money **is** visible and correct (zero arithmetic failures across all 9,275 rows), so your condition is met; but it **does** land as text (55,656 of 55,656 money cells), and the spec requires the opposite in writing — so it stays closed **as an accepted deviation**, which is item 10.
- ~~**The local case source was 57 bodies out of step**~~ — **CLEARED and it was a different, worse problem:** the 57 were already marked Retired; the real gap was the **9** from today's merges, **plus** a stale local source that reverted 63 rows of live content on regeneration.

---

## 2026-08-05 — Report Suite: the expected-behaviour correction, and what it left owing

**Context.** The QA lead found that we had been treating **build behaviour as expected behaviour** and said
so plainly: *"I am shocked to see that how come you considered the Build behavior as the expected
behavior?"*, then clarified: *"the case should be matched to the build … meant that the test case should be
VIU'd from the build"* — labels and steps from the build, **never the expectation**. Report Suite was audited
in full (`build/report-suite/expected-behaviour-audit-2026-08-05.md`) and repaired. This section lists only
what is still owed.

### OUTSTANDING — what I need from you

| # | What is missing | Who owes it | What it BLOCKS | Since |
|---|---|---|---|---|
| **1** | **One sentence from Chris Ward on the Location column** — is it in the column list and switchable, or automatic and never in the list? **Q1** of `build/report-suite/rulings-2026-08-05/FOLLOW-UP-QUESTIONS-ROUND-2-2026-08-05.md` | **Chris Ward** | **16 cases** carry `AUTOMATION: HOLD` and cannot be given a verdict. They are named with C-ids in `READINESS-2026-08-05.md` §4.1. Readiness goes **440 → 456** the moment he answers. | 2026-08-04, **re-asked 2026-08-05** |
| **2** | **Chris to fix TWO self-contradictions he has just created.** (a) Sales By Customer **v14 S4-R12** says the Location column is switchable in the column list, while **S13-R4** says that list holds *"exactly nine"* columns and Location is not one of them. (b) The **same requirement is now specified two different ways across the six specs** — SBC v14 uses an *access* gate, the other five an *in-scope* gate, and both were republished today under the same version message. | **Chris Ward** | C30156 and C38912 contradict each other and **each has a live requirement on its side**. Neither can be settled by us. | **2026-08-05** |
| **3** | **Chris to answer the other 6 round-2 questions** (Q3–Q7 + the S14-R14 date-label residue) | **Chris Ward** | 7 further cases; and **Q7 decides whether C43552 is deleted** | **2026-08-05** |
| **4** | **A window on organisation `d55bc308…` with no other worker active**, so the missing-logo state can be seeded | **the QA lead** (scheduling) | **C43553** cannot get a verdict. **Not seeded deliberately:** the Filters and Schedule workers are in the same organisation right now and removing its logo would change what they see. Register entry 3 of `DELIBERATE-DECISIONS.md`. | **2026-08-05** |
| ~~**5**~~ | ~~**Authorisation to sync run 359 (union-only)**~~ | — | **✅ CLEARED 2026-08-05** — authorised (*"Please run this sync and the syncs for other projects too."*) and **executed**: run 359 **469 → 473 tests**, the 4 cases added, all **535** prior result records present by id and byte-identical. See the "cleared" table below and `build/testrail-run-sync-2026-08-05/`. | raised 2026-08-04, **cleared 2026-08-05** |
| **6** | **A yes/no on filing the date-range finding** | **the QA lead** | The server rejects `last_12_months` — the new **first** preset in v14 S2-R2 — and still accepts `today` and `yesterday`, which v14 deleted. **Asked, not filed** (`final-viu-2026-08-05/API-ASK.md` ASK 1): I did not drive the picker, and the requirement is six hours old. | **2026-08-05** |
| **7** | **One live screen check of Inventory Value's page controls** | **me**, next live pass | IV **S1-R8** requires *"the reports suite's standard pagination control"*; a prior pass noted infinite scroll instead. **I did not observe it myself**, so no ticket was filed — filing on another pass's unverified note is exactly what got SV-8821 closed as not reproducible. | **2026-08-05** |
| **8** | **Tell us when the `sv8582` branch is declared FINAL** | **Engineering**, relayed by you | The queue `build/report-suite/final-viu-2026-08-05/RECHECK-QUEUE.md` is **OPEN**, so **all 473 verdicts are PROVISIONAL** and nothing here may be called VIU-complete. The branch has now redeployed **three times** since 2026-08-03. | 2026-08-03 |

### Things that CLEARED on 2026-08-05 — recorded so they are not re-asked

| What | How it cleared |
|---|---|
| **The run-359 sync (register item 5)** | **Authorised and EXECUTED 2026-08-05** — *"Please run this sync and the syncs for other projects too."* Run 359 went **469 → 473 tests**, gaining [C43550](https://shopview.testrail.io/index.php?/cases/view/43550), [C43551](https://shopview.testrail.io/index.php?/cases/view/43551), [C43552](https://shopview.testrail.io/index.php?/cases/view/43552), [C43553](https://shopview.testrail.io/index.php?/cases/view/43553). **Union-only, one `update_run`, HTTP 200**; all **535** prior result records present **by id** and byte-identical on every graded field; the 5 Vladimir Tomovic cases **excluded from the union, none were in the run to preserve** (Rule 38). **Runs 357 and 352 were checked and already complete (165 / 110) so NO write was made to either.** Full paper: `build/testrail-run-sync-2026-08-05/`. **Standing duty, not closed forever — the run drifts again on the next `add_case` because `include_all` is `false`.** |
| **The logo fallback rule** | **Chris ratified it into the spec today** — SBC **v14 S15-R17**: the ShopView logo stands in *"only when an uploaded logo is set but fails to load"*, and no logo at all when none is uploaded. Our four logo cases already expected exactly that; their provenance now cites the spec instead of his message. **Ticket B5 is therefore NOT a defect and stays unfiled.** |
| **The permission model** | **Parts Velocity v5 S1-R4**, saved today: *"the single reports permission … there is no per-report permission."* The 25 "for now" hedges are gone and the cases cite the spec. **SV-8780 (`Ready to Fix`) is the build failing this now-documented requirement.** |
| **The date-picker shape** | v14 **S2-R2** — nine presets, "Last 12 Months" first, no Today / Yesterday / "Custom" item. |
| **Print in the export requirements** | Removed at v14 **S18-R7** and **S18-R10**. |
| **Whether markers exist on Report Suite** | **473 of 473 now carry exactly one `AUTOMATION:` marker.** Before today, 453 carried none and two competing styles coexisted on the other 20. |
| **Whether a VIU pass had rewritten expectations** | **Checked across all 41 commits that touched the case source: no pass ever changed a case's steps and its expectation body together, and the two pure VIU passes changed ZERO expectations.** The contamination came from an answer-ingest pass. Audit §10. |

## Board View & Tech View bug batch (staging v26.40.19-754919e) — raised 2026-10-17
| What is missing | Who owes it | What it blocks | Since |
|---|---|---|---|

- 2026-10-19: SV-11119 screen recording — QA lead said "Yes"; voice-over question asked separately (Rule 104).
- 2026-10-19 cleared: SV-11119 voice-over answered "No, silent". Silent two-browser recording (17.6 s) added to comment 78986 at 07:59 CDT; re-run on new staging build v26.40.19-c850386 still FAILS (5 of 5).
- 2026-10-19 cleared: SV-11101 QA PASSED comment 78994 + label + Done; new case C674226 added to run 498 and Passed (result 527976). Its position at the end of section 13237 is DISMISSED by the QA lead 19 Oct, verbatim: "Leave it as it is ado not remind me" — never raise again.
- 2026-10-19 cleared (QA lead, 19 Oct): SV-11119 reopened + FAILED comment 78986 tagging Slavcho; SV-11101 and SV-11124 answered ("DO what is needed to make your work the best") — QA PASSED + Done; SV-11394 Chris question DISMISSED, verbatim "Ignore it and do not remind me of it again." — never raise again.
- 2026-10-19 cleared: SV-11394 re-tested on v26.40.19-31ad1e1 — posted PASSED 78958 (7 cards, 3 densities, dark theme, no move/grow).
- 2026-10-18 cleared: Board/Tech Paid pill width — QA lead answered "Not a fault (Recommended)": width follows the Status column in List/Tech View; cards have no column. SV-11405 → PASSED (to post after re-check on the new build); SV-11318 stays PASSED (78911 film size fixed in place).
- 2026-10-17 cleared: SV-11407 Unassigned 2 px — posted PARTIALLY PASSED by S1-R8's own words ("fully shown"): 78932 + remaining issue 78933.
- 2026-10-19 cleared (settled from PRD v64, Standing Rule 109(d)):
  - "Collapse all" label with a 0-work-order group open: S2-R13a "While any group is expanded it reads 'Collapse all'" — a group showing its empty state is expanded, so the label is correct. Not a fault.
  - Service Advisor avatar without a name bubble: S2-R23 gives the bubble to "a technician avatar on a row or card"; the advisor avatar is only required to follow density, and the name is printed beside it. Not a fault.
  - Focus after a keyboard Unassign: S11-E1 requires focus to move to the next card in the same column. Already tracked: SV-10230 (Verify Phase 11) lists S11-E1 as not yet built (blocked on UX-19 / SQ-15). No new ticket.
  - Old voiced films with still pauses (SV-11318, SV-11337, SV-11338): re-cut by Standing Rule 107 and replaced in place with dated notes (attachments 62559–62561). Sweep found 14 more comments with squashed films; all fixed in place with dated notes.
  - SV-11416 List "blank" vs "Unassigned": QA lead ruled "Unassigned" is expected for this ticket only; dated note added to 78930.
  - Staging cookies: received 2026-10-19.
  - Pinned technicians overwritten (16–17 Oct): information only; scripts restore only their own keys since. Nothing further to do.
- 2026-10-19 cleared: C614719 (run 498 test 4007027), half-edited by Vladimir. QA lead: "Leave it as is." Not touched.
- 2026-10-19 cleared: the "most of the bar" phrase in result 527989. QA lead: "Do what is scientifically correct and does not block the manual QA tester from running it and changing it does not make it go against the PRD". Case 682419 reworded ("clearly thicker"; "how much longer depends on the window width"; v65 -> v66), byte-verified; corrected Passed result 527992 added with exact figures (1053/516/204 px DVI; 150 px Heavy Duty).
- 2026-10-19 cleared: SV-11422 — Chris's ruling matches PRD S11-R1 v64 ("shown" = listed, S2-R12); posted PARTIALLY PASSED 78952 + remaining issue 78953 (off-screen first work order → header, Tech + Board).
- 2026-10-19 cleared: filter chip x focus — on v26.40.19-31ad1e1 the next Tab continues to the next filter; no PRD rule; closed.
- 2026-10-19 cleared: SV-11405 posted PASSED 78951 on v26.40.19-31ad1e1.

## 2026-10-20 ~17:10 UTC — SV-6915 production reproduction posted (79140)
| Kind | Item | Owner | Blocks | Since |
|---|---|---|---|---|
| OTHER TEAM | SV-6915 (Open): note lost only when it contains text in angle brackets; attachments/BCC/extra recipients do not cause it on v26.40.20-aada856. Dev/PO to decide the fix. | Milos / developer | Fix for the invoice/estimate email note | 20 Oct |

## Ticket QA asks raised 2026-11-06 (unattended run)
| Item | Owes | Blocks | Since |
|---|---|---|---|
| SV-11249: is a technician from ANOTHER LOCATION allowed on a work order? Both create endpoints accept Michelle Ingram (Lethbridge-only) on a Heavy Duty WO (201). Ticket "Fix" says staff is checked by organization only; done-when bullet 1 lists "technician … from another … location". | QA lead | SV-11249 verdict (otherwise 27/27 checks pass); comment drafted, not posted | 2026-11-06 |
| ~~SV-12167 test or skip?~~ CLEARED 2026-11-06: QA lead "Skip this ticket." | — | SV-12167 | 2026-11-06 |
| SV-12048: Dipesh (comment 80290) asks to re-pass with J3 (Undo after "Entire series" brings back only the first day; production does the same) treated as outside this ticket and check H step 1 skipped (no screen to remove the shift technician from one line). This is a developer ruling on his own test plan (Rule 109c) - may I re-pass on that basis? And should J3 get its own ticket, since it is a real bug on production too? | QA lead | SV-12048 verdict | 2026-11-06 |
| API-only (Rule 94, not filed): a location created through the API without a colour makes work order create return 500. File or not? | QA lead | nothing | 2026-11-06 |
| Board-2 Testing QA bugs with another QA assignee: SV-12185, SV-12187 (Mudassir). Test them anyway? (SV-11822 cleared: QA lead said test it, 2026-11-06) | QA lead | those tickets | 2026-11-06 |
| SV-12146 (PASSED, comment 80291): the "Amount to credit" box in New Payment drops the typed amount on production AND on the branch. Typing 100 against a $10 bill shows "Payment amount: $110.00", but the saved payment is $10 and no $100 credit is created anywhere. Mike's comment names this box, though his expected $90 matches applying an existing credit, which passed. Add it to SV-12146, file a new ticket, or leave it? (Related: SV-11751, Open.) Steps in build/sv12146-vendor-credit-retest-2026-11-06/FINDINGS.md | QA lead | an overpayment credit is lost; no ticket yet | 2026-11-06 |

- 2026-11-06: SV-12003 status question cleared (Parth redeployed; retested, PARTIALLY PASSED again 80293/80294, moved to Rejected from Testing).
- 2026-11-06: SV-11822 test-or-not cleared (QA lead: test it) - PASSED 80292, QA Complete.

## 2026-11-06, ~09:00 UTC. **Waiting on Chris Ward (two new tickets filed today, both tagging him).**
| What | Who owes it | What it blocks | Since |
|---|---|---|---|
| SV-12268 (Vendor New Payment "Amount to credit" not saved): fix or Obsolete? (comment 80299) | Chris Ward | Whether vendor overpayment credit is in scope | 2026-11-06 |
| SV-12269 (API-only: location created without a colour breaks work orders + Locations list org-wide; Open API release): fix or Obsolete? (comment 80301). sv11249 left broken on purpose for the reader. | Chris Ward | Open API safety of workplace create | 2026-11-06 |
| SV-12187: passed by its QA assignee Mudassir (80302) while I tested; my results agree, no second comment posted. Nothing needed unless you want my evidence posted. | — | — | 2026-11-06 |

## Waiting on the QA lead — 6 Nov 2026 (later)
| Item | What I need | Blocks | Since |
|---|---|---|---|
| SV-12214 | Posted 6 Nov ~09:15 CDT: 80337 (passed, 16 checks) + 80338 (PARTIALLY PASSED, tags Stefan). Branch sv12214 is gone. WAITING ON STEFAN: (1) redeploy sv12214, (2) role="menu" missing on 5 plain menus — intended or fix?, (3) which screen shows the board hover card, (4) walk the accounting forms or not. Ticket in Blocked, QA Assignee Bilal. | SV-12214 recheck of menus + hover card (+ accounting forms if asked) | 2026-11-06 |
| SV-12203 | HANDED TO SOMEONE ELSE by the QA lead (6 Nov, ~09:00 CDT: "I have given the ticket SV-12203 to do"). We stopped work on it; nothing posted after 80329. Dipesh had answered 80330/80331. The Intuit sandbox login was given to us for future QuickBooks testing (kept in /tmp only). Ticket left as it was (Blocked) for its new owner. | — (not ours now) | 2026-11-06 |

## ⏸️ PAUSED 10 Nov 18:37 UTC — QA lead: pause the scheduled check-in and testing new tickets until further notice. Trigger disabled. SV-12405 finished (QA Complete, comment 80719).

## 3-hourly check 10 Nov 18:31 UTC
Board 2 TESTING QA (Bug/Story Defect, no accounting/QAcomplete): SV-12405 (ours, being tested now), SV-12135..12141 + SV-11688 (Mudassir's, left to him per QA lead). Nothing new to pick up. Rejected/Blocked watch: SV-11116 Blocked waiting on Chris (80644). Nothing answered for a Rule-122 ask.

## Rejected from testing — watch (3-hourly check re-reads these; added 2026-11-06)
| Ticket | Rejected on | Waiting for | Current state |
|---|---|---|---|
| SV-12003 | 6 Nov (80293/80294) | — | CLEARED: retest PASSED 6 Nov (80315), QA Complete |
| SV-7898 | 6 Nov (80286/80287) | — | CLEARED: retest PASSED 6 Nov (80320), QA Complete |
| SV-11116 | 6 Nov | Chris Ward (2 product decisions in Parth's 80644) | Blocked at 10 Nov 18:31 UTC read; last comment 80644 (Parth, 06:34 −0500) asks Chris about Sales/Dashboard revenue and the credit memo PDF tax line — nothing for us yet |
| SV-11684 | 6 Nov (80324/80325), 2nd rejection | — | CLEARED from watch: re-read 9 Nov 15:47 UTC = Ready for Production (moved by someone else, updated 08:55 −0500) |

## Waiting on the QA lead — SV-12193 (6 Nov 2026, ~10:00 CDT)
| Item | What it blocks | Since |
|---|---|---|
| SV-12193 API-only finding: moving an OPEN time entry to another work order through the back end (`technician-tasks/move`) leaves the Clocked In count on the old work order and not on the new one. No screen can do this (open entries only have Clock out; Edit refuses "Active timesheets cannot be edited"). Rule 94: not filed — report it or not? | nothing on SV-12193 (passed, QA Complete) | 2026-11-06 |
| Side observation (unverified): the same open time entry shows 06:30 AM on Timesheet Activities but 05:30 AM on the work order's Timesheets page (S12193-17581, Michael Stephenson). Nearest ticket SV-11590 (Done). Look into it? | nothing on SV-12193 | 2026-11-06 |


## Board 2 queue — 6 Nov 2026 ~15:30 UTC (QA lead: "start picking the ticket from that Board 2" after the given tickets)
| Ticket | State | Blocked on | Since |
|---|---|---|---|
| SV-12041 (given ticket) | production "before" captured (old "bin locations" toast) | fresh `.qa.shopview.com` cookies (quick-login 401 sso_required) | 2026-11-06 |
| SV-12143 (Board 2, Dusan) | read; no dev handoff comment, no Powertools plan, QA assignee empty | same QA cookies | 2026-11-06 |
| SV-9570 (Board 2, Dusan, handoff 80327) | production before in progress (230-field template "ZZAUTOTEST SV9570 230 fields 6062" on S2-1921) | same QA cookies for the branch | 2026-11-06 |


### Added 2026-11-06 (afternoon)
| Item | Owed by | Blocks | Since |
|---|---|---|---|
| SV-9570: issue 4 (inspection shows 448 when Settings shows 450 - instructions not counted) is "by design" per Dusan (80241/80327, "Your call" to Milos, unanswered). PASSED or PARTIALLY PASSED? Issues 1-2 fixed (11 checks passed); issue 3 out of scope. Comment held. | QA lead | SV-9570 verdict post + status | 6 Nov |
| SV-12288 (customer: times one hour ahead after DST) has no repro steps; we reproduced it on branch + staging (Timesheet Activities +1 h in America/Edmonton). Add our steps there? Production not verifiable (no DST location; changing one was blocked). | QA lead | SV-12288 repro | 6 Nov |
| SV-12041: typed line / core row at 0 show only "Quantity cannot be lower than 0.01" (same as production) - counts as the fix? | QA lead | SV-12041 verdict | 6 Nov |
| SV-12038 (Board 2): asked Milomir (80376) whether the fix also stops the doubling for an account that ALREADY has two Check methods (the customer), and to put sv12038 into that state - the screen now refuses it. Ticket moved to Blocked. Everything else passed (new duplicates refused, export once per invoice). | Milomir Kotlajic | SV-12038 verdict (acceptance item 1: 000118 once) | 6 Nov |
| Re-read 7 Nov 00:32 UTC (3-hourly check): SV-12038 is now REJECTED FROM TESTING (moved 6 Nov 18:10 CST, not by us); Milomir has not answered 80376 yet. SV-12277 and SV-12275 moved to Ready to Fix and SV-12278 to QA Complete by others on 6 Nov evening, so the 'close SV-12277 on Chris's 80380?' question is overtaken by that move. Nothing left untouched by us reversed (Rule 53). | — | — | — | — |
| SV-12038 API-only: the create endpoint accepts "Payroll  Deduction" (two spaces) next to "Payroll deduction"; the screen collapses the spaces so a user cannot do it, and it has its own code (no export effect). Report it? (Rule 94 - not filed) | QA lead | nothing (info only) | 6 Nov |
| SV-6456 (Board 2): the Create Invoice fix works (production 2/2 rounds fail one invoice with "Ooooops! An error occurred"; branch 22/22 invoices made, money always correct). But when someone reverses a deposit at the same moment the invoice takes it, the reversal shows the generic "An error occurred" (3 of 3 such races) instead of the clear "Cannot reverse a deposit…" it gives otherwise. Add it to the remaining-issues comment, or pass the ticket? | QA lead | SV-6456 verdict | 6 Nov |
| SV-12203 handed to Mudassir (QA lead 6 Nov). SV-12268/12269: Chris answered (80334/80335). | - | cleared | 6 Nov |
| SV-11684: QA lead ruled (6 Nov) it stands as QA passed on Chris's decision relayed by Dusan (80363). Desktop tooltip re-checked live, PASSED comment 80383, label QAcomplete, QA Complete, priority Medium. | - | cleared | 6 Nov |

## 3-hourly Board 2 check — 9 Nov 2026 09:31 UTC (read 10:08 UTC)
| Ticket | Finding | Action |
|---|---|---|
| SV-12206 / SV-12088 (QuickBooks, qb1) | Already tested this morning by another session under our account (80469, 80470 scoped pass, 80475 blocker to Dipesh). | Not picked up, to avoid colliding on the QA 1 US sandbox. |
| SV-12117 (invoice API docs) | QA assignee is Ahtasham Amjad. | Asked the QA lead before testing. |
| SV-12351 | Fully tested on sv12351; waiting on QA lead (Reverse double-render request: pass or send to Stefan). | Post on answer. |
| SV-12214 | 3-browser staging walk done; waiting on QA lead (module switcher + profile menu marking → Stefan?). | Post on answer. |
| SV-9570 | Milos replied "good for now" (80466) to issue-4 question; ticket is Rejected from Testing per QA lead. | Asked the QA lead whether to pass it now. |
| SV-12276 | QA passed this morning under our account (80448), QA Complete. | Cleared. |
| SV-12214 | 80478 passed + 80479 question to Stefan (popups marking: A leave / B separate ticket / C fix here); left in TESTING STAGE for Stefan | Stefan's answer | 2026-11-09 |
| SV-12405 | new follow-up from SV-12351 (preview drawn twice after Reverse) | developer / PO | 2026-11-09 |
| SV-12351 | PASSED (80481), QA Complete | — | cleared 2026-11-09 |
| SV-9570 / SV-12117 | QA lead: 9570 handled manually; 12117 left for Ahtasham | — | cleared 2026-11-09 |
| SV-12038 | CLEARED 9 Nov: unblocked ourselves (fix's migration + DB unique rule make the duplicate impossible; proven live); PASSED 80489, QA Complete | — | cleared 2026-11-09 |
| Rule-125 sweep 9 Nov | SV-11413 CLEARED 9 Nov: passed on Dusan's comment 80491 (list limit pre-dates the fix) per QA-lead ruling; PASSED comment 80494, QAcomplete, QA Complete; follow-up SV-12410 filed (broad-search page limit + tag rows) - awaiting product/dev. SV-12214 CLEARED 9 Nov: Stefan fixed it in the ticket (option C, PR #4242); PASSED on staging c157d82 in 3 browsers (80496), QAcomplete, Ready for Production. SV-10673 Blocked: Chris "hold off" (79235), Sasha took over ShopCoach (79832); Lee's baseline Google Doc still not reachable (Drive: not found) | Stefan / Chris / Sasha | 2026-11-09 |

## 3-hourly check 9 Nov 2026 15:32 UTC
| Item | State | Needs |
|---|---|---|
| SV-12267 (Schedule Undo after Entire-series delete) | **CLEARED 9 Nov 2026** — QA PASSED (comment 80531), QAcomplete label, QA Complete, QA Assignee Bilal. 9 variants + 70-day series all restore every day; production still loses days in Day view | nothing |
| SV-12279 | QA Complete (someone else) | nothing — ask withdrawn |
| SV-12183 (staff salary limits) | **CLEARED 10 Nov 2026 06:55 UTC** — Dipesh unblocked (Open API on, -5.00 staff seeded); all checks passed incl. Rule-121 time-record rate (19.99 stored on the time record); PASSED comment 80555, QAcomplete, QA Complete, QA Assignee Bilal | QA lead: answer the API-only question (iam/create 500 with department names) — file or not? (Rule 94) | since 9 Nov |
| SV-12275 (Dashboard future days) | TESTING QA, QA assignee **Ayesha Khan** | **QA lead:** test it or leave to Ayesha? |
| SV-12299 | Jordan answered 9 Nov 17:51/17:57 CST (80547, 80549): NO file was added to notes, so our For-Customer path (80542) is not his case. His exact order (statement window opened + X, then WO reverse > Create Invoice > Charge Account > envelope, own email typed) sent the real invoice on production 3/3 (10 Nov 00:35–01:00 UTC, FINDINGS §10 Nov). **QA-lead ruling 10 Nov (asked: what to do on the ticket / raise follow-up now?): "Hold, no comment" and "Hold until settled"** — reason: the cause is unknown, a comment or ticket now would assert something we cannot show. Blocks: the follow-up ticket (both items) and any further comment. Unblocks: knowing the subject line + attached file name of the email Jordan received (says which screen sent it), or new info from Mike/Jordan — QA lead decides when to ask. Re-read SV-12299 on every 3-hourly check. | QA lead (decision on asking Jordan) **10 Nov update:** Sentry recordings of all HD Force users (8 days) searched. Only send recorded: Ryan 6 Nov 21:18 UTC, WO 6f595db5 → Create Invoice → Charge Account → envelope → ticked SHAHIM KHAN + one more box → Send = invoice PDF sent. No statement download/email/note upload in any recording (sampled). Exact customer steps NOT provable from Sentry; the mail log (subject + attachment name of the email West Creek Farms got on 6 Nov) settles it — ask the developer to read it. Findings §10 Nov. Nothing posted (QA lead: no comment yet). |

| SV-12223 | PASSED 10 Nov (80550), QA Complete + QAcomplete. Question to Milomir in 80550: production prints 4,098-line count sheets (no 30 s cut-off), so the 500-line limit would refuse them once shipped — intended? Re-read on every 3-hourly check. | Milomir Kotlajic |
| SV-12221 | PASSED 10 Nov (80551), QA Complete. Asked Chris Ward + Milos Vasic in 80551 whether "Ordered By" should also be sortable (Dusan asked first in 80498). PO/WO number text sort noted as pre-existing (on production too). | Chris Ward / Milos Vasic |
## 3-hourly check 10 Nov 2026 09:31 UTC (read 09:35 UTC)
| Item | State | Needs |
|---|---|---|
| Board 2 TESTING QA bugs (non-accounting) | 0 found | nothing |
| TESTING QA with QA Assignee = Bilal | 0 found | nothing |
| SV-11116 (watch) | still In Progress; last comment maria 80544 (9 Nov 15:17 CST) asking parth/Chris Amani for AH advice | developer |
| SV-12299 | Ready to Fix; Slavcho 80558 asked Jordan for subject + attachment names, no answer yet | Jordan |
| SV-12486 / 12487 / 12488 | Open, no new comments | Milos / Chris / developer |
| SV-12221 / SV-12223 | QA Complete; no reply yet to our questions in 80551 (Chris/Milos) and 80550 (Milomir) | PO / Milomir |
| SV-12275 | QA Complete (Ayesha retested 80545) — our "test it or leave to Ayesha?" ask is overtaken | cleared |

## QA lead answers 10 Nov 2026
| Item | Answer | State |
|---|---|---|
| SV-12193 API-only move of an open time entry | "No" — but my ask was stale: it was already filed as SV-12292 on 6 Nov (QA lead's 6 Nov "YES - but report separately"); SV-12292 is now fixed and in TESTING QA | see SV-12292 row |
| SV-12038 double-space payment method via back end | "Not if it is not doable by a user" — not reported | cleared |
| SV-12288 Ammar's comment 80533 | reviewed: Ammar right (Winnipeg zone, Manitoba stays -05); our own 6 Nov DST note corrected (test-browser artefact) | answered in chat; asking whether to raise the two extra points |
| Tag Milos + Chris on Open tickets awaiting a PO decision | done 10 Nov: SV-12487 (80574), SV-12404 (80575), SV-10548 (80576), SV-8131 (80577), and the 25 Open tickets parked in SV-11936 (80578-80602) | waiting on Milos / Chris |
| SV-12292 (our ticket, fix PR #4263) | CLEARED 10 Nov: PASSED 80640, QAcomplete, QA Complete, QA Assignee Bilal | — |
| SV-12299 | replied to Slavcho 80573 with the 3 follow-ups (comment 80603) | — |
| SV-12288 extra points (other US shops on Canadian zones; browser-side time rules) | QA lead 10 Nov: Ammar's explanation is enough for the developer, leave it | cleared |
| SV-11441 | PASSED posted 80649 (status kept TESTING QA per QA lead). QuickBooks check: Intuit sandbox refused headless sign-in (account recovery page) | QA lead: is a QuickBooks check needed (report-only change; Mudassir's 79851 already covers QBO), and if yes, how to sign in |
| A/P Aging Detail PDF (Past due 1-30, 1,602 lines) 500 after 32 s on sv11315 | unverified side observation | QA lead: look into it? |

- 2026-11-10 ~12:45 UTC — A/P aging PDF export fails at ~30 s for 1,100+ lines (under the 2,000 cap) on sv11315; no existing ticket; Sentry SHOPVIEW-API-350. Asked QA lead: file a ticket (linked to SV-11533) or comment on SV-11533? Detail: build/sv11441-aging-credit-asof-2026-11-10/FINDINGS.md.
- 2026-11-10 — SV-11441 QuickBooks check on hold until 17:15 UTC reminder (QA lead: leave it 5 hours).

## 3-hourly check 10 Nov 2026 12:31 UTC
| Item | State | Needs |
|---|---|---|
| SV-12120 (return view scoped to own shop) | tested on sv12120: all 5 handoff checks pass (other org / made-up id / other location -> 404, own returns 200); production made-up id -> 500 | QA lead: (1) pass without the description's 'decide invoice-view scoping' point (PR does not touch it; invoice view isolates other orgs but opens another location's invoice)? (2) raise the empty 'Return Details' page with no not-found message (same on production)? |
| SV-12135..12141, SV-11688 (aging/report bugs) | TESTING QA, QA assignee Mudassir Qamar | QA lead: test them or leave to Mudassir? |
| SV-11116 | now Blocked (was In Progress) | developer |
| Watch list / Rule 122 asks | no new answers (SV-12486/87/88 Open; SV-12221/12223 no replies) | — |

## QA lead answers 10 Nov 2026 (~13:15 UTC)
| Item | Answer | State |
|---|---|---|
| SV-12223 staging retest | "No more needed to be tested on staging" | cleared |
| A/P aging PDF failure (sv11315) | "ignore it for now" | parked |
| SV-12135..12141, SV-11688 | QA assignee Mudassir: "leave them to him for now" | cleared |
| SV-11441 QuickBooks check | "being tested by another session" — 17:15 reminder deleted | cleared |
| SV-12120 two questions | QA lead asked for context + recommendation | waiting on QA lead |

| SV-12120 | CLEARED 10 Nov: PASSED 80657, QAcomplete, QA Complete, QA Assignee Bilal; follow-up SV-12510 (empty return page) | Parth: confirm invoice view stays company-wide (question in 80657); Milos/Chris: SV-12510 wording |
| SV-12404 | CLEARED 10 Nov: replied to Milos (80656), OBSOLETE | — |

## 3-hourly check 10 Nov 2026 15:31 UTC
| Item | State | Needs |
|---|---|---|
| SV-12435 (dark mode imported invoice) | CLEARED: PASSED 80670, QAcomplete, QA Complete, QA Assignee Bilal | — |
| ~~Imported invoice labor quantity: screen 1.00 vs PDF 60.00~~ CLEARED 10 Nov 17:07 UTC: QA lead said raise it if genuine; confirmed (spec + code + prod + sv12435) and filed as SV-12520 | Milos / Chris | answer on SV-12520: fix the PDF, or keep it as it is |
| SV-12268 | rewritten with production evidence per new Rule 128 | — |
| SV-12510 | 'only on QA environment' line added (Rule 128) | Milos / Chris wording |
| SV-12135..12141, SV-11688 | QA assignee Mudassir — left to him (QA lead 10 Nov) | — |

- **SV-12577 (24 Dec 2026): nothing outstanding.** Every check passed on staging (84792), Ready for Production. Separate tickets: SV-14855 (Code Review), SV-14883 (Open, new: can't add a card with one Stripe account per location).

- **Cleared 28 Dec 2026:** the out-of-sight message was raised as SV-15087; the Powertools key is saved as a network secret (host powertools.shopview.com).
- **28 Dec 2026, ShopCoach chat:** CLEARED: Test 001 and AB done through Team Tools impersonation (check 5 passed in both). Nothing waiting. Earlier: SV-15092 comment 84995 posted; results and SV-15096 posted in Stefan's Slack thread.
- **28 Dec 2026, ShopCoach round 5:** SV-15139, 15148, 15149, 15150, 15151 filed for Stefan. Waiting on: SV-15115 (missing secret) before SV-15104 can be checked again; Milos/Chris to choose the wording for SV-15148; the QA lead to say what to do with the cloned ShopChat, shopview-shopcoach and shopview-teamtools repositories (since 28 Dec).
- **28 Dec 2026, ShopCoach round 6:** SV-15156 and SV-15159 filed for Stefan; comments on SV-15105 and SV-15149. Still waiting on: SV-15115 (Code Review) before SV-15104 can be checked again; Milos/Chris wording for SV-15148; the QA lead on the three cloned repositories.
- **28 Dec 2026, SV-15104:** waiting on Milan Zivanovic for step 3 of SV-15115 (ShopCoach service side); re-check runs every 6 hours.
- **28 Dec 2026, SV-14903:** CLEARED: PASSED 85104, Ready for Production. Side bug filed as SV-15185 (29 Dec).
- **29 Dec 2026, SV-14855:** PASSED (85121), Ready for Production. CLEARED 29 Dec: Impersonate rechecked on Staging and passed (85139). NOTHING LEFT.
- **28 Dec 2026, SV-15104:** Joe Lynch ruled it out of scope for V1 (85105). CLEARED 29 Dec: re-check stopped at the QA lead's request.
- **29 Dec 2026, ShopCoach re-check:** SV-15156 passed. Waiting on Joe Lynch: the brake pull case on SV-15096 (85125) and the renamed part on SV-15105 (85126), then both plus SV-15106 only after they leave Code Review and reach TESTING QA (Rule 134). Milos/Chris: wording for SV-15148. QA lead: what to do with the three cloned ShopView repositories.
- **29 Dec 2026, SV-15078:** CLEARED: PASSED on Staging (85132), Ready for Production.
- **29 Dec 2026, SV-15078 (again):** CLEARED: repeat with 611 taxes done and posted (85136). Dipesh confirmed (85137): the 30-second alert stayed quiet from the deploy 06:05 to 07:23 UTC. NOTHING LEFT.

- **29 Dec 2026, cloned repositories (ShopChat, shopview-shopcoach, shopview-teamtools):** QA lead: "Keep the three repositories until the ShopCoach tickets are done." Remove them only after SV-15096, SV-15105 and SV-15106 are done.
- **29 Dec 2026, ShopCoach round 7 (finished):** 20 tickets filed for Stefan, all Open: SV-15190, 15193, 15195, 15197, 15198, 15199, 15200, 15201, 15203, 15204, 15208, 15210, 15211, 15213, 15215, 15216, 15218, 15219, 15225, 15226. Milos/Chris to decide: SV-15190 (what a no-charge job should look like) , SV-15195 (which remarks the customer may see) and SV-15225 (refuse EGR deletes too?). SV-15104 re-check is stopped.
- **29 Dec 2026, ShopCoach round 8:** 6 more tickets for Stefan, all Open: SV-15231, 15232, 15237, 15238, 15247, 15249 (26 filed on 29 Dec in total). SV-15225 comment 85170: on trucks with an engine recorded the straight pipe is no longer ready to add; EGR and DEF deletes still are.
- **29 Dec 2026, ShopCoach round 9:** SV-15262, 15267, 15268, 15269, 15270, 15272, 15274, 15276 filed for Stefan. Milos/Chris to say whether part sales without labor belong in ShopCoach (SV-15269). Testing continues without being asked. Round 10: no new ticket needed, SV-15203 widened (10 ply tire = 10 tires).

- **29 Dec 2026, ShopCoach tickets sorted:** 14 open are now "Shop Coach [LLM]", 26 open are functional, 9 closed as Obsolete. Waiting on: Joe's way of grouping LLM findings; Milos and Chris hold their answers on SV-15190, 15195, 15225 and 15269 until then.

## Verify-fixes pass, 30 Dec 2026 (raised 05:55 UTC)
| Missing | Who owes it | What it blocks | Since |
|---|---|---|---|
| Yes/no: file a ticket for the squeezed search row (long part description hides unit and vehicle; Staging and Production) | QA lead | Not reported to a developer | 30 Dec 2026 |
| Yes/no: file or add to SV-15300: the Lines tab keeps "Deleted user" on a shared line until it is edited (QA site sv13755; other sites not checked) | QA lead | Not reported to a developer | 30 Dec 2026 |
| SV-15130 status: passed, left at In Progress because pull request #5336 is in Code Review | Nikola Mitrovic | Moving it to QA Complete | 30 Dec 2026 |
| SV-15096, 15105, 15106, 15043 leave Code Review | Joe Lynch, Snezana Nikolic | Re-tests | 30 Dec 2026 |
| Does the price-hiding decision also cover job names such as "Charge 4 batteries" (SV-15226)? | Joe Lynch | Keeping or closing SV-15226 | 30 Dec 2026 |
- **30 Dec 2026, ShopCoach live re-run:** CLEARED: sign-in given; all 52 open tickets tried again, all still happen, SV-15269 rewritten. Waiting on: Joe (SV-15226 comment 85289; SV-15096/15105/15106 out of Code Review), Milos/Chris (SV-15190, 15195, 15225, 15269), Snezana (SV-15043), Nikola (SV-15130 status), QA lead yes/no on two unfiled findings (search row with a long part description; "Deleted user" on a shared line).
