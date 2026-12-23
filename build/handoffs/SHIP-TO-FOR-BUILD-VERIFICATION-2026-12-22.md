# Ship To (epic SV-13430) - handover for build verification

**Status: READY, 23 Dec 2026.** The tests are in TMS and match PRD version 37.

## What to do
Verify the Ship To test cases on the test site: every precondition can be set up, every step can be done by hand with the on-screen words the case uses, and record what the site does. Expected results come from the PRD and stay as they are; where the site differs, report it to the QA lead with a picture and the version. Do not create Jira tickets.

## Where everything is
| What | Where |
|---|---|
| Test cases and run | TMS folder "Ship To", run 70 (all 504 Ship To tests, 23 Dec): https://tms.shopview.com/runs/70 |
| Files named below | repository manual-test-cases, branch `claude/slack-session-setup-7v5itm` |
| PRD | Confluence 1044676610 "Ship To", version 37 (23 Dec 2026). Re-read the version first |
| Test site | https://sv13430.qa.shopview.com |
| QuickBooks test site (same data) | https://qb1.qa.shopview.com |
| Canada | location "South Dallas Service Center" -> QuickBooks company "QA 1 CA" |
| United States | location "ZZAUTOTEST Ship To US" (San Francisco) -> QuickBooks company "QA 1 US" |
| Canada and US side by side | `build/founder-mode/ship-to/quickbooks-matrix/QUICKBOOKS-US-CANADA-MATRIX.md` |
| Setup notes | `build/founder-mode/ship-to/qb1-us-location-2026-12-22/SETUP.md`, `qb1-mapping-2026-12-22/MAPPING.md`, `seeding/BULK-SHIP-TO.md`, `SETUP-NOTES.md` |
| Project notes | `build/founder-mode/ship-to/PROJECT-STATE.md` |

## Before you start
- **23 Dec 2026, 14:20 UTC: PRD version 37 and Chris's answers 40 to 49 are in the tests.** What to verify now, what waits for the developer's next build and what to repeat then: `build/founder-mode/ship-to/tms-2026-12-23-v37/RECHECK-LIST.md`.
- **23 Dec 2026, 11:30 UTC: Phase 11 IS on the site.** sv13430 and qb1 show v26.52.0-4188232 (checked against the branch history, not only the message in Slack). All of `RECHECK-LIST.md` can be verified now, and C10005698, C10006539, C10005594 too: Dipesh made their records (S13430-20918 and S13430-20950 back to Complete; "Old Canada Texas" on Test-SV-13430 Shop A). C10007882 is no longer a known gap: fixed in 432980ce0a.
- **Added 23 Dec 2026:** the PRD v35 and v36 changes come with the developer's Phase 11 (c9e7e74 or later). v26.50.4-8e20e02 does not have it. Tests to check again on a build that has it: `build/founder-mode/ship-to/techplan-2026-12-23/RECHECK-LIST.md`. It includes the new tests C10007881 to C10007885 and the edited C10007815. C293 to C299 (step 4 corrected) can be checked on any build with Ship To. C10007815: the hint your walks w135 and w136 did not see on the same street is why it was edited; it now also has a document on another street. The same-street point is question 46 to the PO, already asked.
- Check the site version (it was v26.50.3-2d2209a on 22 Dec). **Version 36 of the PRD was not on that build:** the "Show all" list and the 500 limit were missing, so C10007847 (order of the list), C10007848 (first 10 and "Show all") and C10007850 (refused above 500) are expected to need a new build. C10007849 (exactly 10) and C10007851 (exactly 500) are the edges of the same rules: check them on that new build too, because C10007851 changes all 500 estimates and can be run only once per data set. The data for them is ready (25, 501 and 500 estimates: customers ST-V36-2 Shop, ST-V36-4 Shop and ST-V36-5 Shop). Do not press "Update All" or "Just The Saved Address" on those before the case itself is run.
- Sign-ins are the QA lead's to give. Keep them in /tmp, never in the repository. Never type an Intuit password and never sign out of QuickBooks.
- Cases in the folder "To be Run On Staging" are not for now: they run on staging once Ship To is there, against the 22 Dec pictures attached to them.
- Cases in "Not runnable by a manual tester" are not for a person. Four are new (C10007825, C10007826, C10007838, C10007839); they were added to run 70 on 23 Dec.
- C10007827 (Create Invoice with no internet): question 40 is answered, the message must show from Create Invoice too; it waits for the developer's next build.
- The developer's handoff with a 20-minute walkthrough video is on Jira SV-14691 (22 Dec 2026). It shows the main flows, not QuickBooks. Use it to learn the screens, never as an expected result.

