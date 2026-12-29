# Learnings index: open the part for the job in hand BEFORE starting it (Rule 160)

One line per thing learned, grouped by the moment it is needed. The full text is behind the pointer. Not here? Search everything:
`python3 build/testing-tools/learn.py find <words>` (for example `learn.py find merge asset VIN`).
Learned something new? Save it in the same pass: a mistake → `build/LESSONS-REGISTER.md`; how the app, TMS, QuickBooks or a tool works → `build/APP-ACTIONS-PLAYBOOK.md` or `build/tms/TMS-FACTS.md`; then one line here. `learn.py check` runs at every commit.

## At the start of a session or after a container restart
- My notes live on the branch `claude/slack-session-setup-7v5itm`. The repository's default branch is another session's and does not have them: on a new session, check out this branch first.
- `/tmp` is empty and git hooks are gone: run `cp build/testing-tools/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit`. Secret scan: `build/testing-tools/scan_secrets.py`.
- TMS still works with a placeholder key → `build/APP-ACTIONS-PLAYBOOK.md` "§U — TMS access after a container restart".
- Tools can break silently: `build/testing-tools/tool_health_check.py` (L-19). A hidden check result is no check (L-07).
- What is open: `build/PO-QUESTIONS-OPEN.md`, then the feature's own PROJECT-STATE.md.
- Before every "Waiting on the PO" list, open the answers of every page in that file, parked features too: 32 PO and Receiving answers sat unread for two days (L-44).
- Answer pages: compare every answer's own `updatedAt` and text with the saved copy (`build/po-receiving/prd-comments-2026-12-28/answers_diff.py`). A reworded answer does not move the person's `lastAt`: 83 of Ammar's were reworded unseen on 26 and 27 Dec 2026 (L-44).
- A message or sign-ins outside test case creation: do nothing with them, ask who they were for (L-31, Rule 159).

## Before writing or changing test cases
- Before changing an existing test, start from its LIVE text: the build verification session corrects set-ups in TMS, so our saved library can be behind (Technician Production, 26 Dec 2026) → `build/technician-production/PROJECT-STATE.md`.
- PowerTools (powertools.shopview.com): the saved key (environment secret, 28 Dec 2026) works with `curl -H "Authorization: Bearer dummy"`. It opens test plans (`/api/v1/test-plans`), PowerTools PRDs (`/api/v1/prds`, 335, mostly AI-written, not our Confluence PRDs) and the MCP address `/mcp`; docs at `/docs/api`. It does NOT open `/md-viewer/…` links (tech plans): no route or tool exists, they need the Google sign-in, so ask the QA lead for the .md file at once. Look only.
- Set-up belongs to the case and to nothing else; no case leans on another (L-11). Nothing is held for what a tester can obtain (L-10).
- One action per step (L-08); split independent checks (L-09); a changed case is changed top to bottom (L-06).
- A tester must be able to set it up (L-14); "does not appear" needs a control (L-15); say what is seen, not "as in the design" (L-16).
- A suite whose feature is not released yet: compare the design's version id too, not only the PRD's; reopen rows after a tab, filter or reload step; measure widths and name lengths on the picture (L-39).
- His model case is compared part by part before rollout (L-17). Green gates are not proof: read live cases in full (L-13).
- State check asked first, for example reverse before Change Customer on an invoiced document (L-28).
- No way back, a new status on every screen, saving with nothing changed (L-25); acting during a save and silent failures (L-29) → `build/testing-tools/timing_coverage_check.py`.
- A record today's app cannot make → staging, never dropped (L-27).
- Before/after and staging/production need the same conditions on both sides (L-22) → `build/testing-tools/rule141_gate.py`.
- After any script rewrites cases, prove that no expected result was lost: `build/testing-tools/lost_checks.py BEFORE AFTER` (L-36).
- A screen with groups or tabs: write its starting state first (closed groups on Tasks), and prove "not listed" with a search (L-37).
- Readiness gate: `build/testing-tools/tester_readiness_check.py`. It now fails when it finds no text to read: on 26 Dec it had passed 18 Ship To drafts unread because their fields are named preconditions/steps/expected; if its printed sample is blank, the result means nothing (L-43). Newest drafting pattern: `build/founder-mode/ship-to/answers-50-51-2026-12-23/make_drafts.py`.
- A PO who is answering keeps answering: read the answer pages again right before finishing and right before the write, and never renumber questions meanwhile.
- The PRD Validation page: the ids in its database are not the question numbers on its cards; use the card numbers in every record.
- A change list is checked by an independent worker before it goes to the QA lead: roles, starting state (a Draft line is not ticked in Receive Parts) and every record type an answer names (L-42). A role with Order parts always has See Financial Data.
- An answer about closing, permissions or a message touches tests that never name it: search every step that does that action (for example every Cancel after typing in Receive Parts), not only the held tests.