## Things worth knowing
- **"Require Review Before Completion"** (Settings -> Work Orders, whole organisation) must be off for "Create Invoice" on the lines bar. Turn it back on afterwards. In automated runs the switch had not saved after 15 seconds: flip it by hand and reload to check.
- **QuickBooks, Canada:** three rows in the match list have nothing to match to (a leftover 7% tax, "HST BC", Location).
- **QuickBooks, US:** Automated Sales Tax is on. The company collects tax in California and Arizona only. Texas and Oregon are not collected. The rate reads "California (8%)" whatever ShopView's tax is; compare the tax amount, not the rate. It has no customer deposit account, so deposits and goodwill credits do not reach it.
- **Where the address shows in QuickBooks:** on the invoice, at once: "Shipping to" in Canada (no country printed), "Ship to" in the US (state in full, "USA" at the end). In Canada open the customer's Transaction List and the invoice's View/Edit; in the US use Sales -> Invoices -> View/Edit. **A credit memo never shows it**, in either country (print, form settings and report columns were tried), although QuickBooks stores it. So the manual credit cases check amounts only, and the stored address has its own two cases for a developer or automated check.
- **Which state got the tax (US):** type "Sales tax liability" in the search box at the top of QuickBooks and open the "Sales Tax Liability Report". The invoice does not name the agency. No "Out of scope" row exists there; Chris decided (question 43): the total stays and no state's agency gets the tax. Nobody else may invoice to that company while these cases compare the report before and after.
- **Location tax:** the US location's own tax is 7.25%. Cases that ask for a location tax of 5% need it set to 5% first; put it back afterwards.
- A cash refund reaches QuickBooks as a credit memo, a cheque or check, and a $0.00 payment. In the US a $0.00 tax adjustment credit memo can also appear.
- Closing the part sale payment window with its X removes the invoice.
- **Do not edit, credit or delete on staging:** S2-48487 to S2-48490, PGOKU-3112, SGOKU-48491, SGOKU-48564 and their credit memos. They are the "before" records.

## Seen on the site, to be checked with the matching case (not confirmed bugs)
- While a Ship To change is saving, "Create invoice" in the work order's menu stays clickable. The PRD says it must wait (S5-E3).
- With no internet, "Create Invoice" is grey with no message. Chris decided (question 40): the message must show. Waits for the next build.
- Editing a saved address used by more than 10 documents lists all of them, and "Update All" is offered above 500 (PRD version 36, S10-R9 and S10-N5).

## Report back
Per case: works as written / wording needs a change (say which words) / cannot be set up (say why) / site differs from the expected result (picture, version, time). QuickBooks results are reported for Canada and for the US separately. Commit after every step.

## The twelve token-discipline clauses
1. **STRATEGY FIRST (79).** Before ANY task, recall or devise the **cheapest correct plan** — not the
   first plan. For anything large, **declare an INTENDED SPEND** (roughly: tokens, spawns, script runs)
   in your first reply. Then begin. One pass, then exit.