- Compare "must not change" and design drafts with the story tests before the first write, and drop repeats; check every figure against the display rules (L-45) → `build/po-receiving/size-review-2026-12-29/SIZE-REVIEW.md`.

## When a design is involved
- Its look counts, not only its words (L-01); check both directions and close every difference (L-02); exact letter case (L-04).
- Run the whole checklist, no line unticked (L-05); long names, special characters, and layout that must not move (L-21) → `build/skills/21-DESIGN-DRIVE-PROTOCOL.md`.

## Before a question goes to the PO
- First read the comments under the PRD page: the PO may have answered there while the page version stayed the same (L-35).
- For each point, list every statement with its date and use only the one still in force (Rule 162).
- Only add questions; never fill in an answer, choice, result or note for the PO or a tester (Rule 163). Question pages record who saved an answer; PRD Review and regression pages do not (`build/answer-audit-2026-12-28/AUDIT.md`).
- Every mention of a PO sheet or page: feature + exact title + link; question number with its page's title (Rule 164). Titles: `build/PO-QUESTIONS-OPEN.md`, "Titles and links".
- Read the NOTE of every PO answer, not only the choice; save it word for word; prove it with `build/po-receiving/eleventh-list-2026-12-29/notes_check.py <answers dump>` run in the project folder (Rule 165). Questions 157/158: `build/po-receiving/prd-comments-2026-12-29/COMMENT-1106018388-AND-ANSWERS-157-158.md`.
- Report columns seen on staging 29 Dec 2026: Inventory Value shows all 12 columns by default (Part #, Description, Category, Vendor, Location, Qty, Unit Cost, Unit Sell, Margin, Margin %, Total Sell, Total Cost) and a "Totals" row; Parts Velocity shows 14 (Avg Cost, Margin and Margin % among them; Units Returned, Sold (WO), Sold (Parts Sale), Turns/Yr, Min, Max are off), no Totals row; Margin there is for all units, Avg Cost per unit. `ensure_bridge.sh` only works from the repository root.
- Is it already settled by a source we hold? (L-20) → `build/skills/07-PO-QUESTIONS.md`.
- Open the attached picture and see that it shows the claim (L-26).
- Say whether each fact was seen on screen or only read in the code; code-only facts are not sent as facts (L-32).
- Never renumber or withdraw while the PO is answering; read the answers again right before a write (L-38).
- Deleting a question's row: find the row again right before, read back after (L-23).

## Before a TMS write
- After EVERY write, unasked: one message to forward (new, changed, retired tests; now or wait), with the Rule 166 lines → pattern `build/technician-production/tms-2026-12-29d/MESSAGE-FOR-BUILD-VERIFICATION.md`
- "Build verified" (their "Last checked against build" line, newer than our last change) is NOT "has a result in the run" (29 Dec 2026: 113 verified tests were wrongly on my list). Before a list run `fetch.py`, `bv.py`, `message.py` → `build/technician-production/handover-2026-12-29-evening/bv.py`
- Which Passed tests need another run? Compare the version that was live when the result was given (`GET /cases/{id}/versions/{n}`) with today's text; the list call `/versions` has no text → `build/technician-production/tms-2026-12-29/compare_versions.py`
- Right before writing, another session may just have edited the same tests (28 Dec 2026, 10 of 339): the version check stops the write; take its text as the base, put only our own part on top (`technician-production/source-check-2026-12-28d/stage2.py`), use its facts in the new tests too.
- `tms_snapshot_fast.py` with 341 tests takes about 5 minutes: start it in the background, and read the run's own items again just before the write. Five writers side by side update 338 tests in 40 seconds.
- PO and Receiving: a draft made this month has no TMS number inside it; take it from `build/po-receiving/TMS-ID-MAP.json`, or lists print "CNone".
- Calls, codes, run entries, endpoint list → `build/tms/TMS-FACTS.md`. Newest write pattern: `build/founder-mode/ship-to/tms-2026-12-23-v38/write.py`.
- Before changing or adding any test: read the live test and folder right before the write; another session may have done it already (Rule 161, `build/rules/RULES-61-96.md`).
- Photograph before and after in under a minute: `build/testing-tools/tms_snapshot_fast.py`. Name only the edited cases: the run itself is always read in full (3 cases take 31 s, naming all 342 times out).
- Changing hundreds of tests (more than about 200 named): the photograph reads every run in full and takes about 4.5 minutes (28 Dec 2026). Start it in the background before writing the script. After the write, look for run entries whose `is_latest_version` is false: `update-version` can answer "ok" too early for a few, so send it again for those. A removed test stays in its run until `DELETE /runs/{id}/items`. Example: `build/po-receiving/tms-2026-12-28/`.
- A check says a test is missing: search the PRD and the tests for the behaviour in other words first (L-41; repeated 25 Dec: I told the QA lead nothing tested the Billed Labor Rate column staying unpinned, but C10006338 does. Search BEFORE the sentence goes to him).
- Slack without the connector: the environment holds the QA lead's Slack key for slack.com; `curl -H 'Authorization: Bearer dummy' https://slack.com/api/chat.postMessage` with the person's user id as `channel` opens the direct message. It cannot list or read direct messages (`im:read` missing). Use it only when the QA lead asks for that one message.
- The same Slack key can also read and post in the channel #fs-tech-production (C0D0689QH8F), and post in a thread with `thread_ts` (29 Dec 2026). The one thread I may post in without asking: `build/technician-production/DEVELOPER-ASKS.md`.
- Staging work order by number: the list opens on the Estimates tab and hides the rest, so open it by its id, `https://app.staging.shopview.com/workorders/<id>/lines`; ids are in `build/technician-production/staging-records-2026-12-27/RECORDS.json` and its neighbours.
- A staging sign-in lasts about a day: before a long picture run test it with `GET https://api.staging.shopview.com/api/api/sso/check` (401 = expired; the boot script then says no DEV MODE "Admin" button). All report pictures in one go: `build/technician-production/staging-before-2026-12-29/run_all.sh`. Start the bridge from the repository folder.
- The section tree does not return a folder's description; read the currency note with `GET /sections/{id}` (`build/tms/TMS-FACTS.md`).
- Closing a TMS milestone does not close its runs; close = PATCH `is_completed` (`build/tms/TMS-FACTS.md`).
- New tests: compare every new key with the keys already in TMS, and check merged count = old + new - removed (L-40).
- Take the run photo again right before the write: on 27 Dec 2026 three tests got results from another session between the approval and the write, and the write script stopped on them → `build/technician-production/tms-2026-12-27d/write_tp.py` (also updates whole tests, comparing the live text with our draft first).
- Listing a TMS folder does not include its subfolders: list each subfolder, or a "title already exists" check checks nothing (`build/tms/TMS-FACTS.md` "Listing cases").
- The full results snapshot (`tms_results_snapshot.py`) reads run pages 4 at a time since 25 Dec (about 4 minutes, was 12); start it in the background. Its comparison exits 1 for our own edits and removals too: read the list, not the code.
- Read the other session's newest notes again right before writing (L-33).
- Deleting a case empties it from closed runs too (L-24). Run the suite's own check again after writing (L-18).
- A background write: check that it really started (L-12).
- After removing tests from TMS, their entries stay in the run (`case_deleted: true`): take them out with `DELETE /runs/{id}/items` `{"case_ids": [...]}` once the photograph proves they hold no result (29 Dec 2026, `po-receiving/tms-2026-12-29/check_after.py`).
- A test can't hold a file such as a CSV: TMS takes pictures only for a test (files only on a result). Write the file's columns or rows out in the preconditions (29 Dec 2026, `po-receiving/tms-2026-12-29/attach_staging.py`).
- Before listing questions for the PO to the QA lead, check each one against the answers, the PRD, the design's own code (`Main.dc.html`) and staging FIRST: on 29 Dec 2026 seven of nine "open" questions were already settled → `po-receiving/questions-2026-12-29/WHY-NOT-ASKED.md`.
- Vendor payment on staging: tick the invoice and the credit on the vendor's "Unpaid Invoices" tab, "New Payment"; "Make Payment" needs a payment method even at $0.00. Vendor page = `/parts/vendor/<id>/unpaid-invoices`; part sale = `/parts/part-sale/<id>/part-requests`; a part sale is set to Complete with `POST /api/work-orders/change-status {id,status:"complete"}` → `po-receiving/staging-look-2026-12-29/`.
- QuickBooks "STAGING Canada" with the QA lead's sign-in: company chooser, supplier ids, one clean picture per bill (cookie banner hidden, wide window) → `po-receiving/staging-qb-2026-12-29/README.md`.
- Before and after photographs for a small TMS write: `tms_results_snapshot.py snap --tms-section <folder> --state-ids <cases>` in the background without a time limit (about 6 minutes, all runs are read) → `testing-tools/tms_results_snapshot.py`.
- The "Nightly Test Run" runs hold every test in TMS, ours too. Leave them alone; the photograph covers them.

## Jira tickets
- Editing a description can drop pictures: list them before, compare after (L-03) → `build/APP-ACTIONS-PLAYBOOK.md` "Jira description edits that keep images".

## The app, for steps and set-up
- A new work order line copies Estimated time into Tech Time (`LineDialog.vue`, handleTimeEstimateChange). A test that needs an empty Tech time must say: clear Tech Time before saving, then open the line again to check. Used in `build/technician-production/answers-2026-12-28b/build.py` (S4-62).

- PO and receiving records by script (PO with no vendor, two invoices with one number saved separately, $0.00 cost job, dollars or cents, what cannot be made) → `build/APP-ACTIONS-PLAYBOOK.md` "PO and receiving records by script" and "Two or more vendor invoices with the same number".
- An open work order with several POs can't be made on staging, and none exists there: one PO per work order, always reused → `build/APP-ACTIONS-PLAYBOOK.md` "A work order with several POs cannot be made". Check the PROJECT-STATE.md of the feature for "cannot be made" before promising a staging record: this was already known on 22 Dec 2026.
- Before calling a Technician Production test "staging only", look at the old data on sv13755: South Dallas Service Center and Fort Worth Fleet Center are copies of two staging locations with 2025 and 2026 lines; a labor fee tied to no line can be made there → `build/APP-ACTIONS-PLAYBOOK.md` "Technician Production test site sv13755".
- Technician Production limit of 4,000 work orders, exact data on sv13755 (never add any there): South Dallas + Fort Worth, Completed, June 25, 2025 to June 19, 2026 = 4,000, one day more = 4,001; staff window labels and records of already deleted technicians too → `build/technician-production/source-check-2026-12-29-v45/new.py` and `edits.py`
- Making a shift by hand on the Schedule (drag the work order card, "Choose lines"), who shows on it ("Display on schedule" of the department) and what deleting a shift does to the line → `build/technician-production/source-check-2026-12-29-v46/new.py` and `records/drag.mjs`, `del.mjs`
- My Timesheets on staging is /timesheets, opened from the profile menu; its Totals grow when more rows load → `build/technician-production/staging-before-2026-12-29/BEFORE-STATE.md`
- Before writing "cannot be made on staging", try the other kind of the record too: a PO without a vendor was refused as an inventory PO but works on a work order (28 Dec 2026) → same section.
- A fresh staging sign-in that looks expired in scripts: the helper picked up `PHPSESSID=deleted` → `build/APP-ACTIONS-PLAYBOOK.md` "A good staging sign-in that looks expired in scripts".

- Deleting a technician before Technician Production is released also removes them from every line's technician list (shared line: only the others stay stored; screen still shows "Deleted user"; a line only they had shows "Unassigned"). Making such lines by script, and what Complete asks (tech story, then VIN/Serial #) → `build/technician-production/staging-records-2026-12-27/S4-E5b-DRAFTS-AND-QUESTION-34.md` and `make1.mjs`, `make2.mjs`, `make3.mjs`, `del.mjs` there. Work order page address: `/workorders/<id>/lines`.
- Complete on a work order line asks for VIN/Serial # ("Missing Details") when the unit has none, so give a prepared work order its VIN first: `POST /api/work-orders/change-required-data {work_order_id, data:{vin}}`; the VIN is kept per work order, not per unit (27 Dec 2026) → `build/technician-production/staging-records-2026-12-27/vin.mjs`.
- A record that must be finished before a release: `make4.mjs` (staff, work order, line, VIN), `finish.mjs` (completes the line on screen), then the delete and `shots.mjs` pictures → `build/technician-production/staging-records-2026-12-27/make4.mjs`. In its test avoid "before the release … pictures" (the Rule 141 check reads that as a comparison) and name the time zone.
- "Before" pictures of a work order's Edit Line window, printed work order and the Schedule on staging, look only with every save blocked → `build/technician-production/staging-records-2026-12-28b/look.mjs` (menu button `button_work_order_nav_bar_menu`; reload to close Edit Line; print view = `emulateMedia({media:"print"})`).
- When a draft's expected result depends on something deleted or stored earlier, check in the code what the current version keeps before writing it → same file.
- On a QA site a lost internet connection shows "QA env is sleeping" and leaves the page, so a "cannot load" or Retry test runs on staging (code, app/src/boot/axios.ts, 26 Dec 2026) → `build/technician-production/source-check-2026-12-27/SOURCE-CHECK.md`.
- A "cannot load" test for the My Timesheets hours can be run by hand: the card waits for a running Technician Production download (code: one shared queue, `inReportLane` in app/src/api/reporting/queries.ts), so start a year's "Download Expanded View (CSV)", open My Timesheets, then turn the internet off (28 Dec 2026) → C10008396, `build/technician-production/source-check-2026-12-28/changes.py`.
- Is a feature on staging yet? Search the main script of https://app.staging.shopview.com for its name, with the QA site as the control (staging.shopview.com shows no version) (28 Dec 2026) → `build/technician-production/PROJECT-STATE.md`.
- Adding test links at the bottom of a Jira ticket (Rule 128) without touching the rest: read the description in Jira's own format (REST v3), append the divider and links, PUT, read back and compare; the pictures survive (28 Dec 2026) → `build/technician-production/ticket-edits-2026-12-28/add_footer.py`.
- A feature with an on/off switch is on per organization: a new organization made with /register does not have it, so a test that makes one must say the switch is on there → same file.
- A forgotten clock-out (open 24 hours or more): how to make one that keeps its "Forgotten" mark; editing its times clears it → `build/APP-ACTIONS-PLAYBOOK.md` "Forgotten clock-outs".
- A long clock entry that must NOT carry "Forgotten": type it with New on Reports → Timesheet Activities, or correct a forgotten one with Edit timesheet; a test that edits a record to 23.5 hours can never fail, use a real clock-in and out → `build/APP-ACTIONS-PLAYBOOK.md` "Forgotten clock-outs".
- A line's "lead technician" is the first technician put on it; a technician with clock entries cannot be deleted on the screens (code, 26 Dec 2026) → `build/technician-production/source-check-2026-12-26b/SOURCE-CHECK.md`.
- Old clock entries without the "Forgotten" mark (two on staging, never edited), and how to list clock entries by script → `build/APP-ACTIONS-PLAYBOOK.md` "Forgotten clock-outs".
- Making work orders, POs, receipts, returns, roles and test users on staging by script, and taking the pictures → `build/APP-ACTIONS-PLAYBOOK.md` "Making PO and Receiving records on staging by script".
- Several vendor invoices with the same number, and the browser error ERR_PROXY_CONNECTION_FAILED → `build/APP-ACTIONS-PLAYBOOK.md` "Two or more vendor invoices with the same number".
- A work order or invoice number without a location prefix ("S-48008"): use a location with an empty "Shop Id" → `build/APP-ACTIONS-PLAYBOOK.md` "Numbers without a location prefix".
- Assets, VIN merges, completing a work order, Create Invoice, going offline → `build/APP-ACTIONS-PLAYBOOK.md` "§V — Assets, VINs and creating invoices".
- Invoiced work orders are locked; putting one back → `build/APP-ACTIONS-PLAYBOOK.md` "Putting an invoiced work order back to Approved on staging".
- Changing location in a scripted browser → `build/APP-ACTIONS-PLAYBOOK.md` "Staging location in a scripted browser comes from localStorage".
- Parts set-up → `build/APP-ACTIONS-PLAYBOOK.md` "§S — PARTS". A test site that sleeps looks like a sign-in failure → `build/APP-ACTIONS-PLAYBOOK.md` "A QA BRANCH CAN PUT ITSELF TO SLEEP".

## Google Sheets
- Filling a big sheet through the connector: `=IMPORTDATA(...)` gives #REF! (needs a click in the browser). Write the values with `update_values`; for columns that repeat another tab, write one formula with `repeatCell`, then paste values over it → `build/skills/23-TECH-PLAN-VS-PRD-SHEET.md`.

## QuickBooks
- US and Canada are both covered, always (L-30, Rule 158) → `build/APP-ACTIONS-PLAYBOOK.md` "QuickBooks: US and Canada side by side".
- Sign-in and which company belongs to which site → `build/APP-ACTIONS-PLAYBOOK.md` "§T — SIGN-IN QUICK GUIDE".

## How to save a learning so that it stays right and stays used
- Do not turn one bad run into "never": prove the cause first → `build/LEARNING-DISCIPLINE.md`.
- Saved but unreachable is the same as not saved (L-34). Older lessons, September 2026: `build/LEARNINGS-LOG.md` (searched by `learn.py find`).
- A work order can be invoiced with a past date: type it in Invoice Date on the invoice, so a test on last month or last weekend needs no waiting → `build/technician-production/tms-2026-12-29c/PROPOSED-FIXES.md`
- The Part Sales list remembers sort and Status filter for the shared login: put them back after taking pictures → `build/technician-production/staging-before-2026-12-29/BEFORE-STATE.md`