2. **NEVER BULK-READ — SCRIPT IT (88).** No case bodies, CSV exports, API dumps, spec bodies or large
   files go into your context. **Write a script, run it to a file, read a bounded SUMMARY.** Inspect
   with `wc -l` / `head -n 20` / `tail -n 20` / `grep -c` / `grep -n` / bounded `sed -n 'A,Bp'`. **Never
   read CLAUDE.md end-to-end** (it is an index) and **never read
   `build/rules/CLAUDE-FULL-ARCHIVE-2026-08-21.md` or any 100 KB+ artefact whole** — grep it.

3. **THE READING RULE.** The startup reading list is **for startup**. Afterwards, consult **anything the
   task needs** — any rule, skill, project state, spec or ticket — always **targeted and bounded**.
   **Knowledge is never off-limits; only BULK reading is.** Not reading a rule you are about to apply is
   a worse failure than the tokens it would have cost.

4. **SPAWN DISCIPLINE (76 / 88).** An **ORCHESTRATOR** (no file tools) minimises spawns and **batches
   ruthlessly** — every spawn re-loads the whole project context, **observed at 200–380 k tokens each**.
   A **LANE SESSION** (direct tools) **does the work itself** and does **NOT** spawn for anything it can
   do directly. **Never spawn for a trivial check** — piggyback it (clause 7).

5. **NEVER POLL (75).** Long work runs as **ONE detached, idempotent, resumable script** with a
   **checkpoint file**, plus a **committer loop gated on a RUN-FLAG FILE**. **Never `pgrep -f
   <scriptname>`** — it matches itself and the loop never exits. Progress is **SELF-REPORTED IN COMMIT
   MESSAGES**. **Launch and exit**; verify later in one short pass. Polling for status is the single
   most expensive thing a session can do.

6. **BATCH WRITES.** One **scripted run with a per-op log** (operation · C-id · HTTP status ·
   verification result), **never one tool call per case**. The log is the evidence (Rule 50); *"200 OK"*
   alone is non-compliant.

7. **PIGGYBACK CHEAP CHECKS (78).** Fold a cheap verification into the **next substantive task**. Keep a
   **pending-cheap-checks list** and carry it forward. **Never spend a dedicated spawn on one.**

8. **NEVER RE-DO WORK (77 / 80).** Before any verification, VIU or ordered task, **STATE when it was
   last done** (date + build marker / spec version) and **ASK before re-running**. A check within the
   **last 3 builds or 3 source versions still COUNTS**, shown with its date and freshness badge (91).

9. **ANSWER IN TEXT** when a tool call is not needed. A reflexive tool call every turn is a trap: if you
   already know the answer, or the question is about plan/scope/reporting, **just answer**.

10. **THE BUDGET (90).** One shared weekly pool: **main/orchestrator 15 % · each lane 25 % · 10 %
    reserve**, adjustable by the QA lead. **Report cumulative spend WITH every piece of work.** At
    **50 % of your own budget**, compare spend against work completed; if spend is outpacing progress,
    **STOP AND REPORT** — never grind to zero. **Never consume the reserve** without the QA lead's
    say-so.

11. **THE WEEK-START GUARD.** The pool resets weekly and was once **nearly exhausted in ONE DAY**. **No
    lane may spend more than its weekly allocation in the first 48 hours of the week** without explicit
    approval. **A task that will exceed its declared intended spend STOPS and reports** rather than
    continuing.

12. **QUALITY IS NEVER THE THING CUT.** None of clauses 1–11 may be used to justify **sampling instead
    of full coverage (50)**, **inferring instead of observing (12)**, or **skipping a verification gate
    (84, 86)**. **The savings come from HOW the work is executed** — scripts, batching, no polling, no
    re-doing — **never from doing less of it, and never from doing it less rigorously.** If cheap and
    correct conflict, **correct wins and you report the cost.**
- **23 Dec 2026, 18:25 UTC: PRD version 38 (Chris's answers 50, 51 and review 18 to 20) is in the tests.** What to verify: `build/founder-mode/ship-to/tms-2026-12-23-v38/RECHECK-LIST.md`.
