# LEARNINGS LOG — the continuous, retrievable ledger of everything we learn

> **DIGEST BY AREA (16 Dec 2026):** every entry here and in `build/kb/LEARNINGS-LOG/` is stated as a fact, by area, in `build/kb/DIGEST-BY-AREA.md`.
> **Add an L-entry ⇒ in the SAME pass run `python3 build/testing-tools/build_digest.py` then `python3 build/testing-tools/check_digest_coverage.py` (must exit 0).**

> **PURPOSE.** One durable, append-only place where **every** learning is written the moment it happens,
> so any future session can retrieve **all** learnings in one read or one grep. This complements — does
> not replace — the rules (`build/rules/RULES-*.md`), the skills (`build/skills/`), the playbook
> (`build/APP-ACTIONS-PLAYBOOK.md`) and each `PROJECT-STATE.md`. A learning that hardens into a standing
> rule/skill is graduated there (Rule 72 records, Rule 93 proposes); this log keeps the **raw, dated,
> always-growing** record regardless.

## 🔁 THE CONTINUOUS PROCESS — how this stays current (do this every session)

1. **The moment you learn something durable** — a trap, a fix, a fact about the app/TestRail/access, a
   corrected mistake, a rule the QA lead states — **append an entry here in the SAME pass** (Rule 93/97:
   "solve something new ⇒ write it into the playbook/skill in the same pass" — this log is the front door).
2. **Never delete or rewrite an old entry.** If a learning is superseded, add a NEW entry that says so and
   link the old id (e.g. "supersedes L0007"). History is evidence.
3. **If the learning is important enough to be a standing behaviour**, ALSO graduate it: propose the
   rule/skill change (Rule 72) and record it in the right `RULES-*.md` / skill / playbook — then note the
   destination in the entry's **Graduated-to** field. This log is the index that points at where it lives.
4. **Commit this file with the work** (Rule 29). It is durable memory; `/tmp` and context are not.

## 🔎 HOW TO RETRIEVE — get ALL learnings, or just the ones you need

- **FIRST: `python3 build/testing-tools/recall.py "<words>"` (Rule 127, 2026-10-13).** Older entries live in `build/kb/LEARNINGS-LOG/`
  (Rule 128, split byte-verified 2026-10-13); the tool searches it (and the playbook, skills, rules, project files and tools) and prints
  `file:line` for the best matches. Since L0040 or so, entries are appended at the BOTTOM as `## L0nnn — date — title`;
  `grep -n "^## L0" build/LEARNINGS-LOG.md | tail` lists the newest.
- **By topic:** `git grep -n "#access" build/LEARNINGS-LOG.md build/kb/LEARNINGS-LOG/` — every entry carries `#tags`.
- **Common tags:** `#access` `#testrail` `#shopview-app` `#roles-permissions` `#build-verify`
  `#source-verify` `#cookies` `#deadlock` `#methodology` `#rule` `#mistake-corrected`.
- **From a cold start:** CLAUDE.md §4 (Skills index) and §5 point here; skill `00-COMMON-CORE.md` names it
  as a first-read. Search order when stuck (Rule 97): this log → the playbook → the skill → `RULES-*.md`.

---

## ENTRIES — newest first (id · date · tags · lesson → pointer)


> **Older entries moved (byte-verified) — 2026-10-13:** `build/kb/LEARNINGS-LOG/001-L0036-L0080.md`, `build/kb/LEARNINGS-LOG/002-L0081-L0164.md`, `build/kb/LEARNINGS-LOG/003-L0165-L0277.md`, `build/kb/LEARNINGS-LOG/004-L0278-L0300.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.


> **Older entries moved (byte-verified) — 2026-10-17:** `build/kb/LEARNINGS-LOG/005-L0301-L0365.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.


> **Older entries moved (byte-verified) — 2026-10-20:** `build/kb/LEARNINGS-LOG/006-L0366-L0420.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.


> **Older entries moved (byte-verified) — 2026-10-22:** `build/kb/LEARNINGS-LOG/007-L0421-L0484.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.


> **Older entries moved (byte-verified) — 2026-10-28:** `build/kb/LEARNINGS-LOG/008-L0485-L0541.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.


> **Older entries moved (byte-verified) — 2026-11-11:** `build/kb/LEARNINGS-LOG/009-L0542-L0593.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.


> **Older entries moved (byte-verified) — 2026-11-12:** `build/kb/LEARNINGS-LOG/010-L0594-L0629.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.


> **Older entries moved (byte-verified) — 2026-12-23:** `build/kb/LEARNINGS-LOG/011-L0630-L0730.md`, `build/kb/LEARNINGS-LOG/012-L0731-L0797.md`, `build/kb/LEARNINGS-LOG/013-L0798-L0885.md`, `build/kb/LEARNINGS-LOG/014-L0886-L0902.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.


> **Older entries moved (byte-verified) — 2026-12-28:** `build/kb/LEARNINGS-LOG/015-L0903-L0948.md`. Titles: `build/kb/LEARNINGS-LOG/INDEX.md`. Search all of them: `python3 build/testing-tools/recall.py "<words>"`.

## L0949 — 2026-12-24 — A Passed that a new tester would not get: silent help of my scripts, and one false Passed (10005893)
- **How to find them fast:** every engine run writes `notes` in its result.json. `build/testing-tools/new_qa_gate.py` reads the result text and those notes; run it over a whole results folder. 39 of 470 Ship To results were flagged; Bill To and Credit Terms were searched through their newest result comments in TMS (`tms_prefix_sweep.items(run)` + `/run-items/<id>/results`).
- **False Passed:** the No Charge set-up request got 404 and the script only noted it, so 10005893 was checked on an ordinary work order. A refused set-up request must throw. Repeated for real: prints Ship To correctly.
#new-tester #passed #false-pass #rule-171 #audit

## L0950 — 2026-12-24 — The company-wide default tax: how it is set, and why "no default tax" needs a developer
- `POST /api/taxes/<id>` with the tax's own values plus `is_default:true` makes it THE default and takes the mark off every other tax (rate ids stay the same). No screen has it. `is_default:false` = 400 "there must be one default tax at all times"; the default tax cannot be deleted.
- A fresh site can carry two marks (GST and HST BC on sv13430); the first change leaves one. Since 24 Dec only GST is marked there.
- Dipesh emptied the tax of "ZZAUTOTEST Spare Location" (24 Dec 10:29 UTC). There the company default really applies when a Ship To's tax goes away (10005906 passes: 5% default). Do not edit that location or make part sales there. `rules09.ts` puts GST back after every run.
#tax #default-tax #organization #no-tax-location #ship-to

## L0951 — 2026-12-24 — How to make a real No Charge work order, and the first switch-on of Internal Work Orders
- **Real No Charge work order:** Internal Work Orders must be switched on the FIRST time on the screen (Settings → Work Orders → toggle → "Do This Later"; the server answers 409 otherwise), later by request; a category in `POST /api/internal-work-orders/categories {list:"no_charge",name,requires_original_work_order:false,quickbooks_accounts:[]}`; then the work order menu "Convert to No Charge" (`rules11.ts`).
#no-charge #internal-work-orders #switch #work-order #convert-to-no-charge

## L0952 — 2026-12-24 — "The server accepts it although the person has no permission": can a person do it on the screen? Take the permission away while the window is open
- **Question:** a request sent behind the screen adds a Ship To address for a person without Customers > Create & Edit (test 10005678). Real defect or not?
- **Test through the screen** (`ship-to/e2e/tests/54-permission-taken-away.spec.ts`): the person has Edit Asset open with a new address typed; an admin unticks the permission on Roles & Permissions; the person clicks Save. ShopView signs the person out the moment the role changes ("Session expired, please log in again." / "Failed to save asset."), nothing is saved. So nobody can reach it on the screen, and `genuine_gate.py` refuses the ticket (check 9, SV-11276).
- Editing a role: open `/administration/roles-permissions/<role id>/edit`, tick/untick, Save, then "Confirm Permission Updates" > Confirm.
- Role users of ROLE_USERS are enrolled at South Dallas only: `ST_WORKPLACE="South Dallas"`; at Fort Worth the server answers 403 location_access_revoked.
- 10005678 had been a false Passed on 23 Dec: the refusal came from a missing VIN, not from the permission. A refusal proves the rule only when its message names that rule.
#permission #role #server #behind-the-screen #genuineness #session-expired #ship-to

## L0953 — 2026-12-24 — A right result with a wrong picture: the comparison print wrote over the evidence picture (10005893)
- The test prints twice (with a Ship To, then with "This customer" to compare). Both prints use the same file name, so the picture showed the document WITHOUT Ship To under a "prints the Ship To" line. Caught by looking at the picture before posting. `rules11.ts` now copies the first picture before the second print.
- Always look at the contact sheet (`cs.py`) of every picture before posting, also when the script says ok.
- Never edit `lanes_new_tester.sh` while it runs: bash reads it line by line and starts the old queue again.
#picture #evidence #print #comparison #ship-to

## L0954 — 2026-12-24 — "No default tax" makes ShopView fail, and it is still no defect
- With the company default tax switched off in the database (Dipesh), creating a work order and picking "This customer" both answer 500 and no message shows. ShopView itself never lets anyone switch the default tax off (400 "there must be one default tax at all times"), and the Ship To PRD always ends at "the organization's default tax". A state only a developer can make is our own set-up: `genuine_gate.py` refuses it. The test (10005708) is what needs a decision.
#default-tax #500 #genuineness #ship-to

## L0955 — 2026-12-24 — Before posting: does each picture itself show the claim? Four kinds that did not, and their fixes
- **Confirm window instead of the result:** a step that clicks through "Are you sure" had its first picture at the window. `post_run70.py` now takes the last picture of the step (step-Nb.png) when the line says deleted / no longer listed / change is saved and / moves to.
- **Boxes 50 points too high on printed documents:** the printout is A4, not Letter, and the page size is packed away inside the PDF, so the fallback 792 was used. `rules05.ts` now takes the height from the picture. Results posted before 24 Dec 13:00 UTC can carry such a box; the text on the page is right.
- **Totals below the window edge** (about 45 work-order tests): `engine.ts` now scrolls to the document's Total before the picture whenever a line of the step names a tax or a total on the Finance tab. (`ST_H` works only together with a window size the test names.)
- Results already posted with a wrong box: `run70/fix_a4_boxes.py` moves the box in the kept run (picture and time stay), then `post_run70.py --force` with that run's own `ST_BUILD`; 31 were posted again that way without running anything.
- **"Is listed" on the Taxes page was never asserted** (`taxRow` only returns the row, it does not check it), and the picture could show an empty loading table. `rules.ts` now waits for the row. A helper that returns a locator proves nothing: put `expect(...).toBeVisible()` around it.
- One picture cannot show two pages: join the two pictures side by side (10007903 step 6).
- In search words: marks / boxes too high on a printed invoice picture, A4 page height, misplaced mark on a PDF.
#picture #evidence #annotate #marks #boxes #a4 #pdf #taxes #ship-to #posting

## L0956 — 2026-12-24 — "The change was lost" was my script reloading the page while the save was still running (10006555)
- Double-clicking a Ship To address opens the asset page. My script then waited 3.5 seconds and opened the work order by its address: a full page load, which cuts off a save still running (the site needed 13.6 seconds). The address looked lost. A person goes back through the search box, which does not cut it off. `rules05.ts` now waits for the save's answer.
- **How it was settled:** record at the click what lies under the pointer, and when the save was sent / answered / cut off (`e2e/tests/56-double-click.spec.ts`). 24 of 24 tries saved.
- **Real behaviour found on the way:** leave the work order for the asset page before the save ends and a red "Not found. Please try to resolve this." shows, because the page asks for the work order with the asset's number (`GET /api/work-orders/view/<asset id>` 400). Saved all the same. Bill To does it too (`e2e/tests/57-leave-while-saving.spec.ts`), Contact does not. No requirement covers it: not filed, added to Chris's question 56.
- **The gate can be fooled by its own form:** `genuine_gate.py` accepted a remark written in the "quote" field. The quote field holds the requirement's own words or stays empty.
- In search words: red Not found message shows after leaving the work order while the change is still saving.
#double-click #lost-change #page-reload #not-found #bill-to #ship-to #genuineness #slow-site

## L0957 — 2026-12-24 — "Name already used" when two people save at once: what each window does, and how to test it quickly
- Edit Customer keeps EVERY change made in the window and sends them in order at each Save (`ship_to_address_changes`: create "Yard", then change to "Yard Two"). After a refusal, renaming or deleting the new address does not help: the refused name is still sent first (SV-14861). Without a refusal the same rename saves fine. Edit Asset sends only the end state and works.
- **The same street behaves the same way** ("Already saved as …", `e2e/tests/65-street-after-refusal.spec.ts`). When a defect's cause is "the window sends the refused change again", try EVERY refusal of that window before filing, not only the one in the question.
- Fast check without two people: add the address in the window, save the same name behind the screen (`H.addAddr`), then click Save (`e2e/tests/62-rename-after-refusal.spec.ts`, HOW=rename|delete|fresh, 1 minute). `fresh` is the control and must save.
- A control that ends "nothing saved" proves nothing until its answer has come: the site needed more than 14 seconds; wait for the answer (45 s), not for a fixed time.
- In search words: rename address after refusal still refused, held changes, later save refused, two browser tabs same name.
#name-already-used #edit-customer #edit-asset #held-changes #two-tabs #control #ship-to

## L0958 — 2026-12-24 — Read the product owner's own message to the developer too: two error messages for one refused save became a defect
- Chris's answers page and PRD v41 said "standard error toast". His Slack message to Dipesh the same minute said more: "one error pop-up, not two" and "one fix should cover both the Ship To and Bill To lists". That made two findings real defects (SV-14862, SV-14863) which I had just settled as "no defect" because the app does it elsewhere too.
- So after any answer from a product owner, read all three before judging: the page, the PRD change, and the message in the channel. "The app does it everywhere" does not beat the owner's sentence about this feature (genuineness gate: C4 true is allowed when C3 carries that sentence).
- In search words: two error messages for one refused save in Edit Asset, false Not found after leaving, product owner's Slack message to the developer.
- Edit Asset shows two error messages for one refused save, always: "<reason>" and "Failed to save asset." (`ship-to/e2e/tests/61-asset-refusal-popups.spec.ts`).
#product-owner #slack #genuineness #two-toasts #not-found #ship-to #bill-to

## L0959 — 2026-12-24 — Creating a new test in the TMS from a script
- `POST /sections/<section>/cases` (not `/cases`, that is 404); body without project and section. Worked example with steps and expected results side by side: `ship-to/run70/new_case_rename.py`. The new test is only in the library; ask before it goes into a run (Rule 158).
#tms #create-case #route #ship-to

## L0960 — 2026-12-24 — Checking all Staging "before" records in ten minutes, and what a QuickBooks export that ends on "Choose your company" means
- All 16 tests' records are there with the same numbers, states and totals: `ship-to/stg/before-records.json` (the list), `e2e/tests/63-staging-before-records.spec.ts` (ShopView, read only, 25 s per location: ST_WORKPLACE="Heavy Duty" / "Goku"), `64-staging-before-screens.spec.ts` (the estimate's Finance tab, the AccountingHub invoice through the "Invoice #" filter box).
- **A QuickBooks export without `qbo.currentcompanyid`, taken on Intuit's "Choose your company" page, is still good** (L0934 said it is not): start `testing-tools/qbo/serve.mjs`, then `company.mjs "STAGING Canada"` picks the company, no password. Look records up with `names.mjs "<customer or number>"`; when it answers with the home page text, search the document number instead.
- A three-line site export from the QA lead = `sv_sso_session` (64 characters) · PHPSESSID (32) · long token; only the first is needed.
- **Company switches of both sites side by side:** `GET /api/organizations/settings` (test "settings" in spec 63). Staging 24 Dec: requireReview, requireMileage, requireVendorInvoiceNumber all off; the test site has all three on. Internal Work Orders on at Staging.
- In search words: check that the before records on Staging are still there for release day, QuickBooks choose your company, compare company settings Staging test site.
#staging #before-records #quickbooks #sign-in #settings #ship-to → L0934

## L0961 — 2026-12-24 — "Hover shows nothing in my browser" was my mouse on the wrong spot: tooltips DO show headless
- Earlier the same day I hovered the middle of the Bill To label box and got no tooltip, and wrote hover off as not testable. The tooltip hangs on the NAME itself: find the smallest element whose text (or input value) is the name, move the mouse in steps onto it, wait 2 seconds (`ship-to/e2e/tests/66-long-name-hover.spec.ts`). Bill To then shows its full name; Ship To shows nothing (SV-14859 step 2). Always hover a control that must show one.
- "Rest the mouse pointer on the name …" is now an engine step (`e2e/rules21.ts`), with "ends in …" read from the element's own style.
- **Test site sign-in ended 24 Dec 15:27 UTC although a new one had come at 15:01:** the "new" test-site value was of the same Google session. The Staging value of the same message opens the test site too. Try every value he sent before asking for another.
- In search words: tooltip does not show headless, hover full name, sign-in ended early, Staging sign-in works on the test site.
#hover #tooltip #headless #long-name #sign-in #ship-to

## L0962 — 2026-12-24 — After an answer from the product owner or a new ticket: sweep ALL tests for old notes, and look for another session's check
- After Chris answered questions 53-59, nine tests still said "Question N is with Chris Ward", and C10006555 excused the very message that SV-14863 is about, so no test would show the fix. Sweep the run's tests for `question \d+ is`, `released when`, `does not fail this test`; every ticket needs a test that FAILS until it is fixed.
- The build verification session had listed 28 tests at 15:13 UTC in its own notes (`origin/claude/build-verification-setup-aieu36`, `build/ship-to-bv/FINDINGS-2026-12-23.md`); nobody sent them here. When he speaks of "the review" and no list is known: `git fetch origin`, then the newest commits of the other branches.
- A version number alone does not say "not corrected": compare the wording, or `updated_at`, with what was meant to change.
- **Moving a test to another folder:** `POST /cases/{id}/move` with `{"section_id": N}`; a PATCH with section_id answers 200 and moves nothing. The run keeps the test's own folder name, so `run70/items.json` tells where it belongs. The version number does not change.
- In search words: move a test case to another folder in the TMS, corrections from the review not in TMS, old question notes in tests, 28 listed tests.
#product-owner #old-notes #review #other-session #tms #ship-to

## L0963 — 2026-12-25 — The status page's defect list was a hand-kept file: a refresh could show an old ticket status
- `build/ship-to/report/make_status_csv.py` read the tests live but never Jira; `ship-to-tickets.csv` was edited by hand. On 25 Dec SV-14862 was In Progress in Jira while the file still said Open. The script now reads status and title of every listed ticket live, prints `CHANGED`, and stops (file left as it was) when Jira cannot be read. Only a NEW ticket's row is still added by hand.
- The Bill To script (`build/bill-to/report/make_status_csv.py`, dictionary TK) is still hand-kept: read Jira live before using it again, or copy the block from the Ship To script.
- For every refresh: run the script, upload whichever CSV `git diff` shows changed, then stamp the time. Never stamp "checked now" on data that was not read now.
- In search words: status page shows old ticket status, defect list not live, hourly refresh Jira status.
#status-page #jira #hourly-refresh #ship-to

## L0964 — 2026-12-25 — Prepare the retest while the fix is in Code Review; and the "QA env is sleeping" message when the connection is cut
- Nikola's note on SV-14862 listed what each kind of refused save shows before and after his fix. Running all of them on the old build first (spec 67, refusal made in the test browser with page.route) gave the "before" and proved the check can see two messages; after the fix the same table must read 1 everywhere. The row that was already 1 (422) must stay 1: a fix that removes a message can remove the only one.
- New Asset sends no save without Contact and Make: count the requests; 0 requests = the row proves nothing.
- With the connection cut (route abort) a QA branch shows its own "QA env is sleeping" message and leaves the page: test-site only, never a product finding (known since L0646, L0690); run that row last and leave the message out.
- Read the assignee live too: a ticket assigned to one developer can be taken by another (SV-14862 moved from Dipesh to Nikola), so "waiting for Dipesh" was wrong for a few hours.
- In search words: two error messages asset save refused, retest while in code review, QA env is sleeping message, who holds the ticket.
#retest #code-review #refused-save #qa-env #assignee #ship-to

## L0965 — 2026-12-25 — Hover box missing because the New Line window opens by itself, and other things that looked like a fault on a new version and were not
- **"The box does not show" (2 of 5 runs):** a work order WITHOUT a line opens the app's own New Line window a moment later; it covers the card and closes the hover box. Give the work order a line, or expect the window. Tell-tale: `document.activeElement` sits in `select_line_canned_line`.
- **After Escape a Ship To field stays active:** the name is highlighted and shows no "…" until a click elsewhere (an active text field never draws "…"); Bill To keeps its "…". Not a fault, but a test step "looks as before" must say "then click an empty place on the page".
- **A restricted user's page lands on "Environment Sleeping"** when the location is one the user is not set up at (all requests 403, then the blocked sign-out). Run with ST_WORKPLACE="South Dallas".
- **Names with a run number are longer than the test's own names:** the list cut a special-character name that fits in the real test (test 72). Judge cut-off text with the test's exact names.
- **Six to eight browsers make this test site answer in ~20 s per save:** "field still reads the old value", "no invoice", "payment window missing" were all late answers. Two or three lanes; repeat a miss alone before believing it. Pausing a running batch: `kill -STOP` on its xargs, `-CONT` to go on; `-USR2` takes one lane away.
- **A list read by a script may stop early:** 505 taxes, the app lists all (test 76), my reader stopped scrolling.
- In search words: hover box missing New Line window, name highlighted after Escape, slow test site false failures, pause a running batch.
#retest #new-line-window #hover #escape #slow-site #qa-complete #ship-to

## L0966 — 2026-12-25 — Read the requirements page again whenever tickets come back: version 42 had arrived a day earlier unseen
- The Ship To page moved to version 42 on 24 Dec 15:35 UTC (one rule: every Create Invoice click while offline shows the message again). Found only when all tests were checked for old wording. `https://shopview.atlassian.net/wiki/api/v2/pages/1044676610?body-format=storage&version=N` gives any version: compare the texts, then find the tests by the words of the changed rule.
- An unseen change is the usual reason for a rule without a test: the build already had it, no test covered it.
- In search words: requirements page new version compare two versions, PRD version changed unnoticed.
#prd #versions #coverage #ship-to

## L0967 — 2026-12-25 — A ticket passes QA in one command: post the comment and move it to QA Complete (`qa_pass_ticket.py`)
- `testing-tools/qa_pass_ticket.py <spec.json>` posts the Passed comment with pictures, moves the ticket to QA Complete, sets the label and reads back; it refuses a ticket that is not Ready for QA or Testing QA.
- The spec names key, site, build, date, intro, checks (each ends with "(Picture N)") and pictures; `--dry` shows the text and runs the comment gate. Every check needs its own picture: a claim shown by another check's picture was split off and photographed first.
#qa-complete #ticket #comment #jira

## L0968 — 2026-12-25 — After rewording tests run `gaps.sh`: it lists every step the scripts can no longer follow
- Nine Ship To tests reworded on 24 Dec had a step or a line without a script rule ("STEP 5 no rule"); it came out only when all passed tests were run again. `build/ship-to/e2e/gaps.sh 01,02,…` (30 s for all sections, after `make_cases.py` from fresh texts) prints them; Rule 169 is met only when it shows no new gap.
#playwright #reworded #rule-169 #gaps #ship-to

## L0969 — 2026-12-25 — The New Line window opens AGAIN after it is closed quickly; run a corrected text literally before writing it
- On a work order without lines the app opens "New Line" by itself 3 to 12 s after opening. Closed with its X within ~2 s it opened a second time 2 to 7 s later (2 of 2 rounds, and in 4 of the first literal runs); closed after 5 s it stayed closed (2 of 2). So a step says "close it with its X, each time it opens". Probe: `build/ship-to/e2e/tests/78-new-line-window.spec.ts` (DELAY, N).
- A script hides such gaps by closing the window itself. `ST_LITERAL=1` makes the Ship To runner do only what the steps say; the notes name a window "no step so far mentions".
- A fresh reader given only the texts found real gaps no run shows: the phone card opened by the script's own tap, a location switched silently at "Sign in as a user who can reach the other location", a set-up script "named in the setup notes" that a tester cannot find.
#ship-to #new-line #literal #rule-173 #reworded

## L0970 — 2026-12-25 — Prepare a Staging run before the feature is there: rehearse the set-ups, save "before" as text, and one location can stand for several
- **Rehearsal without the feature:** `ST_NOSHIP=1 ST_PREONLY=1 SITE=staging ./lanes_new_tester.sh pre "<ids>"` (Ship To) answers every Ship To call with a stub and stops after the preconditions; a set of ~135 tests covers every kind of set-up sentence, 20 minutes. It found: no location without a tax, a test that needs a location without QuickBooks, nothing else.
- **"Before" as TEXT, not only pictures:** `tests/82-release-day.spec.ts` MODE=save reads the release-day screens and PDFs into `stg/release-day-before.json`; MODE=check compares after the deploy (SAME / DIFF lines). Making it run before the deploy found that 10005790 could not be followed (its role never sees the Invoices tab; no word how to open the PDF).
- **"Remit Payment To" prints only where the location pays to ANOTHER location** (or a custom address): 7 printed-document tests did not say so and fail for a tester at a location that pays to itself.
- What was judged on one site never counts for the other: `judged-staging.json`, `posted-staging.json`, result folders `st-g…`.
- A wait loop `pgrep -f "x r9a"` inside a command whose own text holds "x r9a" waits for itself for ever: wait on the status file's DONE line instead. `find /` hangs here: never search the whole disk.
#staging #ship-to #rehearsal #before-data #remit-to #apar

## L0978 — 2026-12-25 — QuickBooks "before" values as text for every document and customer, compared by one command after a release
- `testing-tools/qbo/before.mjs save|check "<company>"` opens each document by its own number (`/app/invoice|creditmemo|check?txnId=`; a Canadian cheque is `check` too) and each customer (`/app/customerdetail?nameId=`); list `ship-to/stg/qb-before-list.json`, values `qb-before.json`. A later release: another list with `DOCS=`.
- A customer's number (`nameId`) is in the data an invoice page loads ("nameId" in Canada, the "id" beside the customer's name in the US); the Customers page and the top search box do not give it in this browser. The customer page reopens on the tab used last: click Transaction List first.
- One tab at a time: four at once all time out. The cheque shows the bank balance: leave it out of the comparison.
- Before saying "ready", look also for the users, roles and parts a test names, not only its records (spec `92-before-users`).
- #quickbooks #before-after #release-day #staging #ship-to → L0934, L0977, L0970

## L0977 — 2026-12-25 — "Start unattended" needs live sign-ins: check BOTH before saying ready; a machine restart kills the kept QuickBooks browser
- The Staging sign-in ends about 24 h after it was MADE (24 Dec ~14:52 → 25 Dec ~14:52 UTC), not after it was sent; the hourly check said "alive" two minutes before the end. Asked to run by myself later ⇒ work out the end and ask for a fresh one from a private window at once (`sso_required` = ended, `not_authenticated` = alive).
- The kept QuickBooks browser (port 9333) was gone after the machine restarted ~13:00 (`uptime`); the saved session was refused 2.5 h later. `testing-tools/qbo/alive.sh` starts it again from the last saved session and says alive|ended; the hourly `ship-to/stg/shipto_on_staging.sh` prints it.
- **A QuickBooks export taken on Intuit's sign-in page (no `qbo.tkt`, no `qbo.currentcompanyid`) is NOT bad:** it stops at "Choose your company"; pick the company there (`qbo/check.mjs`, used by `alive.sh`) and it is signed in. Corrects L0934 step (2). Do not ask him again before trying this.
- A script that starts a kept program in the background must close that program's output (`(…) > /dev/null 2>&1 &`): otherwise a caller that reads the script through a pipe waits for ever (the hourly check hung after the 16:21 restart; proved fixed by killing the browser and running it again, 32 s).
- QuickBooks signs an idle browser out after about an hour: `serve.mjs` now opens the home page again every 15 minutes. After a restart kill the old `node serve.mjs` too (it survives its own browser).
- **A QuickBooks sign-in cannot be kept over an idle wait:** the machine sleeps between scheduled checks (uptime 0 at each one), so the 15-minute refresh does not run and the session ended after 4 hourly checks (15:07 → ~19:20 UTC). Ask for it when the testing starts, not hours before; save every "before" value while it is alive.
- #sign-in #staging #quickbooks #unattended #restart → L0934, L0925, L0926

## L0976 — 2026-12-25 — No test case is edited without the QA lead's yes; two rules of the same day removed again
- Rules 174 (every Passed proved by a newcomer) and 175 (words for a new tester, with a report) are gone, tools and guards too. L0971 to L0974 stay as facts about the site, not as orders.
- Rule 176: every edit of a test, also the "Last checked" line, is proposed first, per change: section, words now, words proposed, why. Only the ticket number in front of a title goes on and off without asking (his answer A). `case_edit_guard.py approve --ids … --what … --words "<his answer>"` records his yes; all edit tools stop without it.
- A rule taken from his words is written as small as his words. I turned one sentence into nine clauses and then rewrote 481 tests on the strength of it.
#rules #approval #test-case-edit #guard #rule-176

## L0975 — 2026-12-25 — The test library keeps every version: put any number of tests back to any moment; and do not reword hundreds of passed tests in one go
- `GET /cases/<id>/versions` lists number and time, `/cases/<id>/versions/<n>` gives the full text. `ship-to/run70/versions_all.py`, then `revert_to.py <UTC time> [--apply]`: saves the present text, puts back title, set-up, steps and expected, reads back; run results stay. 486 tests in about 4 minutes.
- The library limits the number of requests: 8 at a time gave cut-off answers and 189 unread; 4 at a time with a retry worked. Never treat an empty answer as "no text".
- Why it was needed: I reworded 481 tests that had already passed, in one go, before carrying the words out by hand. Next time: one test per kind of gap by hand first, show him that, then the others, and only where a tester is really stopped.
#tms #versions #revert #wording #rate-limit #ship-to

## L0974 — 2026-12-25 — Words added for a person are only proved by a person's clicks; "X removes the invoice" was read as the instruction
- My runner makes records behind the screen and skips the added set-up sentences. Its green result said nothing about them. Two kinds were bad: the unpaid-invoice sentence (true, but a description where an order was needed) and "One part sold at $100.00 on it is enough" (the default part source is Vendor and must be received; a stock part must be picked; the line needs a tech story).
- Simplest way to an invoice by hand: work order: New Line, Title, Estimated Time 1, Line Approved, Save & Close, Complete, Tech Story, Complete All Lines, Finance, Mark Reviewed (if shown), Create Invoice. Part sale: Add Part, a part whose Inventory Qty is not 0, Authorize, Pick, Finance, Create Invoice. New Customer Payment: X deletes the invoice, refreshing the page keeps it unpaid (work order and part sale, QA site and Staging).
- A new customer without a contact is not found in New Work Order. Create Invoice on a part sale is grey until the part is picked.
- When he says "on Staging you must …", it waits for Staging; do now only what he asked to recheck.
- Hands in a browser: `testing-tools/newcomer/serve.mjs` + `b.mjs`, bare records with `ship-to/e2e/tests/91-hand-records.spec.ts`.
#wording #newcomer #invoice #part-sale #payment #ship-to

## L0973 — 2026-12-25 — 481 tests got words for a new tester; the report shows other sessions what to add and where; Staging's default tax is HST 13%
- The findings of the readers became 17 kinds of gap; the same words for the same gap, written by script in 45 seconds (six writers side by side), read back, all run results unchanged. `new_tester_report.py` compares before and now and names the kind of gap; use its KINDS list on any suite.
- What Dipesh did on sv13430 (Slack, #fs-bill-to-ship-to 23 Dec and his chat 24 Dec): paid work orders S13430-20918, -20950, -21557 set back to Complete with invoice and payment kept; "Old Canada Texas" address added to Test-SV-13430 Shop A; the tax of "ZZAUTOTEST Spare Location" emptied. Staging needs the same (draft in his chat). The location is made: `ship-to/e2e/tests/87-spare-location.spec.ts`.
- On Staging the company default tax is HST 13% (not GST); `rules09.ts` now puts back whichever tax was the default before. We can change the default ourselves (`orgDefault`), so no developer is needed for that. `tests/88-tax-state.spec.ts` prints the state.
- An approval question to the QA lead that says "once each passes" and his answer "do not run them on the QA branch this time, we do that part on staging" = write now, prove on Staging.
#wording #newcomer #report #ship-to #staging #tax

## L0972 — 2026-12-25 — Wording from newcomers: one proposal script per round on a frozen base; Staging has no old "Complete with a Paid invoice" work order
- `ship-to/run70/edit_1225c.py` reads the texts from `edits-1225/base-c` (a frozen copy), never from `e2e/cases`: once the proposed text is loaded there, a second run no longer finds the old words. It is laid on top of approved wording not written yet (proposed-b). `wording_sheet.py` makes the before/after sheet for the QA lead.
- Sentences that only help a person prepare the records (who makes them, how to make a one-off address, how to leave an invoice unpaid) are taken out before the script rules read the text (`HELP` / `plain()` in `ship-to/e2e/engine.ts`); the saved result keeps the full text, so the corrected-case gate still compares it. `gaps.sh` before and after: no new unread step.
- Searched on Staging (read only, `tests/86-old-complete-paid.spec.ts`): all 318 Complete work orders at Lethbridge and the 200 oldest at Heavy Duty (March 2025 to 22 Sept 2026) have no invoice. So 10005698 and 10006539 need a developer there; 10005594 and 10005906 too. The work order list follows the location in `x-location-id`; the list row's `invoicedDate` is empty for Complete, `/api/work-orders/view/<id>` shows `invoice_id`.
#wording #newcomer #staging #ship-to #rule-157

## L0971 — 2026-12-25 — Before a big run: does a run that is already planned prove the same thing? (the QA lead had to tell me)
- I was re-running hundreds of tests on the test site and had newcomers working by hand there, one hour before the same tests run on Staging anyway. The plan already said "literal mode". Fold a new need into the planned run; now do only what must be ready before it.
- Do not edit a shell script while it runs: bash reads it on the go, and the last part (the tests that switch a setting) was silently lost.
- "--looked" is only for lines I have seen fulfilled on the picture; 10005829 step 2 was covered by the New Line window and was taken back.
#planning #piggyback #staging #rule-79

## L0979 — 2026-12-26 — "You quickly marked 100s of tests as Passed, is that a mistake?" — how to prove a big batch of Passed results in ten minutes
- **`ship-to/run70/audit_passed.py`**: every posted result is live, Passed, names the build, has all pictures; the run behind it has one judged line per expected line, all ok, with today's library text; every quoted word and amount is searched in what the screen gave back. Lines left over are read by eye (they were all "X is not listed" kinds).
- **`e2e/tests/103-audit-rules.spec.ts`** (no browser): the rules that said "ok" without keeping text, and whether their code holds a real check.
- **Planted mistakes are the best proof:** copies of passed tests with 2-3 wrong expected words each (`cases/91.json`, never posted) must come back not ok, and only on those lines: 9 of 9 were caught. Say this result to the QA lead in plain words.
- **Look at 16 random screenshots in full size**, not only at small contact sheets.
- **Two posting jobs at once lost nine lines of the record** (`posted-staging.json`), and a job cut off by a time limit left one result with 3 of 7 pictures and later a second result: post in the background with `run70/post_all.sh`, the record is now written under a lock.
- **A sentence part in brackets between an address and "with Taxes" was not read**, so the 0% tax was missing and the test failed by my own set-up: `SECT=all … tests/105-parse.spec.ts` lists every address tax my reader misses; run it whenever tests are added.
- #audit #passed #false-pass #planted-mistakes #posting #ship-to → L0934, L0974


## L0980 — 2026-12-26 — Ship To on Staging, second half: four traps when a big batch is posted from pictures
- **A page can show a key nobody pasted.** ShopView's API Documentation page remembers the last key and shows it in "Token" and in the example, also in a test that sends no request. A key of the (now gone) test site got into one posted picture (10005781, 23 Dec). `e2e/rules16.ts` hides anything that looks like a key from the moment the page opens (a timer, not a MutationObserver: that one loops for ever with the page). Look at every contact sheet at reading size for keys before posting.
- **Pictures of another site's label:** `rules19.ts` wrote "Ship To test site" on the request table; it now names the site it runs on.
- **QuickBooks US invoices are taller than Canadian ones:** the totals lie at 1260-1400 px, so `TALL=1560 node full.mjs …`, or the mark is drawn below the picture. Tax labels differ per company ("some name @ 5% on", "Select tax rate", "See the math"): `run70/qb_fill_staging.py` reads and compares every number and refuses when one is missing.
- **A $0.00 invoice is Paid at once:** New Customer Payment then lists nothing and "Make Payment" stays greyed out. A long name in a test's own data matters for wrapping: `ST_STAMP=none` runs a test with its names exactly as written.


## L0981 — 2026-12-26 — Ship To on Staging, the end: reply to Stefan, a new Staging build during the run, and five traps
- **Staging got a new build in the middle of the run** (v26.52.3-96e24f7 → 6122ad8, ~14:12 UTC). A result must name the build ITS OWN run saw (`app-version` in the run's log), never the one read at posting time. Read the commits between the two builds and repeat only what they touch; sections 21 tests need `ST_NEW18=1`, design tests their own runner.
- **A real reply under a Jira comment:** POST …/issue/<KEY>/comment with `"parentId": "<comment id>"` works with his key (`ship-to/run70/reply_stefan.py`). Pictures for a comment: caption lines ABOVE the picture in 27 px with a number on the box (`reply_stefan_pics.py`); annotate_v2's gutter text is unreadable on 3000 px sources.
- **"This section could not load" on New Payment** was `net::ERR_TOO_MANY_RETRIES` on one style file of MY connection (six downloads by hand were fine): the page is loaded again and the tick is lost, so tick again; `NETLOG=1` in spec 41 prints it. Not a product fault.
- **The test system answers "too many requests" without "data"**; read as "no results" the status page fell from 506 to 449 Passed. `make_staging_csv.py` and `fetch_run70.py` now wait and ask again.
- **"An invoice of an earlier day" in one sitting:** `e2e/tests/111-earlier-day-seeds.spec.ts` (Invoice Date typed on the Finance tab, payment with the same date), then spec 41 FLOW=refund / apply CDAY=… / reverse, then run.spec with ST_CREDIT_DONE=1. The Payment Date field takes "Dec 24, 2026", not 12/24/2026.
- **"Quebec" typed without the accent finds nothing** in State/Province, in the customer's own address too (older field): existing behaviour, not Ship To (`114-quebec-typed.spec.ts`).
- **An oddity explained away is a missed defect:** the broken phone number was in my own QA picture of 23 Dec, waved through as "this run's name is longer" (Rule 178).
- #staging #new-build #jira-reply #annotated-pictures #payment-window #rate-limit #sales-tax-report #ship-to → L0980, L0946


## L0982 — 2026-12-26 — Rule 180 (no fixed values in test wording), and a new wording is only true for the user the test names
- **Rule 180**, his words: "nothing hard coded unless required with a genuine reason".
- **Run a new wording as the user the test names, not as admin:** in 10005790 the invoice's number is a link only with 'Work orders → View'; as admin the step looked fine. `e2e/tests/115-role-add.spec.ts` adds one permission to a role and reads it back; `116-invoice-row.spec.ts` shows what a row offers that user.
- **A switch in the preconditions must really be on in the script:** rules11 turned the older invoice layout on only for a printout, so 10005867 (looks at the screen) ran in the modern one and its words still "matched". Compare the picture with the sentence ("lines centred").
- **A message that fades needs its picture at once** (part sale page: gone after 6 s): wait for the message, not for a fixed time.
- **An edit script that borrows another script's helpers can lose its own switches** (`A = '--apply' in sys.argv` was set again by the borrowed code): nothing was written and it printed no error; always read back.
- #wording #hard-coded #approval #roles #legacy-layout #ship-to → L0976, L0974, L0981


## L0983 — 2026-12-26 — "Only a developer can make this record" was wrong three times: old-data records made without a developer (Rule 157 amended)
- **A paid work order back to Complete, invoice still Paid** (the "old data" of Chris Ward's question 42): `POST /api/technician-tasks/check-in {line_id}` on a line of the paid work order sets it In Progress, then `POST /api/work-orders/<id>/simple-complete {}` sets it Complete; then `DELETE /api/technician-tasks/<record>` (answers 500, but the record is gone and the status stays; clocking OUT instead would set it back to Paid). `ship-to/e2e/rules30.ts` (`backToComplete`), run with `ST_OLDWAY=1`. One person can be clocked in once: two tests take turns. The work order's page shows no Start button when it is paid, so this is not possible by clicks.
- **A location with no tax of its own:** save the location with a new tax and, about 0.7 s later (the save takes ~4.5 s), delete that tax: the delete does not see the unfinished save. The location then points at a tax that no longer exists, and the app uses the company's default tax. `tests/118-no-tax-location.spec.ts` MODE=empty / back; worked at the first try.
- **A saved Ship To address with a State/Province outside its country** cannot be stored by any way in the code (create and change use the same check; no import, no merge writes it). Shown by changing one word of the server's answer in my own browser (`page.route`), said openly; needs his yes (171).
- **How it was found:** read EVERY place in the app's code that writes the state (`grep "setStatus("`), not only the place that refuses it. `git worktree` of ShopView/shopview at the site's own commit (develop = Staging's build) in one minute. The first look on 11 and 24 Dec stopped at the refusal and asked a developer.
- **A Slack message sent through the connector can be changed with his own key** (`chat.update`, `blocks='[]'` removes the "Sent using" line): `slack_as_him.py edit`. DELETING it is refused (`cant_delete_message`): say so, take the request out with an edit, he deletes it by hand (three dots → Delete message).
- **A tax list search** in Settings → Taxes shows "No taxes match the search" as good proof that a tax is gone (the plain list is 322 long).
- #blocked #old-data #developer-record #clock-in #paid #complete #tax #location #race #ship-to #bill-to → L0798, L0940, L0972, Rule 157


## L0984 — 2026-12-26 — A fix marked "Ready for QA" lives on its own test site: SV-15020 retested in half an hour with the Staging sign-in
- **The Staging sign-in works on a ticket's test site** (`sv15020.qa.shopview.com`): copy `/tmp/qa-cookies/staging-sso.txt` to `sv15020-sso.txt`. The older test-site sign-in had expired; no new one was needed. Site address = `sv<ticket number>`; the version it shows can be the same as Staging's when only the server part changed (look at the branch: `git fetch origin <branch>`).
- **A fresh test site has no location that pays to another one**, so no document prints three address boxes and no Ship To banner: `ship-to/e2e/tests/122-remit-elsewhere.spec.ts` makes one, `121-…` lists them.
- **That site is small:** four test windows at once made it too slow (nothing finished in 2 minutes); two at a time, each test about 90 s.
- **An added stamp changes text-length tests:** with names 5 characters longer the address took a third line, with the exact names two. `ST_STAMP=none` plus `ST_SWAP` (one digit changed) keeps the length and avoids "name already exists".
- **Read what the fix touches and test every document it changed** (five templates here: extra cases in `e2e/cases/98.json`, batch print `tests/123-batch-pdf.spec.ts`). Pictures before/now: `run70/pics_15020.py`; comment: `run70/comment_15020.py`.
- #retest #ready-for-qa #qa-site #sign-in #banner #pdf #ship-to → L0939, L0978, L0983


## L0985 — 2026-12-26 — Regression check before a release: do the same steps on Production and Staging and let a script compare the words
- **How (reusable for every feature):** one spec per area writes what each screen and print says into `<site>/<key>.txt` with numbers, dates and stamps blanked (`ship-to/e2e/reg.ts`: `rec`, `put`, `money`), the same `BT_STAMP` on both sites, then `ship-to/regression/regdiff.py <prefix>` lists only what differs. Ten areas, 100+ screens, 50 minutes. `run.sh prod` signs in on Production (one lane only: a second sign-in ends the first; shop "Truck Hill 1").
- **What always differs and is no fault:** shop name and address, disclaimer, Production's automatic $50 fee, pricing tiers, payment link, AccountingHub (Staging greys Reverse out). `regdiff.py` drops most of it.
- **Own risk list from the exact code change** (`git diff <before the merge> <the merge>`), two readers (server, screens) told that `/home/user/shopview` on disk is older: read with `git show <commit>:<file>`.
- **A slow or lost click is first checked on the other sites:** Edit Customer saves in 5-7 s on Staging, 1.0 s on Production, 0.3 s on sv15020 with the SAME Ship To code, so Staging itself is slow. Save pressed within ~0.5 s of opening Edit Customer does nothing, on Production too.
- **Old faults found on the way** (Production too, so no Ship To defect): picking an address suggestion in Edit Customer empties the Website field.
- **Sentry (monitoring) lists server errors per version:** `search_errors` with `release:<commit>-develop` shows in one call what is new since a deploy.
- **"Require Review" is on in Production:** `tests/133-reg-prod-setup.spec.ts` MODE=on / back switches it off and back.
- #regression #production #staging #compare #release #ship-to #sentry → L0898, L0979, Rules 121, 143


## L0986 — 2026-12-26 — An old fault found on the way: prove it is a bug from the first requirement and the developers' own tests, then file an ordinary Bug (SV-15043)
- His order: "First verify if the defect is really the defect ... then file the defect for any issue you verify to be a real defect".
- **Where the rule for an old screen is written:** the 2023 tickets that built it (`SV-1467` New/Edit Customer, `SV-1493` address search), and the names of the app's own automated tests (`git show <commit>:app/src/utils/tests/autocomplete.spec.ts`: "fills only the address fields when an address suggestion is picked").
- **Proof set that answered every doubt:** hand-made record, prepared record, a control (address typed, not picked), the stored value read back, both sites, the sister window (Edit Vendor).
- **Filing through his own key:** `ship-to/run70/tickets/website-lost/file_bug.py` (type Bug, Product Area `customfield_10153`, QA Assignee `customfield_10385`, pictures attached then put in the text, Chris mentioned at the top, refuses a second ticket with the same title).
- **Not 100% sure means not filed:** the reasons stand in `run70/DEFECTS-FILED.md`.
- #bug #production #customer #vendor #website #address-suggestion #genuine → L0809, L0985, Rule 140


## L0987 — 2026-12-27 — sv13755: every new version sets the Shop Id of all locations to 13755, and other facts of the Technician Production test site
**Tags:** #shopview-app #test-execution #sv13755 #technician-production
- Every new version put on sv13755 sets the Shop Id of ALL locations to 13755; set them back with `e2e/tests/21-shopids`. The report may keep an answer for 30 seconds. Messages at the bottom go away about 7 seconds after they come. The clock-out window's button reads "Clock out", not "Clock Out". A clock-in keeps its seconds although Edit Timesheet shows minutes only, so "exactly 2 hours" can read 1.99.
- Phone width: Reports in the phone menu opens Timesheet Activities; the list of reports is behind the small list icon beside the title. At 900 px there is no top menu either.
- Far-apart time zones (Kiritimati, Pago Pago): the dates differ by one day from 12:00 to 09:00 UTC; make the data and run in one stretch, browser on the first location's zone.
**Lives in:** `build/technician-production-run/` (RESUME, FINDINGS, QUESTIONS) · `build/SITE-FACTS.md` (sv13755).

## L0988 — 2026-12-27 — Playwright: a browser tab in the background makes every click slow (bringToFront), and the location button in the name menu has its name cut ("Service Cent..", use select_location)
**Tags:** #playwright #test-execution #mistake-corrected
- Extra browser tabs: a tab in the background almost stops, each click took about a minute. `page.bringToFront()` before every step and after opening other tabs.
- Switch location by script: the location button in the name menu cuts a long name ("South Dallas Service Cent.."), so never find it by its words; use the field `data-test-id=select_location` (`switchLoc` in `build/technician-production-run/e2e/steps.ts`). The admin's present location is shared by every browser signed in as admin, so another lane can change what the menu shows.
- Read a page only when its content is there: the Finance page shows "Total Hours" at once while the invoice is still loading; wait for a dollar amount and no spinner.
- A set-up step that is refused must stop the test. One result was posted although the credit of its set-up was never issued; it was corrected with a new run and a new result (10006236).
**Lives in:** `build/technician-production-run/e2e/`.

## L0989 — 2026-12-27 — An invoiced work order with a line never marked Complete, and a labor fee that belongs to no line: states the app refuses to make today; look in the old records
**Tags:** #shopview-app #old-data #unblock #technician-production
- Invoiced work order with a line never marked Complete: every path takes the job's lock (create invoice, change line status, add a line), so doing two actions at once does not help either. The site's old records are searched for them with `e2e/tests/27-old-open-lines`: of about 5,700 old invoiced jobs exactly one has it (S3-15213, Fort Worth Fleet Center, 15 May 2026, line "Change air filter").
- A shop feature that only developers can switch on: in my own browser, add it to the answer of `/api/organization/feature-flags` (`e2e/tests/32-own-switch`); say so in the result and ask the QA lead whether it counts (Rule 171).
- Test sites: when the connection is lost, the browser jumps to the "Environment Sleeping" page, so messages about a lost connection are tested on Staging (`e2e/tests/29-offline`).
- Labor fee that belongs to no line: the app deletes the fee with its line, and a fee on a declined line is not billed (`e2e/tests/25-declined-fee`). CORRECTED the same day: there is a way, see L0990.
**Lives in:** `build/technician-production-run/FINDINGS.md`.

## L0990 — 2026-12-27 — A labor fee that belongs to no line CAN be made (corrects L0989): fee on an extra $0.00 line, invoice the job, delete that line with "delete several lines"
**Tags:** #shopview-app #old-data #unblock #technician-production
- Way (first found by the build session for 10006255; `technician-production-run/e2e/tests/38-loose-fee`): flat labor fee on a third line of $0.00, all lines Complete, Create Invoice, then `POST /api/work-orders/lines/delete-lines` for that line: it does not ask whether the job is invoiced. The fee stays on the invoice and belongs to no line.
- Seen: $300 + $100 with a loose $40.00 → $330.00 and $110.00 (S13755-20509, TP S4); $100 + $100 finished on two days with a loose $25.01 → $112.50 and $112.51 (S13755-19935, TP Two Days).
- Before "cannot be made": search the OTHER sessions' branches for the same shape of record (`git grep` on origin/claude/build-verification-setup-aieu36); the answer stood there since 26 Dec.
**Lives in:** `build/technician-production-run/FINDINGS.md`.

## L0991 — 2026-12-27 — Chris Ward's question page for Technician Production, and how to add a question and tell him
**Tags:** #po-questions #slack #technician-production
- The page is https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci (titled "Work order and schedule questions", ours): documents `questions/qNN` (n, area, story, title, stem, options with rec/why, context, where, held_cases, held_keys, pictures, waiting), his answers under `answers/<his id>/log`. The older page "Technician Production Questions" (6HCMHCFFWkU4b55BPe3gmh, 6 questions) is answered and closed.
- Look at Production first (Rule 146), write the question with ArtifactData `set`, read it back, then the Slack message in his DM with `slack_as_him.py send U0ATN28NV71`, with the link and HOW MANY questions wait. Questions 32 and 33 were added on 27 Dec; 27 waits for Nikola.

## L0992 — 2026-12-27 — A test site that answers "quick-login HTTP 403/302" is asleep, not signed out; and a wording change is checked against the writing session's step rules BEFORE it is shown
**Tags:** #access #qa-site #wording #mistake-corrected
- `Could not sign in … HTTP 403` on a test site while Staging still answers 200 with the same sign-in = the site sleeps; `node build/testing-tools/wake_branch.mjs <branch>` and one to two minutes.
- Production has one session per user: two scripts at once with the same account throw each other out (empty answers); run them one after the other (`technician-production-run/e2e/run_prod.sh`).
- My wording table of 27 Dec held steps with two actions ("Click the Date Range chip and click This month"), a "For example:" in the set-up and a title that no longer fitted: all against the writing session's rules (one action per step with one result). Read their step, set-up and title rules in full before showing him a wording (Rule 177), not only the words of the change.

## L0993 — 2026-12-27 — A filter with many choices: leave ONE ticked out of 100+ and reload the page; the page address travels in a header and the server refuses it at 8 KB
**Tags:** #reports #filters #defect-hunting #newcomer
- Technician Production writes every UNTICKED labor rate and technician into the page address (60 characters each) and the app copies the address into the `X-Current-Page` header of every request. From about 108 left out, opening or reloading the link answers 400 (414 at 141); from about 135 the report itself says "Something went wrong loading this report". On a QA site a false "QA env is sleeping" page follows. Other reports stop at 50 picked values since SV-9478; the "all ticked, store the unticked ones" filters are left out of that limit (`countsTowardCap: false`).
- My scripts passed every filter test because my test user saw few rates. A newcomer reading and clicking the texts by hand with the full admin user found it in minutes. For every report filter: one run with a user who sees ALL choices, one left ticked, then reload.
- Prove it in the browser with CDP `Network.responseReceivedExtraInfo` (the page hides the real status behind a CORS failure); the same call sent without the header answers 200. Opening four such pages at once hits the report's own limit of four and gives a false 400: open them one after another. Scripts: `technician-production-run/e2e/tests/41` to `44`.

## L0994 — 2026-12-27 — New Timesheet window crashes when a name is typed into Select Staff before the list is open; and what the X of New Customer Payment does
**Tags:** #timesheets #crash #invoices #scripts
- Reports > Timesheet Activities > New > Select Staff: letters that match NO listed name crash the page ("Something went wrong loading this section"), list open or closed, on Production, Staging and the test site; letters of a listed name are fine. Already reported: SV-12503 (Ready to Fix). Proof: `technician-production-run/e2e/tests/48-no-match`.
- My mistake: I told the QA lead "it crashes before the list is opened, no ticket found". The first search looked for the words "New Timesheet" and read the first 15 by date; the cause was guessed from one try. Before saying "no ticket" search by the screen (summary ~ timesheet, Bugs) AND by the message text; before naming a cause try the opposite case (a name that exists).
- Finance: "Mark Reviewed" first, then "Create Invoice" opens New Customer Payment. Its X takes the invoice back; Escape or leaving it open keeps the invoice (`tests/46-payment-x`). A test that has the tester click "Create Invoice" must say: leave that window open.

## L0995 — 2026-12-27 — Completeness check: was every test of the run tested on Staging or the QA branch? Read each newest result, not the Passed count
**Tags:** #tms #reports #completeness #staging #qa-branch
- `python3 build/testing-tools/where_tested.py <run> <site word…>` reads the newest result of every test (about 30 s for 500) and lists: not Passed, naming another site or none, no picture. Run 70: 519 of 519 on Staging. Run 90: one Passed (10006378) came from another session, older build, no site address, no picture; run again by me the same hour.
- Skipped = retired tests: their only comment names the QA lead's decision; count them apart, not as "not tested". Run it before saying a suite is done.
- A test done outside the runner is posted by a hand-made `/tmp/claude-0/out/tp-hand0-*/<name>/result.json` (id, item = run item number, build, lines with step/k/exp/st/seen/boxes, one step-N.png per step), then `post_run90.py`.

## L0996 — 2026-12-27 — Technician Utilization is empty: it lists only staff with Billable = Yes (New Staff starts at No), and its Date chip has no "Yesterday"; clocking out from the running time leaves you on the work order
**Tags:** #technician-utilization #staff #timesheets #test-wording
- Reports > Technician Utilization joins staff on `billable = 1` (`DbalTechnicianUtilizationFetcher`). A technician made with Time Clock only never appears ("No record matches these filters"). Set Billable to Yes in the staff window; in my scripts `D.staff[name] = { billable: true }`.
- Its Date chip offers This week, Last week, This month, Last month and so on, plus Today and the calendar: for one other day click the day twice, then Apply. Technician Production does have "Yesterday".
- The first click on the running time in the top bar opens the work order, the second opens the clock-out window; after Clock Out you stay on the work order, so "Reload the page" never brings My Timesheets back.
- A clock-in over midnight: running = one row with yesterday's date and the whole time, also with Date Range Today (Totals count only today's part); after the clock-out one row per day inside the chosen range (6:00 PM to 11:59 PM reads 6.00).
- Proposing words: the writing session wants ONE action per step with one result each. Check `case_edit_guard.py lanes "one action per step"` before drafting, not after.

## L0997 — 2026-12-27 — Retesting a fixed report filter: what to cover, and the location list that draws only 30 names
**Tags:** #retest #reports #filters #scripts #locations
- SV-15044 (one labor rate ticked in a long list) was fixed by packing the unticked ids into one short value, in the page address, the report's reads, the lines' reads and the downloads. A retest of such a change covers: the ticket's own steps; a value WITH lines (that one alone + all the others = everything, to the cent); reload; the link in a second tab; two long filters together; both tabs; one technician opened; the downloads; links of the old form; and the earlier filter and download tests once more (82, about 25 minutes in 5 lanes). Script `technician-production-run/e2e/tests/53-one-rate-fixed` (PART=steps, lines, both, old, expand).
- Name at the top right, Change Location: the list draws 30 names at a time. With more locations a script must scroll the list (steps.ts `switchOnce`). With two sessions of the same user open, the field can show another location than the top bar, and picking the shown one changes nothing.
- A name in a downloaded PDF can wrap ("TP-" / "S8-10m Rate-B"): join the lines before saying it is missing.
- `testing-tools/qa_pass_ticket.py <spec.json>` passes a ticket in one go (comment with pictures, Testing QA, QA Complete, label, QA Assignee).

## L0998 — 2026-12-28 — Repeating a whole Staging run on a newer version before a release: how, and the seven false differences
**Tags:** #ship-to #staging #repeat-run #release #scripts #quickbooks
- Scripts in `build/ship-to/stg/repeat-1228/`: main lanes, then the interrupted ones with 2 lanes, then the tests that switch a company setting (one lane), credits, no-tax location, "old way" tests (`ST_OLDWAY=1`), late tests (`ST_NEW18=1`), design, QuickBooks (make, read, tall pictures). `r28.py <list>` compares with the first run and prints only what differs. Main list: 365 tests in about 95 minutes with 6 lanes.
- Differences that were not the product: a dropped connection or a deploy in the middle ("Part of the page failed to load": run again) · a list read while it was still being drawn (look at the picture) · 53 s and 60 s waits under 6 lanes (run alone) · credits of an earlier day already used (make new ones with tests/111 and tests/41) · a second refund on an invoice that is already fully credited gives no new row in the Sales Tax report · a script started without `ST_WORKPLACE` runs at Lethbridge, not Heavy Duty · folders `st-g91`, `st-g92` are the negative controls (last letter wrong on purpose): leave them out.
- The second organization's sign-in ends after two days: `tests/11-second-org.spec.ts` without PHASE signs in again.
- A QuickBooks sign-in does not survive a night: ask for it when the run starts, load it into `/tmp/intuit/qb-shipto-live.json` as `{"cookies": {name: value}}`, stop the old `serve.mjs`, then `qbo/alive.sh`.

## L0999 — 2026-12-28 — The Ship To banner does not print on the invoice at Lethbridge: the location's "Remit To" says "To this address"
**Tags:** #ship-to #invoice #print #banner #remit-to #locations
- **The Ship To banner on the newer invoice layout prints only with Customer + Bill To + Remit Payment To**: the location's "Remit To" must be another location, not "To this address" (Heavy Duty yes, Lethbridge no). The legacy layout prints the banner with Bill To alone. Read-only look at the field: `tests/121-remit-to-field.spec.ts`.
- A printed-invoice test that expects "Remit Payment To" or the banner needs a set-up line about that field (asked as W79).

## L1000 — 2026-12-28 — After Staging testing every fixed ticket gets its own Staging result, not only the test's run
**Tags:** #jira #comments #staging #tickets #ship-to #evidence
- QA lead, 28 Dec: *"the tickets related to those tests are not showing the results from your testig on staging"*. The tickets had only the comment from the test site. So when a feature is tested on Staging: every ticket that was passed on the test site gets a second "→ QA Status: Passed" comment with the Staging link, build, date, the same checks and new pictures. Status, label and fields stay as they are (they are already past QA Complete).
- Tools: `build/ship-to/run70/staging-comments/`: `raw.py` (sheets of the raw step pictures), `pics.json` + `pics.py` (one clear mark per check), `comments.json` + `post.py` (comment gate, his own Jira key, every picture opened, ledger). 16 tickets, comments 84941 to 84956.
- Checks no test of the run covers had their own specs (43, 56, 57, 60, 62, 67, 68, 71, 123, cases 98): run those on Staging too, else the comment claims less than the first one.
- Two false signs: a red message stays on screen for 10 s, so the next try seems to show two (run that row alone: `ROWS=no-connection` in spec 67); a PDF picture in /tmp can be an old one from the test site: look at the location name on it before using it.


## L1001 — 2026-12-28 — A set-up line added to a test shifts the script's numbered set-up steps; "SHIP TO" in history can be the invoice's, not the card's
**Tags:** #ship-to #playwright #test-edits #script-fault #history
- After a line was put in as set-up line 3 of 15 tests ("Remit To"), `P('10005936', 4, …)` in rules20.ts still meant "line 4" and stopped with "Cannot read properties of undefined (reading 'id')". Rule 169 check after any added or removed set-up line or step: `grep -n "'<case id>'" build/ship-to/e2e/rules*.ts` for `P('…', n` and `C('…').step = { n:` and move the number.
- 10007830 (history version, no Ship To expected on the card) failed twice although the card was right: the check searched the whole page and found "SHIP TO" on the invoice preview beside the card. The rule now looks at the card's column only. A failed "not shown" check: look at the picture first.

## L1002 — 2026-12-28 — "Internal customer" box missing from the Edit Customer window on Staging: a test that switches a site setting must put back what it FOUND, not a fixed value
**Tags:** #staging #settings #script-fault #ship-to #release-day #internal-work-orders
- The No Charge set-up in rules11.ts turned "Internal Work Orders" on and at the end always off, although it was on before; from then on the "Internal customer" box was missing from every Edit Customer window on Staging (it shows only while that setting is on). Found only because the before/after check 10005788 listed "Internal customer" as gone. Setting put back on, read back, only that key changed; the script now remembers what it found (`iwoWas`).
- So: read the setting first, restore that value; and at the end of a repeat run compare the before/after checks line by line with the earlier run (`diff` of the "DIFF/SAME" lines), a new "gone" line is looked into before it is called anything.
- Second trap in the same run: a rule for 'Type "…".' meant for the Add Address window also caught the Country field of Edit Customer (10005791); it now types where the cursor is when no address window is open.

## L1003 — 2026-12-28 — Saving a customer takes 50 seconds on a test site: left-over test taxes; every customer, vendor and Ship To save goes through ALL taxes of the company
**Tags:** #staging #performance #taxes #playwright #flaky #ship-to #test-data #cleanup
- The server's `TaxService::updateIsDeletableForAllTaxes()` recomputes and saves every tax of the organization inside the save (customers/change, vendors, locations, Ship To changes that change the tax). Staging had 578 taxes, about 490 made by our tests: one save took 51.6 s with several workers, because the saves also wait for each other's locks. A real shop has a handful: existing behaviour, not a Ship To fault, no ticket. Before calling a site "slow", count the taxes: `e2e/tests/151-taxes-count.spec.ts` (Staging, `GET /api/taxes?pagination[rowsPerPage]=5000`).
- Clean-up (only names that carry one of OUR run codes, `ST-…x1234`; the list is saved first): `151-taxes-count` with DELETE=1, then `152-free-taxes` (deletes our open work orders with `work-orders/delete {work_order_id}`, puts our customers back to the default tax, deletes the tax). A pattern that also matched "ZZ race tax" had to be stopped in time: match only what our own code writes, and grep the repo for the prefix before deleting.
- The hand-over package deletes the taxes a test made (`ST_TIDY=1`, engine.ts finals), so nightly runs do not make the site slower.
- The same run showed a check that was too weak: "The window closes" was accepted while Edit Customer was still open. Now the window named in the step must be gone, a step ends only when every change sent to the server is answered, and polls of 5 s or more get three times the time (they return at once when true).

## L1004 — 2026-12-28 — Making a sentence-driven suite stand-alone for another engineer (Ship To hand-over package)
**Tags:** #playwright #handover #mudassir #portable #ship-to
- `build/ship-to/handover-src/make_handover.py` copies the engine + step definitions + fixtures into `build/ship-to/playwright/`, takes out every machine path (it prints what is left), keeps only the tests in scope, writes one plain spec file per area, README, `.env` loading, `npm run check`, two-part runner (`@alone` tests last). Never edit the output; never rebuild while a proof run uses it. Proof: `handover-src/prove.sh <name> [headed]`.
- Run codes in names must be random and long: four digits from the clock repeated after some nights (names, postal codes "Used before in …", VINs). Six random digits now, and made-up name words get three letters of the run instead of two.
- A line the script cannot check must fail in a hand-over (`ST_STRICT=1`), else it counts as passed. Rules written for one group of tests are switched on per test (`late18`), not by an environment variable the engineer does not know.
- Check a status page with its data in a local browser before it goes live (`report/playwright/try_page.cjs`): a removed calculation had left half a statement and the page was blank in places.

## L1005 — 2026-12-28 — Three causes of an unsteady ShopView test, found by the Ship To hand-over proof run, and the general repair of each
**Tags:** #playwright #flaky #handover #ship-to #bill-to #sign-in #401 #window #google
- **"401 not_authenticated" on the first call of a test, right after a test that worked as another user** (the session cookie is set twice when switching back). 401 means nothing was done, so any call may be asked again: `call()` in `bill-to/e2e/fixtures/api.ts` signs in again in the SAME browser (`relogin`, boot.ts) and repeats once; never while another user is switched on (`s.switched`, roles.ts). Proof with a dropped sign-in: `ship-to/e2e/tests/153-relogin-proof.spec.ts`.
- **A window that just opened can be drawn a second time** (Edit Address over Edit Customer, when the customer's addresses load late). Title once seen is not enough: it must stay for 1.5 s with its Save button (`settled`, st.ts); window titles are asked again until right (`expect.poll`), never read once.
- **Words like "Delete" exist in the window behind too.** While a window is open, `clickText` waits up to 5 s for the words in the front window before it looks at anything behind it; otherwise it would press "Delete" of the CUSTOMER instead of the address.
- **Google's address list:** a helper that closes the list after typing makes the "suggestions open" check pass only when Google is slow. When the step's expected line is about the list, it stays open; no list after 10 s ⇒ type the last letter again.

## L1006 — 2026-12-28 — I went round a slow save by deleting my test taxes and did not report it; Milan and Dipesh did the same day (SV-15078)
**Tags:** #lesson #rule-182 #workaround #defect #performance #taxes #staging #evidence
- Going round it was right, keeping quiet was the mistake: "existing behaviour", "only our test data" and "slow" are facts for the ticket, not reasons for silence. Evidence (times, counts, pictures, version) is saved BEFORE the clean-up, because the clean-up removes the proof.
- The table `build/WORKED-AROUND.md` lists every way round built into the scripts, with its ticket or decision; a row without one is put to the QA lead.
- The clean-up also makes a fix look good that is not there yet: when SV-15078 comes to testing, first make several hundred taxes again (`ST-…x1234` names), then measure.
- Before saying "not reported yet", search Jira by the CAUSE too (merged, left behind, tax refresh): the two red "Not found" messages were already in SV-14886.
- In search words: I worked around a product fault to keep testing; must it still be reported? Yes: product fault, workaround, bypass, went round it, keep testing, reported with evidence, defect the same day.

## L1007 — 2026-12-28 — The site can end every sign-in of the shared Admin user in the middle of a run (401 "session_expired"); a test then starts over once, by itself
**Tags:** #playwright #flaky #handover #sign-in #401 #session #staging #permissions
- 28 Dec ~11:00 UTC: all workers got 401 `session_expired` within a minute, three tests failed. In the same minute the Admin user had one permission more (113 → 114). When a user's rights change, the server drops all of that user's sessions; nobody did anything wrong. Before calling several failures at one moment a product fault, look at the notes "server answered 401" and compare `fe_permissions` of the sign-ins before and after.
- `handover-src/suite.ts` (`written`): only when a 401 with that word was seen during the failing test, the test signs in again (`signInAgain`), takes new names (`restamp`) and runs once more; the log says "SIGN-IN ENDED during …". Any other failure stays a failure at the first try.
- Proof: a copy of the package that spoils the PHPSESSID cookie after 24 seconds; the tests started over and passed.

## L1008 — 2026-12-28 — Can this test be automated, or must it stay manual? 26 tests I had left "for the hand" were all scriptable: the way for each kind (Rule 183)
**Tags:** #playwright #automation #manual-only #handover #ship-to #pdf #double-click #payment #clock-in #rule-183
- "Needs an invoice of an earlier day", done in one sitting (before: ST_CREDIT_DONE and the Payment Date by hand, L0981) (Sales Tax report, 10005760/10005915): make it today and give the PAYMENT yesterday's date (`create-customer-payment` payment_date; in the window type the date in "Payment date"). Not on the 1st of a month: skipped then (`rules32.ts`, `suite.ts`).
- "Needs a second organization" (10005659): one customer stays for ever in "ZZAUTOTEST Second Org"; the test always uses the same run code (424242) so the letters match, and deletes its own customers of the last run first (`rules33.ts`, `tests/158-kept-other-org.spec.ts`).
- "Needs a location without a tax" (10005906): kept location "ZZAUTOTEST No Tax Location" (`tests/118-no-tax-location.spec.ts` MODE=empty); the company default tax is switched for the test, so it runs alone.
- "Paid work order back to Complete needs a developer" (10005698/10006539): the quick sign-in key `tech` is a second person who can clock in; Admin often is clocked in elsewhere (`rules30.ts`).
- "The look of the PDF needs an eye" (10005727/28/31): box corners, border, colours and places are read from the drawing commands of the PDF (`rules34.ts` boxes; page height from "1 0 0 -1 0 <h> cm", not from the first number found). A middle block makes the left column narrower: its city line may go over two lines, same words.
- "Two clicks within a split second" (16 tests): both buttons are pressed in one page script, or the answer of the server is held back until the second click is done.
- "505 work orders" (10007900): made side by side through the API in 3 minutes.
- A check that reads a list or a page ONCE is the usual cause of a flaky test; `again()` in `engine.ts` looks at every expected line again for up to 12 seconds, except where the test is about slowness or no connection.
- In search words: which tests can stay manual, can this test be automated, test cannot be automated, leave a test out of Playwright, automate a double click, check rounded corners in a PDF, invoice from yesterday.

## L1009 — 2026-12-28 — Looking up saved learnings happens by itself now (recall_reminder.py), and three script traps of the Ship To proof runs
**Tags:** #recall #hook #learning #labor-type #location #schedule #tooltip #hover #playwright #rule-184
- **A labor type belongs to ONE location** (`GET /api/labour-types` answers for the active one): a test that changes location must ask again, else "Labor type not found for this workplace" (400) when a line is made. Known since 4 Aug (playbook 030), found out again on 28 Dec: first row of `build/REDISCOVERIES.md`. `ship-to/e2e/jobs.ts` keeps one per location.
- **The hint of an icon does not show although the pointer is on it:** a message such as "Required" appeared above and pushed the icon away from the pointer. `pointAt()` in `ship-to/e2e/st.ts` leaves and points again, up to four times (see also L0961, L0965).
- **On the Schedule, find the appointment by the customer's FULL name:** appointments of earlier runs stand beside it with the same beginning. Take the appointment off again at the end: `GET /api/schedule/board?from=…&to=…` gives the shifts with their work order, `DELETE /api/schedule/shifts/<id>?scope=shift`. Lister and cleaner: `ship-to/e2e/tests/159-schedule-left-overs.spec.ts`.
- **The search was the weak point:** common words in long project files outranked one short playbook paragraph. `recall.py` now weighs rare words, words together in one paragraph, and the learned stores; `prove_recall.py` runs all questions in one process (55 seconds, was minutes).
- `recall_reminder.py` runs as a hook on failures and on his messages; by hand `--text "<error>"` or `--prompt "<words>"`; what it showed is in `.git/recall-reminders.log`; RECALL_REMINDER=0 turns it off.
- In search words: labor type not found for this workplace, tooltip hint does not show on hover, icon moved away from the pointer, clicked the wrong appointment on the Schedule, delete an appointment, saved learning was not found when needed.

## L1010 — 2026-12-28 — A test that passes ten times can fail on the eleventh night: records of earlier runs fill a short list; and Google's address list opens late over the next field
**Tags:** #playwright #flaky #suggestions #left-over #google #address #ship-to #handover
- **Only five suggestions show under Name** (Ship To, Add Address). A typed word that is the same in every run ("counte" for Counter Sale) brings up the customers of all earlier runs, and from the sixth run on ours may be pushed out. `engine.ts` ROOT gives made-up words their own letters per run; a word that must stay as written needs its old customers deleted first (`rules06.ts` dropCounter, `POST /api/customers/delete {company_id}`). When a new typed word enters a test, put it into ROOT (check 28 Dec: "brelvo" was missing).
- **General check before a hand-over:** which lists show only the first few (suggestions 5, search results, hours of the Schedule, one page of a table), and what will stand there after a hundred nights? A test must find its own record by its full name, or clear the old ones.
- **Google's address list can open a moment after the script went on, over City:** the click on City is refused ("intercepts pointer events"). `typeIn` closes the list and clicks again, up to four times.
- In search words: suggestion not shown because old customers fill the list, test fails after many runs, records of earlier runs, click intercepted by the address list, sv-places-dropdown intercepts pointer events.

## L1011 — 2026-12-28 — 24 new Ship To tests done by two workers beside a big run: how, and facts about closed work orders and the tax search
**Tags:** #ship-to #workers #subagents #worktree #closed-work-order #no-charge #internal #reopen #tax-suggestion #toast #screenshots #run-70
- **Working beside a running proof:** `git worktree add --detach /home/user/w24`, node_modules as a link, a written brief (`ship-to/run70/v43/BRIEF.md`), one rule file per worker (rules40.ts, rules41.ts), at most two browsers. The workers write nothing outside; I look at every picture and post. 24 tests: 55 minutes from order to 21 posted results. New tests of a run: `fetch_run70.py` → own section file → `make_cases.py` → `gaps.sh <nn>` shows the sentences without a rule.
- **Posting:** `ST_SITE=staging ST_GLOB='v43a*' post_run70.py 97 --only …`; places the runner does not find are given by hand in `run70/boxes-<section>.json` (shares of the picture width). `ship-to/tools/contact_sheet.py` puts a run's pictures on sheets to look them over (/usr/bin/python3).
- **Closed work order:** `work-orders/view` says display_status "closed", classification "no_charge" or "internal"; ids `button_close_work_order`, `button_wo_invoice_menu` (the Finance three dots, also Reopen), `badge_wo_status`, `badge_wo_classification`, `button_ship_to_locked`. Reopen writes "Work order reopened" and "Invoice reversed" in the log, no tax entry. The green message fades after 5 seconds.
- **Internal customer:** on the screen, ticking "Internal customer" fills "Default Internal Category" by itself (General Internal at Staging) and Save keeps it; only through the server must `default_internal_category_key` be given, else the work orders are ordinary ones. A hint in an order ("also pick a category") was checked on the screen first, so no question was needed.
- **The app's own tax search** is a good control for "Used before" tests: `GET /api/ship-to-addresses/tax-suggestion` (address_1, city, state_or_province, postal_code, country_code) → preselect_tax_id, hint. After a tax is deleted it names the next newest job whose tax still exists.
- **Red "Already saved as …" on a work order** lives about 5 seconds: read the recorded messages, take the picture within 3.
- In search words: test new cases with subagents beside another run, close a work order No Charge Internal, reopen a closed work order log, internal customer default category filled by itself, tax suggestion used before, green box on the screenshot is missing.

## L1012 — 2026-12-28 — Something odd found on the way: search Jira for it FIRST, before a worker or a measurement starts; several workers at once cost a big run its tests
- **"Title is a required field" although the title is typed (New Line, Save & Close straight after typing)** is SV-15094 (Mudassir, 28 Dec 2026): the value is taken only when the field is left (Tab). I had a worker started on it before the search; one search of the message's words found the ticket in ten seconds. Order from now on: words of the message in Jira (`text ~ "\"<message>\""`), then recall, then a worker.
- **Load:** four extra workers beside a Playwright run on screen brought the computer to load 12 on 4 cores; within ten minutes four of 381 tests failed (two lists on grey bars, one page read before it was drawn, one 8 minute limit). While a run of the hand-over set goes, the others use one browser each and at most two of them work at a time.
- **Walking a set-up text by clicks** (ten tests of section 97, "create a work order with one line … mark the line Complete"): the app itself asks for an asset (contact, make), a category that may need the original work order, Approve before Complete, a tech story, a VIN. The spec that does it: `build/ship-to/run70/v43/170-setup-text-8378.spec.ts`.

## L1013 — 2026-12-28 — Which use locks a tax ("Cannot delete currently used tax"), how to measure it with 600 taxes, and two saves at the same moment
- **A tax is locked while** it is the default, or used by a customer, vendor, location, a work order's own (by-hand) tax, or the Ship To tax of an OPEN document (estimate, declined estimate, part sale, one-off address, another location's job). Invoiced, paid, closed No Charge/Internal and deleted documents free a Ship To tax; reversing or reopening locks it again. A tax on a saved Ship To address alone never locks it. A by-hand tax stays locked on an invoiced work order. A deleted customer keeps its tax locked.
- **The list flag is refreshed at the next save, the real delete goes by the real use:** two saves at the very same moment leave a wrong icon until the next save (old code 9 of 10, new code 40 of 40, control 0.6 s apart 0 of 10); a used tax is still refused (400). Old behaviour, no fault of SV-15078.
- **Last-updated date of a tax:** only the public API shows it (`/api/v1/taxes`, `updated_at`), `/api/taxes` does not.
- **Specs:** `build/ship-to/e2e/tests/163` to `172` and `w78.ts`: `165` with N=600 makes 600 taxes in 1.5 minutes and times 15 kinds of saves, `166` walks 89 steps and compares every tax, `172` two saves at the same moment. Pictures for a ticket out of crops with captions: `run70/pics_15078.py`; comment with pictures: `run70/comment_15078.py`.
- **A ticket of the type Task has no "QA Complete" step in Jira** (only TESTING QA, TESTING STAGE, Ready for Production, …): after a pass the comment and the label `QAcomplete` stand, the status stays.

## L1014 — 2026-12-28 — A list that stays on its grey loading bars: how it was looked into, what ShopView does, and the weak spot in our own relay
- **ShopView's code:** the bars of a list (`.q-table--loading`, not `.q-skeleton`) stay only while its request has no answer; after 60 s the app gives up with "The server took too long to respond" (`boot/axios.ts`). So grey bars for less than a minute = no answer yet, and only a recorded request says who is to blame.
- **Our relay** (`build/bill-to/e2e/fixtures/relay.ts`, only in the cloud) left an answer that was cut half-way, or a connection that died silently, hanging for ever. Since 28 Dec 17:20 UTC it ends the browser's side too and asks a GET again on a new connection after 25 s ("RELAY: no answer in 25 s" in the log). Trial without a site: a small server and proxy on the own computer, `node --experimental-transform-types`.
- **In a test:** `H.listReady(x, what, again, …)` in `ship-to/e2e/st.ts` waits for the list and asks again at most twice ("LIST STUCK"); use it for every new list. Measuring: `tests/180-lost-answers.spec.ts`; a lost answer on purpose: `tests/181-lost-answer-proof.spec.ts`.
- **A value noted too early** (invoice total before the Finance tab was drawn) shows up two steps later as "Cannot read properties of null": look at what the earlier step noted, not at the page of the failing step.

## L1015 — 2026-12-28 — Adding new tests to a finished Playwright hand-over set without touching the old ones; leaving a page while a close is still running
**Tags:** #ship-to #playwright #handover #new-tests #close-work-order #taxes-list #trial-package
- **Way that worked (24 tests, 85 minutes, one worker):** new rule files plus one line in `rules.ts`; the test texts in `e2e/cases/<n>.json` with an `area` for each (then `make_handover.py` takes them before the next read of the run); a trial package with only the new tests (`HANDOVER_OUT`), four proof runs from it (`prove.sh n1..n4`, 12 to 13 minutes each with 4 workers); then a look-up of every sentence of ALL old tests in the old and the new package shows whether an old test would now take another step. Last: compare the texts with the live library, build the real folder, run three new and one old test from it.
- **Page:** two entries in `report/playwright/runs.json` (n1 with n2, n3 with n4), rows in `fixes.csv`, `refresh.sh`, upload, batch.
- **Never leave the page of a work order while "Close" has no answer yet**, even when the server already says closed: later requests of that sign-in stayed without an answer (taxes list never loaded, pages opened up to five times). Waiting for the answer ended it in four runs. The server side is inferred, not seen.
- **A tax made seconds ago may be missing in the taxes list:** use the id from the save, ask the list again up to 20 seconds.
- In search words: add tests to the Playwright package, new test not in staging-status.csv, taxes list never loads after closing a work order, no tax found in the list right after making it.

## L1016 — 2026-12-28 — A status page stood empty for the QA lead: its data files were stored with the wrong kind; how to SEE a page before telling him it is ready
**Tags:** #artifact #dashboard #status-page #empty-page #no-data #emulator #refresh
- **What happened:** "The status page is brken and not showing me any data". Four of five datasets of the Ship To automation page had `source.kind: "asset"` and `updated` as a plain text; the page program reads only kind `file` (or call, query, store) and says "sources didn't load". My own local drawing (`try_page.cjs`) used stand-in data, so it could not show the fault, and I had told him the page was final.
- **Every data refresh writes** `{"source": {"kind": "file", "url": "/_blob/<id>"}, "updated": {"at": "<now, ISO with Z>", "by": "Claude"}}`.
- **Before he is told a page is ready or refreshed for the first time:** `build/testing-tools/look_dashboard.py` shows the REAL page with its REAL data documents (dump them with ArtifactData list … out_dir; type files with the claude-artifacts tool emulator_type_files and the skill artifact-emulator). It stops on a wrong kind, a missing file, or "didn't load" on the page; then look at the picture. It found two empty boxes as well ("The last run ended at").
- The page's own error report (`data/users/me/check`) exists only while he has it open; empty = no proof.
- In search words: status page broken, page shows no data, sources didn't load, dashboard empty, artifact not updated.

## L1017 — 2026-12-28 — The whole Ship To run a second time in one evening (545 tests in about 3¾ hours): the ready method, and five traps at its end
**Tags:** #staging #repeat-run #whole-run-again #release #quickbooks #posting #duplicates #ship-to
- **The method is ready to use again:** `ship-to/stg/repeat-1229/` (`a.sh` main lists + QuickBooks, `b.sh` everything with its own method, `tick.sh` one look, `r29.py` compares with the last judged run, `eye.py` lists the lines a person must look at), `ship-to/run70/post_round.sh` (posts while the tests run), `save_round.sh`, `judge_design_r29.py`, `qb_fill_r29.py`, `release_day_r29.py`, `r29_pairs.py` + `r29_hand.py` (before/now pictures and the fifteen hand-written results), own ledger with `ST_ROUND`. Change the round name and the marker file, nothing else.
- **Never post by hand a section that the posting program also posts:** both read the ledger at the same moment; 29 tests carry the same Passed result twice (24 design tests by this, 5 by a ledger that was moved). Fill the judgement file and let the program post; by hand only sections 13 and 20 and `post_hand.py`.
- **10005769 needs a location WITHOUT QuickBooks:** with `ST_WORKPLACE="Heavy Duty"` set for the whole block it stops in the set-up ("not connected"). Run it without that setting.
- **QuickBooks pictures are drawn at single size, all marks are counted at double size:** make the picture twice as large first, or every mark lands beside its thing. A customer with many documents: `testing-tools/qbo/lists.mjs <key>` photographs the whole Transaction List.
- **A mark copied from an earlier picture can miss** when a window has one field more or less (Edit Customer of 10005788): look at every hand-made picture before posting.
- **"the new work order was not found in the list" in one repeat of 10006539** was the list being slow under load: alone it passed.
- In search words: run all Ship To tests again, second full run, the same result is posted twice in the test run, duplicate result, mark beside the thing in a QuickBooks picture, whole transaction list picture.

## L1018 — 2026-12-29 — A speed fix is proved with BEFORE and AFTER on two sites that hold the same amount of data (SV-15078)
**Tags:** #performance #before-after #taxes #qa-site #evidence #sv15078 #sign-in
- **The QA lead's order:** a round that "actually tells us where it was before the fix and where it is now after the fix", with "the same number of taxes on the QA branch too", and before and after pictures. My first comment (28 Dec) only had the "after" with yesterday's Staging times beside it: not enough. For every fix of speed: a site WITHOUT the fix and one WITH it, same company, same amount of data, same steps, same day, and a picture of both the same number of seconds after the click.
- **Result:** 578 taxes; Ship To change 6.6 s before, 0.45 s after; Edit Customer 7.0 / 0.9; seven at the same moment 57.6 / 3.0 s (this is what Staging had: 51.6 s), one of 28 saves got a 502 after 30 s before the fix. With 15 taxes both are fast: the positive control. Nine uses of a tax give the same trash icon on both.
- **Scripts:** `ship-to/e2e/tests/173-before-after.spec.ts` (N=, PIC=), `165` (PART=ab REP=3), `174-same-rules.spec.ts`, `175-tidy-taxes.spec.ts`; pictures `run70/pics_15078_ba.py`, comment `run70/comment_15078_ba.py` (run with /usr/bin/python3). 578 taxes are made in one to two minutes; about 20 minutes in all.
- **A Save click in the first seconds after Edit Customer opens has no effect:** count the time only from the click that really sends the save.
- **One sign-in value opens Staging and every QA site:** when a site answers 401 with its own file, try the newest value of another site (`/tmp/qa-cookies/staging-sso.txt`) before asking for a new one. 302 to sleep.qa = asleep (L0992).
- In search words: prove a performance fix, before and after pictures, same number of taxes, QA site sign-in expired but Staging works.


## L1019 — 2026-12-29 — Preparing the next full round while testing is paused: make the round's files, prove no test is missing, new status page, newest wording in the run
**Tags:** #preparation #whole-run-again #green-signal #status-page #run-version #ship-to #technician-production
- **The QA lead's order:** "Keep the testing paused and wait for my green signal but be ready to do it at fastest speed without missing or skipping anything". So before the signal: words read fresh, scripts brought in line, plan proved, page made, one start command with `--check`; nothing runs, nothing is posted.
- **Ship To:** `ship-to/stg/make_round.py` makes a new round from the last one, `stg/plan_check.py` proves every test of the run is in the plan (549 of 549), `stg/start_round.sh r30 4` starts everything; a test that stands in two lists runs only once, from its own section (`lanes_new_tester.sh`).
- **A run can show OLD words** after another session rewords tests (309 of 443 in run 90): `testing-tools/run_update_versions.py --run N` lists them, `--apply` brings the run to the newest wording and compares every result before and after. It changes no test case.
- **A new status page from an old one:** artifacts tool create_from_type with the Dashboard type (title "Data"), upload the CSV files, then db_write_files with four documents (dash/meta, datasets/tests, datasets/tickets, files/index.html = {"text": page}); look at it with `look_dashboard.py` (run with /usr/bin/python3). Documents kept in `ship-to/report/final/docs` and `technician-production-run/final/docs`.
- **While testing is paused the machine sleeps between messages and QuickBooks signs out after about an hour** (seen 29 Dec 09:59 UTC, one hour after it still worked): ask for the QuickBooks sign-in together with the green signal, not hours before; `round-r30/qb.sh` now waits by itself for a new sign-in and nothing else waits.
- **Before a run starts the scripts go through `ship-to/e2e/typecheck.sh`** (part of `start_round.sh`): the final run lost two tests for a while because a name was used in `rules16.ts` without its import ("tTitle is not defined"); the type checker finds this in 13 seconds, Playwright's own `--list` does not.
- **The kept QuickBooks page takes half a processor with its animations** and a harness background task ends after 2 hours: start it with `alive.sh` (own process) before the reading begins; never hide or reload its page while `qb.sh` reads.
- In search words: be ready for the green signal, prepare the next full run, test run shows the old wording of a test, update tests in the run to the latest version, make a new status page, a name is not defined in a script, missing import, machine overloaded by QuickBooks page.

## L1020 — 2026-12-29 — Technician Production final round prepared offline: 400 of 400 set-ups and steps understood; what an offline proof can and cannot show
**Tags:** #technician-production #preparation #offline-proof #playwright #location-switch #time-zone
- **State and commands:** `technician-production-run/final/README.md`; `final/start.sh --check` proves every test-site test stands in the plan exactly once; `echo 3 > /tmp/claude-0/tp/final/final1/lanes` changes the number of lanes while it runs.
- **Offline proof:** the real set-up code ran against a small stand-in for the site; it found real script mistakes, yet the first contact with the real site still needs repairs in the first hour: never call offline-proved scripts "proved".
- **The shared browser puts its own location back after each test:** a location switch must also remember what the server was told last, else the next test works at the wrong location.
- **A new script's first Passed is held** until a person looked at its pictures (`final/cleared.json`); an expected line without a rule never counts as passed (`final/EYE.md`).
- **No midnight in the run:** the test locations get a time zone where it is morning; a two-day test needs a location where midnight comes soon (Honolulu).
- In search words: start all Technician Production tests, wrong location after switching, script proved without the site, midnight during a test run.

## L1021 — 2026-12-29 — A drop-down whose choices arrive after it opened can miss rows for good on a busy computer; and the Ship To list of an open work order is read only once
**Tags:** #ship-to #dropdown #quasar #flaky #playwright #staging
- **The picture tells the cause:** Ship To list with only the picked address WITH its pencil = the addresses arrived, the row was not drawn (Quasar's virtual scroll, one frame job undoes the other). WITHOUT pencil and a turning circle = still loading. WITHOUT pencil and a red message = the request failed.
- **Way round for scripts:** press Escape and open the list again; waiting longer never helps. Counts: `ship-to/evidence/ship-to-list-short-1229/`.
- **To make such a fault on purpose:** hold back `requestAnimationFrame` (`FRAME=600` in `ship-to/e2e/tests/183-list-short.spec.ts`; without a site: `ship-to/stg/list_short_local.mjs`). Slowing the processor alone does not show it.
- **State of a component on a live site:** walk the page's component tree from `#q-app`'s `_vnode` (function `inside` in the same file) to see what the list was given against what it drew.
- **The list is not read again when it is opened a second time** on the same open page: an address added in another tab shows only after a reload (35 seconds later still missing).
- In search words: Ship To list shows only one address, saved address missing in the list, option never appears, waiting for locator ship-to-select__option, list not refreshed after adding in another tab.

## L1022 — 2026-12-29 — Finishing a whole final run in one afternoon while the site gets two new versions: what cost time, what kept the results true
**Tags:** #staging #tms #posting #quickbooks #ship-to #version
- **Never post hand results in parallel:** `post_hand.py` and `post_run70.py` read their list of posted results at the start and write it at the end; three at once kept 5 of 15 entries (the results in TMS were all there). One process at a time; a lost entry is put back from the printed "posted <test> <result>" lines, before anything is posted again.
- **A new version in the middle of a run:** `cd /home/user/shopview && git fetch && git log <old>..<new>` and `git diff --name-only`: the end of the version number is the commit. Repeat only what the changed files can touch (here: SV-15114 = 81 tests; command-line accounting tools = the four AccountingHub tests) and name each result's own version from its own log.
- **A list near the bottom of the window is cut on the step picture** although the result says all rows are there: `test-finished-1.png` (taller window) or a second picture with the row scrolled in shows it (10005832, 10005833 with `tests/72-special-name-list.spec.ts`, ST_STAMP for a free customer name).
- **Under full load QuickBooks draws late:** term, tax rate, payee and tax code are empty in the reading, the tax report runs into its time limit. Nothing is wrong with the record: read again when the load is below 8 (`stg/round-r30/redo_qb.sh`, `redo_tall.sh`, `redo_last.sh`). A before/after pair of the tax report needs both readings with no other US invoice between them.
- **Numbers in kept wording:** a kept sentence with a work order number of an earlier run went out once (10005828); `judge_design_r30.py` prints such lines as NUMBER, write them by hand BEFORE the poster runs.
- In search words: posted twice, ledger lost entries, posted list overwritten, Staging new version during the run, which files changed, list cut off on the screenshot, tax code empty in QuickBooks, sales tax liability report timeout.
- **"Results are gone" can be a refused request (addendum, 16:22 UTC):** TMS answers too many quick requests with 429, and `run70_snapshot.py` counted that as an empty list: 143 tests seemed to have lost their results, another set each time. It now asks again and saves nothing when an answer is missing. A loss is only real when the same tests are missing in two readings.

## L1023 — 2026-12-29 — QA lead: no testing of a feature on production after its release; the Staging run is that test
**Tags:** #ruling #production #staging #release
- His words: "We do not need to do any testing on production, that is why we simulate the testing which is supposed to be done on production on staging". Only "if we have a very genuine reason". Rule 126 amended; I had listed "check Ship To on production" as work left and asked how much of it, which was wrong.
- So a feature's testing ends with its full Staging run; after the release only defect retests and changed tests are left.
- In search words: test on production after release, production smoke test, post-release check, is the feature fully done.

## L1024 — 2026-12-29 — Technician Production final run live: the site changed twice while it ran, a switched-off card looked like failures, and the script faults the first hour showed
**Tags:** #technician-production #final-round #version #feature-switch #playwright #judging
- **A site that changes during a run shows itself as sudden failures of ONE area:** the My Timesheets card was gone and the Totals row read whole numbers ("WO 1") because the new version brought an on/off switch that was off. Stop the round first, then compare `build` in each result.json, then read the shop's switches with `technician-production-run/e2e/tests/115-switches.spec.ts` (request `organization/feature-flags`, names TechnicianProduction and TechnicianProductionMyTimesheets). The app code of a feature branch is not in `develop`, so `git log` cannot explain it.
- **Taking an area out of a running round:** the scheduler reads its queue only at the start: `start.sh --stop`, move the tests from queue.json to another file, start again (it goes on where it stopped); later run them with `later.sh`/`again.sh` beside the queue.
- **The API keeps 2.00 when a line is made with Tech Time 0:** make the line, then type 0 on the screen in Edit Line (as the test says).
- **Every new version sets the Shop Id of all locations to 13755,** so two different work order prefixes need two brand-new locations (`place.ts` newLoc).
- **Names must be long enough to be cut:** a technician row may use the empty cells beside it, so about 100 characters are needed; the location must be a long one too.
- **Under 1,024 px the filter chips stand in `.mobile-filter-chip-row`** and scroll in `.mobile-filter-chip-row__scroller`.
- **A list in a picture needs the row scrolled into view first** (`shot` in special3.ts, `inView` in final-run.ts); the script may be right while the picture proves nothing.
- **pgrep/pkill with a pattern also finds my own command line;** stop by process id.
- **Labor on a line shows "Deleted user"** on a line without a technician after a time entry is added in Timesheet Activities > New: see the end of this day's notes in FINDINGS.md.
- QA lead's orders of 29 Dec for this feature's defects: assigned to the developer he named, "FYI" with Chris Ward's mention as the ticket's last line, only the link into the Slack thread (his own key), title and link told to him in the chat at once.
- In search words: summary card missing, My Timesheets card gone, version changed during the run, feature flag, tech time zero, mobile filter row, name not cut.

## L1025 — 2026-12-29 — Technician Production, end of the round: why a script "hangs", old rows, grey downloads, and a real lost connection

- **A test that seems to hang may only be slow:** reading text that is not on the page waits 30 seconds each time. My Timesheets of a technician without hours has no Totals row, three reads of it cost 90 seconds a step, so 11 steps ran into the 18 minute limit. Every read of something that may be absent needs `timeout: 1500`. `final-run.ts` now prints `SLOW step …` with the time for doing and for reading.
- **Look at the times of the step pictures first** (`ls -l --time-style=+%H:%M:%S`), they show at once whether a run stands or crawls.
- **After coming back to the report the old rows stand while it loads again;** a check for new figures has to look again for up to 20 seconds.
- **The four downloads are grey while a tab change loads** (about 2.7 seconds for a year); a click on a grey one does nothing. The file then holds the new tab's figures.
- **`setOffline(true)` does not end requests that already run.** To play a lost connection, hold the waiting request with a route and end it with `internetdisconnected` at the cut. The My Timesheets card asks two addresses: `individual-punch-clock` (Clocked Hours) and `individual-production-hours` (Completed and Invoiced Hours).
- **Messages at the bottom stay about 5 seconds:** fully there after 0.9, fading from 6.1, gone at 7.0 seconds.
- **Design pictures need a location of their own:** a crowded one pushes the row out of the picture.
- In search words: script hangs, step takes two minutes, test timeout exceeded, downloads grey, lost connection card, production hours address, toast time.

## L1026 — 2026-12-29 — Staging's page showed the new version while its server still ran older code; how to prove which one runs

- **The version on the page (`app-version`) is the page's own;** the server can be behind it for hours. On 29 Dec Staging said v26.52.5-15cfb97 from about 17:30 UTC, but QuickBooks still refused every credit whose tax has two rates (fix SV-14408, part of 15cfb97) until about 22:45 UTC, when v26.52.5-e27884c came in (server first, page at 22:54).
- **Before a round that is meant to prove a server change, prove the server first:** one action whose result only the new server code gives (here: a parts credit with GST + PST goes to QuickBooks, `ship-to/e2e/tests/195-gst-pst-credit.spec.ts`, about 5 minutes).
- **How the cause was found:** the same with and without a Ship To (both refused), QuickBooks' own GST/PST tax (refused), the same records exported again later (went over), a brand-new tax at once (went over). So not Ship To, not my tax, not a delay in QuickBooks.
- **QuickBooks Canada tools:** `qbo/group_tax_ca.mjs` makes a tax with two rates (Sales Tax > Manage sales tax > Add tax > Combine taxes into a group rate); "Start tracking in a new province" > British Columbia adds "GST/PST BC", "PST BC" and "HST BC". ShopView lists a new one from the second opening of its QuickBooks settings.
- **`tests/193-qb-export-again.spec.ts`** presses Export on one row of QuickBooks Unexported Items and prints the answer; `192-qb-unsent` reads the list for a name.
- **`post.sh auto-loop` keeps its lock while it sleeps:** judge scripts are run directly, and to post something else first stop the loop AND its sleeping child.
- **`xargs` takes `kill -USR1 <pid>` to run one lane more** without a restart.
- **Never write a new file into `e2e/cases/` without `ls` first:** 97.json was an old proposal file; mine is 96.json.
- **`next_round.py 31 32 <version> [epoch]`** makes the next Ship To repeat from the last one.
- In search words: server older than the page, version not deployed, credit memo two rates refused, could not calculate tax, GST PST, group rate QuickBooks.

## L1027 — 2026-12-30 — Quick proof that the SERVER runs the new version: ask for an address that only the new code has; and a repeat of only the tests the new version touches
- **Server version check without signing in:** `git diff <old> <new> -- api/src/OpenApi | grep '#\[Route'` gives an address that only the new version has, e.g. `/api/v1/inspections`. `curl https://api.staging.shopview.com/api/v1/inspections`: "Missing or invalid Authorization header" (401) = the new code runs; "was not found" (404) = the server is still old. The page's `app-version` alone proves nothing (L1026).
- **Staging changed version in the middle of a repeat** (e27884c → 16c3ca9, 30 Dec 00:45 UTC): `look.py` shows it under "versions". Then: `git log --merges` + `git diff --stat` between the two, choose the groups of `lists.json` that it touches, `next_round.py 32 33 16c3ca9`, take the tests out of groups AND lanes that already ran on the new version, run with `ONLY="…"`.
- In search words: which version does the server run, staging deployed during run, version changed mid run, api route exists check.

## L1028 — 2026-12-30 — The app lists at most 100 locations to an administrator: standing test locations disappear, a report answers "Unknown location"; and three script lessons
- **What happens:** `GET /api/staff/my-workplaces` gives an administrator who is enrolled nowhere at most 100 locations (`WorkplaceFetcher::getAllForOrganization`, `COLLECTION_MAX_RESULT` in the product code), in the order of their ids, so by chance. On sv13755 my tests had made 112. "TP Deleted", "TP S7", "TP D6", "TP X8" and "Fort Worth Fleet Center" were gone from the list under the name, from the Location filter, and the report opened there says "Something went wrong loading this report" + red "Unknown location". Old limit of the whole app, the same code runs on Production; not a fault of Technician Production.
- **Locations cannot be taken away:** the test admin is not in the staff list and has no enrolment to remove; `workplaces/delete` answers with an error.
- **Way round:** `TP_AS="<place>|<place>" TP_AS_NAME="<name>" final/lane.sh …` (`technician-production-run/e2e/final-run.ts`) runs the test as an own user with the role Admin who has only those locations; the place of the test is added by itself. Limit tests do the same with "TP Limit User". `tests/151-free-locations.spec.ts` (without GO=1) lists which locations are not shown.
- **Sign of it:** a run that stays quiet after "app-version=…" is waiting for a location that is not in the list.
- **A long list of lines:** three blue dots at the bottom mean more lines are coming; `lastLine` (`special.ts`) now waits for them. Before, it took June as the end of a list that goes back to January.
- **A test that marks its own line Complete cannot run a second time on the same records:** move `made/<id>.json` away first (10008406).
- **New-shop tests** (10006205, 10008407, 10006198) run in the shops TP-S0-1, -6 and -3 with `tests/132-sw-run.spec.ts`; no further shop is needed.
- In search words: Unknown location, location missing from the list, more than 100 locations, Fort Worth not in the list, run hangs after sign in, lines still loading.

## L1037 — 2026-12-30 — Sign-ins for Staging and the QA sites come only from the QA lead, never from a colleague
**Tags:** #sign-in #cookies #staging #qa-site #nikola #vacation
- QA lead: "I will keep on sharing the cookies for Staging and QA environment when needed, dont ask Nikola about these two things". So: never ask Nikola or another colleague for a sign-in or cookie. When one is really needed (a ticket is Ready for QA and the present one has ended), ask HIM, with the full web address (Rule 138), also while he is away until 5 January 2027; everything that needs no sign-in goes on meanwhile.
- In search words: sign-in ended while the QA lead is on vacation, who gives new cookies.

## L1036 — 2026-12-30 — Switch tests with the developer: an on/off switch turned off while the page is open gives an empty page once (SV-15358); how to read the cause in the site's code
**Tags:** #technician-production #switch #feature-flag #empty-page #error-page #developer-flip
- **What happens:** the browser remembers the shop's switches. The page asks "is it on?" from that memory and lets the user in, then the fresh list arrives, the report is taken away and nothing stands in its place. Second reload: error page. Seen in two shops and in two rehearsals before.
- **The app remembers a shop's switches for 15 minutes** (browser storage organization_features and organization_features_timestamp), for every feature; each page load also asks the server in the background. Menus and cards follow at the first load; only an address that is checked before that answer (the report's own address) goes wrong: "off" remembered and really on = error page once, "on" remembered and really off = empty page once.
- **Repeat it without the developer:** set only the browser's memory and its age, the shop's real switch stays: `technician-production-run/e2e/tests/137-sw-memory.spec.ts`, `138-sw-memory-menu.spec.ts`.
- **Read the reason in a minute:** the start page names `/js/index.<hash>.js`; in it look for the route name and its `beforeEnter` function (`organizationHasFeature`).
- **The message "This report is too large to export" also shows when the switch is off:** it is the app's general message for a refused download, not a fault of the switch.
- **"The same as before" with numbers:** with the card off the Totals row leaves out a closing zero (3.5), with it on two decimals (3.50), as the requirement says. Compare numbers, not text, and let the test say so.
- **Asking a developer for flips:** scripts that wait by themselves, one message per round with everything in it, first check read-only that exactly the asked shops changed (`136-sw-state`). First answer after 6 hours in the night, second after one hour.
- **Retest prepared before the fix arrives:** `technician-production-run/final/retest.sh <ticket>` repeats every Failed test of one ticket and prints only the lines that are not right; proved on the version WITHOUT the fix (it must show the faults there). Two lanes with the same user switch the location under each other: each lane gets its own user (`TP_AS`, `TP_AS_NAME`); a test that uses its technician up (10008840) needs its `made/` file moved away first.
- **Waiting for a developer's tickets:** `testing-tools/watch_tickets.py` (tickets, Slack thread, site version) in the background; it ends when something changes and so wakes the session.
- In search words: feature flag off reload blank page, organization features remembered in the browser, developer has to flip a switch.

## L1035 — 2026-12-30 — Before proposing new words for a test, look for a test that already does the same; a list that opens below the window only on its first opening
**Tags:** #case-edit #duplicate #new-words #long-list #production-compare #ship-to
- **Mistake of mine:** I proposed to rewrite 10005635 as a by-hand test (address deleted in a second tab) and he said yes. 10007808 has done exactly that since December. **Before showing him new words or a new test: search the whole library and run for the same action and the same message** (here: grep the case texts for "was not found", "second tab"), and name the nearest existing test in the question. When it comes out after his yes: do not write it, tell him the same hour.
- **A list "opens below the window":** what counts is not only how long it is: 8 or 12 addresses with the LAST one chosen open below (183 of 450 pixels hidden) the FIRST time after the page is loaded, the second opening is right; with the first one chosen always right. Measure top/bottom of the list against the height of the window (`ship-to/e2e/tests/195`, `196`), 1600 x 1000.
- **"Is it like this on Production too?" when Production has not got the feature:** check the neighbour lists of the same card there with the same amount of data AND the same choice far down (194, 196 with `./run.sh prod`). They open above the field: so the fault belongs to Ship To (SV-15355).
- TMS: a new test goes in with `<code>` for a line to paste; folder tree = `GET /projects/1/sections/tree`, one folder = `GET /sections/<id>`. The folder "Not runnable by a manual tester" (10000189) exists for Ship To.
- In search words: duplicate test, same test exists already, dropdown opens off screen, list cut off at the bottom of the window, folder for tests not run by hand.

## L1034 — 2026-12-30 — SV-15043: address suggestions on a test site without a Google key; "a tester cannot make a save fail" was wrong
**Tags:** #retest #google #address-suggestions #website #qa-site #ship-to #save-fails
- **Why Google's suggestions never open on a test site:** the page carries a placeholder text instead of a key (Google answers InvalidKeyMapError; `ship-to/e2e/tests/189-google-why.spec.ts`). Using Staging's key there was refused to me: do not try it again.
- **Way without any key:** `190-google-record.spec.ts` notes on Staging what Google answers for a few addresses and names; `gstand.ts` gives the page of the test site the same answers; `191-sv15043.spec.ts` (STAND=1) asks everything for customer, vendor, location. Proof that the stand-in is good: the same spec on Staging with the real Google and without the fix gives the same lines as the stand-in on a site without the fix. Say in the ticket comment that the answers were recorded, and look once with the real Google when the fix is on Staging.
- **Saves that fail for real:** (1) no internet: the field turns grey with a circle and saves by itself when the internet is back, no message; (2) the connection is cut for one save (`route.abort`): red "Network Error", old value stays; run it on Staging, a test site jumps to "QA env is sleeping"; (3) by hand, no tool: open the list once, delete the address in a second tab (Delete, confirm, then Save in Edit Customer: only Save deletes it), pick it in the first tab: red "'Ship To address' was not found." and the old value stays. Specs 192, 193.
- `qa_pass_ticket.py` stops before the move when an OLD comment of somebody has a picture that does not open: look at the line of the own comment (6 of 6), then move by hand.
- In search words: address suggestions do not open on test site, Google key, InvalidKeyMapError, website deleted, make a save fail by hand, Network Error toast, address was not found.

## L1033 — 2026-12-30 — SV-15283 retested in an hour: a test site can show the main code's version number and still have the fix; a comparison needs the case where the fault shows; the morning's sign-in opens every site
**Tags:** #retest #ship-to #qa-site #version #sign-in #control
- **The version number of a ticket's site can be the one of the main code** (`v26.52.5-16c3ca9`, the same as Staging) although the site has the fix. Proof: load the page's program files (`curl -K` from the names in `js/index.*.js`; names with dots, `ShipToSelect.CO2TtCLG.js`, second round of names from the first files) and look for the new code in the changed component; the same file on Staging without it.
- **Control first:** with four addresses the list was right WITHOUT the fix too, so that check proved nothing; with two addresses (the ticket's own case) the fault shows on the work order and on the part sale. Always run the new check on a site without the fix the same day.
- `ship-to/e2e/tests/186-sv15283.spec.ts` (places, behaviour, few), 187 (long list inside the window), 188 (the words of the proposed test), 183 with ADDR=2 FRAME=600 (arrival times).
- **A sign-in value given for one test site opens Staging and the other test sites as well**; `signin_alive.py <site>`, copy the file to `<site>-sso.txt`, before asking for a new one.
- A customer's Ship To list with 14 addresses opens partly below the window; it moves up as soon as one scrolls, the last row can be reached; the same with and without the fix.
- In search words: site shows the same version as Staging, is the fix deployed, js chunk check, Ship To list slow browser retest, sign-in for a new ticket site.

## L1032 — 2026-12-30 — "Is my ticket fixed already?": look into the code, then run the test; a posting script must refuse unknown options; page names every defect
- **Is a ticket fixed although Jira still says Open:** in the clone of the product (`/home/user/shopview`) `git ls-remote origin`, fetch the branch of the test site, `git log --grep=SV-nnnnn` and read the commits since the ticket was filed (a commit need not name the ticket: SV-15294 and SV-15321 were both repaired by one commit "Refresh stale lines on reopen; offer downloads with nothing selected"). Open pull requests: `curl https://api.github.com/repos/ShopView/shopview/pulls?state=open`. The site's version ends with the commit it runs. Then run the test with new records AND the ticket's own steps, every combination it names. Say which tickets have code but no test site.
- **Mistake of mine:** `post_run90.py -h` was no help text: it ran, and without `TP_ROUND` it wrote three results of 28 December on top of the present ones (10008407, 10006205, 10008406). Put right by posting present results again (a result cannot be edited or taken away). The script now refuses unknown options and a missing `TP_ROUND`. Read the head of a script with `sed`, never "try" an option on something that writes.
- 10006205 and 10008407 run only in the ready shops with `132-sw-run`; `100-final` stops at once on them (L1028). A second run of a test that finishes its own line needs `made/<id>.json` moved away.
- `TP_AS_NAME` must be a NEW name each time; an existing user keeps the locations of the first time.
- Status page: every defect box names its tickets on hover, and the page says when Jira was read (`read_at` in `all-defects.csv`). A fix we saw while Jira still says Open: `final/defects.json` "fix_seen", shown behind the summary; the status stays what Jira says.
- Mistake of mine: under "10 tests" the page listed three stories, and "still to be fixed" counted fixes we had already seen work, because it followed the Jira status only. A list under a number must count the same thing as the number; check by adding up. The CSVs now carry `state` for each defect.
- **Proof he accepts that a fix is on the branch:** the commit (its text names the ticket or the change), `git merge-base --is-ancestor <commit> <branch head>`, the pull request (`/pulls?state=all&head=ShopView:<branch>`), and that the site's version ends with the head of that branch. Say also where it is NOT yet (develop, Staging). A later commit can take a fix out again: read the later ones too (87d5c865a4 took part of the SV-15130 work out and says which part stays).
- `testing-tools/status_pages_refresh.py read|stamp tp|sh`: the refresh of a status page in three steps.
- In search words: refresh the status pages by script, automatic refresh every 10 hours, prove fix on branch, ticket fixed but still open, fix on the branch, code for ticket, old results posted, help option posted results, 1 still to be fixed, page shows open jira says code review.

## L1031 — 2026-12-30 — Following a test in Chrome's own F12 panel with a script; "Block request URL"; status pages name the run
- `technician-production-run/e2e/tests/126-devtools.spec.ts` drives the real panel (second tab on `127.0.0.1:9555/devtools/inspector.html`). When the panel page says "agent-proxy relay … only accepts HTTPS CONNECT", the browser sends the local address through the proxy: run with `PLAYWRIGHT_DISABLE_FORCED_CHROMIUM_PROXIED_LOOPBACK=1 NO_PROXY=127.0.0.1,localhost xvfb-run -a final/lane.sh dt tests/126-devtools.spec.ts`, UID2 = the user id from `made/<id>.json`.
- In Chrome 158 "Block request URL" stands under "Block requests"; closing the panel ends the blocking.
- `post_run90.py`: extra evidence for a step the test has goes into `extra_notes.json` as "Step 5: … → Verified (Screenshot 3)"; a real note is still stopped by new_qa_gate.
- Status pages: every block says "Current run: …" (named, link, start) or "All runs together: …"; the current run counts only its own defects (Rule 167).

## L1030 — 2026-12-30 — Status page: one row per person with a number tablet and a pop-up that only its x closes; ticket and document links inside the texts
- In the data (`final/waiting.json`, `closed.csv`, `make_final_csv.py`) write `SV-nnnnn` and `[Document name](https://…)`; the page's `rich()` makes them links. The page may write only inside `data-draw` elements, so the pop-up is its own element `data-draw="pop"` and its state is `window.btPop`; that is why it survives a redraw.
- Prove it before saving: `build/testing-tools/status-page-popup-check.cjs` (in a frame as tall as the page: the pop-up is on the screen beside the number, stays on outside click, Esc and redraw, closes by x).
- **Mistake of mine, same day:** the first pop-up used `position: fixed` and I checked it in a plain window; he saw it at the top of the page and had to scroll up. An artifact page stands in a frame as tall as its content: place a pop-up at the clicked element (absolute, inside `.bt`), no `vh` sizes alone, and check it in such a frame. After saving read the page's own check document.
- The words under the numbers come from `build/testing-tools/page_tiles.py` (which test, when, who, why, tickets), run on the page after a change; "Still to come in this run" was too vague for him.
- The page's own check document: `passed` = good, `failed` = its `page` list says what, `not_shown` = his browser tab is hidden (no fault, it says `passed` when he looks at the page), `still_loading` / `checking` = read again.
- Hover words and "Testing Status": also `page_tiles.py`; proof `status-page-hover-check.cjs`. The page already had a class `tip` with `pointer-events:none`: search the page for a class name before using it.
- Mistake of mine: the sentence said "437 of the 438 tests have run" although 10 of them wait for a person; run = Passed + Failed + Blocked only.
- Hover box beside a line: a box under a table cell is cut by the table's own scroll area, so it stands in its own `data-draw="hov"` layer; 300 ms before another line takes over (the mouse crosses it on its way to a link), 400 ms before it closes; a box under a long line stands at the right so the next lines stay free.
- Which time zone on a status page: Canada time, written "Canada time (Eastern)". Times: `toLocaleString(…, {timeZone: 'America/Toronto'})`; a date in the texts is converted too (03:46 UTC on 30 Dec is still 29 Dec there).
- Numbers of a list are written as text: the dashboard page draws `<ol>` without numbers (seen on his screen, not in my own drawing). No link inside a `<summary>`.
- Where: `build/technician-production-run/final/docs/index.json`. Rule 167.

## L1029 — 2026-12-30 — Checking "is it like this on Production too?" when Production has no such data: make it in an own company there; a question for Chris in three minutes; the speed test again
- **Own company on Production:** never fill the shared test company. `technician-production-run/prod_locations.py make 102` signs in with /tmp/shopview/prod-neworg.json and made 102 locations in under a minute; `/tmp/claude-0/tp/prodloc.sh <spec>` runs a browser script there (specs 155 to 158).
- **The "Change Location" list** cannot be read to its end by scrolling in a script (it stops at 45 names). Say what the server gives instead: `/api/staff/my-workplaces`.
- **A question for Chris on Technician Production:** page https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci (slug 5d81d96b-fbf6-42c3-a627-fcb5cda2f427), read `questions`, highest `n` + 1, `set questions/qNN` in the same shape, then the DM with the number and the link (`slack_as_him.py send U0ATN28NV71`). Question 47 = a technician on a declined line.
- **A task for the Product Owner** (not a defect): `tickets/locations-100/file.py`: type Task, Product Area "Platform Features", nobody assigned, the question with his mention at the end, not posted in the defects thread.
- **Speed test 10006320 again:** `100-final` for the five steps, `49-speed-film` ROUNDS=3, then VH=2700 ROUNDS=1, `evidence-10006320/compose_1230.py`, `final/extra_pics.json` + `final/extra_notes.json`; about five minutes.
- In search words: same on production no data, own organization on production, add question for Chris, task for product owner, speed test repeat.

## L1038 — 2026-12-30 — Retest after a developer's round: icon words in a button's text, "Unassigned" with "Clocked lines only", and a test that stays Failed although its defect is closed
- **A button "not found" by its exact name can carry an icon word in front** (`refresh Retry`): find it by a pattern that allows the word before it. My check said "no Retry button" about a page that had one; look at the picture before believing a "still not fixed".
- **"Unassigned" ticked + "Clocked lines only" does not give an empty result, it empties the filter** ("No technicians"), and then the empty table comes before the 4,000 message by the requirements. For "empty report over the limit" tick only a labor rate without work ("Bear Tracks" in March 2026 at South Dallas + Fort Worth).
- **Switch turned ON again:** a browser that remembers "off" (15 minutes for every switch) shows the error page once, the second opening shows the report. Turned OFF: error page at the first reload since v26.52.5-dba937e.
- **Failed tests whose defect is closed** get their own line in `final/waiting.json` (who has it now); `make_final_csv.py` uses it before "Nikola - Developer".
- `feature_defects.py` had two things called RETEST: "Waiting for our retest" printed the set of status names instead of the person. Look at the who column after the first ticket goes to Ready for QA.
- `testing-tools/tms_case_text.py <ids>` prints a test's live words with step numbers; `tickets/pics_passed_dba937e.py` makes the pictures of the Passed comments. A whole round for one developer version: `final/retest.sh ALL 3`, post_run90, qa_pass_ticket, prefix sweep, page: 35 minutes.
- In search words: retry button not found icon, retest all fixed tickets, unassigned clocked lines only empty, limit message before empty export, switch on again error page, failed test ticket closed, page shows set of status names.

## L1039 — 2026-12-30 — A release is seen first in the ticket statuses; how to compare it with what I tested; and fixed values out of a whole suite by script
- **"Ready for Production" -> "Done" on many tickets at once = released.** Then: `curl -s https://app.shopview.com | grep -o v26...` for the version, `gh api repos/ShopView/shopview/compare/<tested>...<released>`: `behind_by 0` = everything tested is in it; the `patch` texts searched for the feature's words say whether the extra commits touch it. No testing on production needed for that.
- **Fixed values of a whole suite:** `ship-to/run70/fixed_values.py` (texts, 8 at a time, about a minute) -> `fixed_values_propose.py` (old and new words, reasons to keep: value also in the set-up, way of writing tested, typed again on purpose) -> `ship-to/fixed-values/build_page.py` (page with every old and new line). For another suite change only the run number and the patterns.
- Keep the city when the street or the code stays; "another street address" for the second one, and "the first / the second street address you typed" in the results.
- In search words: feature released to production how do I know, compare tested version with released version, remove fixed values from many tests, general wording by script.

## L1040 — 2026-12-30 — PRD v49 answers question 47; a developer's commit text is the first sign of a new PRD; and "a fault" that was my missing record
- **PRD v49 (30 Dec 15:17 UTC):** a declined line is not finished work, being on it does not block deleting; the delete also takes the technician off declined lines on Complete/Invoiced/Paid work orders (Labor "Unassigned"). Any clock record blocks: shop time, time on a declined line, technician or not. A clock open 24 h or more is listed on My Timesheets only when the date range includes today. Seen on v26.52.5-42a1b5e: all true (`e2e/tests/146-declined-clock.spec.ts`, `147-shop-time-delete.spec.ts`, 10008086 with "Yesterday").
- **When the test site gets a new version, read the commits of the developer's branch** (`gh api repos/ShopView/shopview/compare/<old head>...<new head>`): "PRD v48 S4-E5a" stood there before anybody told us. Then read the PRD live and diff it with the saved one.
- **The version tag of a test site is develop's, not the branch's:** v26.52.5-42a1b5e = develop's last merge; Nikola's own commits show only in the head of pull request 5336.
- **The tests 10008829 to 10008847 have their own set-up code (`onhold-delete.ts`)**: a changed set-up sentence is NOT followed there. A variant "clocked on the declined line" gave "Delete is not greyed out" because the hour was never made. Read the record back (`made/<id>.json`, Timesheet Activities) before believing a difference.
- **New general wording must be tried with OTHER values than the example** (`ST_OWN=1` in the Ship To engine): five of 93 proposals were wrong (a nine-digit code, a wrong-shape code, addresses Google must know). Look for tests whose point is the value itself before proposing.
- In search words: new PRD version found in commits, declined line delete technician, delete staff member with only shop time, set-up sentence ignored by script, false fault missing clock record, example value general wording proof.

## L1055 — 2027-01-01 — A second shop with a name that exists is refused; running the new-shop tests again in "… Organization B"
**Tags:** #technician-production #new-shop #register #switch #clock-in #add-technician
- **Register refuses a company name that exists:** HTTP 400 "Organization with that name already exists." So a test that names its organization ("TP-S0-5 Organization") can be set up as written only ONCE per test site. Location, department, customer and line names may repeat.
- **A second shop of the same test:** script number with a letter, `SW=5b final/lane.sh … tests/130-sw-make.spec.ts`, records `SW=5b GO='^\s*Start\s*$' … 131-sw-data`, run `SFX=b TP_IDS=<id> … 132-sw-run` (10008806: `SFX=b … 133-sw-clockout`). Only the organization gets " B" behind its name, all other names are those of the test. Round r0101.
- **Edit Line, Add Technician** has no `.q-field` text: use `[data-test-id="select_line_roster_add_technician"]`. It offers only staff with Technician on.
- **Switch tests without anybody writing in between:** `final/switch-b.sh` waits for "on" (`217-sw-wait-on`), makes the records of THAT day, then both tests wait for "off" and "on again". The developer gets the organization's id (`216-org-id`), because old and new names are alike.
- In search words: organization with that name already exists, register second shop same name, choose yourself as technician on a line, wait until the developer turns the report on.

## L1054 — 2026-12-31 — The wake script said "did NOT come up" for a test site that was awake
- `testing-tools/wake_branch.mjs` waited for the "DEV MODE Admin" button; sv13755 shows Google's sign-in page instead, so it never saw it. Now it asks the site's own sign-in address first: HTTP 401 or 404 = awake, a redirect (302 to sleep.qa) = asleep. Proved on sv13755 (awake) and a made-up site (stays "did NOT come up").
- The check "did another session change a test" (`technician-production-run/baseline_words.py compare`, 15 seconds): a changed "Last checked" line only is no reason to run the test again; `save` afterwards.
- In search words: wake script says site did not come up, sleeping test site awake but no Admin button, only last checked line changed.

## L1053 — 2026-12-31 — Chris answered five hours before I saw it: a direct chat is watched whole, not only the thread; four new tests of requirements version 50
**Tags:** #slack #watching #chris #run-90 #new-shop #date-panel
- **What went wrong:** Chris wrote "All answered brother." at 13:44 UTC in the chat itself; `watch_tickets.py` looked only into the thread, and it also never counted a FIRST reply (a value that was not there at the start was ignored). Both mended: with a direct chat (channel starts with D) every message after the given time counts, and when somebody already wrote after it the tool says so at once. **Give the time of the newest message you know.**
- **"All answered" can be anywhere:** the question sheet, the question page, a comment in the ticket and the requirement page itself. Look into all four: here the ticket comment (SV-15412: fix stays, comes with the second release) and version 50 of the requirements (version message names the changed rules).
- **What changed between two versions of the requirements in one minute:** `getConfluenceContent` (detail full, markdown) saves itself as a file; take the text out of each saved file (`snapshotToken` = version) and `diff`. Versions 38, 47, 49, 50 are there.
- **A test in a brand-new shop:** `SW=14 final/lane.sh … tests/130-sw-make.spec.ts` (two minutes: shop, location, department, Time Clock), `131-sw-data` for its records (14 = Clock In in the top bar, 15 = one record open for 25.5 hours), `132-sw-run` runs the test. Next free shop number: 16.
- **One date and Apply** (S5-R2a, S11-N3): own steps `oneDay` / `oneDayLine` in `e2e/special3.ts`.
- In search words: Chris answered in the chat not in the thread, watcher missed the reply, requirement version compare, one date picked Apply shows that day, future range open clock card off.

## L1052 — 2026-12-31 — Which tests did another session change since a moment? One tool, 12 seconds; the list calls of the test system
**Tags:** #tms #changed-tests #baseline #run-90 #compare #quickbooks #sign-in
- `technician-production-run/baseline_words.py save | compare`: copy of the words of every test of the run, then what changed (old and new line), what is only a "Last checked" line, what is new in the run, in the sections or anywhere. Proved with deliberate changes. For another feature: change the run number.
- **List calls of TMS:** tests of a section = `GET /projects/1/cases?section_id=<id>` (`/sections/<id>/cases` only takes POST); newest first = `&sort=-id`; the count stands in `meta.total`. Trying numbers one by one takes minutes: never.
- **A sign-in message is read from the session's own record by a script, not typed again:** last user message in the .jsonl, values by pattern into /tmp/qa-cookies, nothing printed.
- **QuickBooks list copied from the sign-in page (38 cookies, no company named) works too:** the page then shows "Choose your company" with the companies. The older rule "only good with a company in it" is too strict.
- **New version on the test site, is there anything to repeat?** Branch `SV-13755-technician-production-hardening`: `git -c gc.auto=0 fetch --depth=60 origin <branch>`, then `git diff --stat <old merge>..<new merge>`. 31 Dec 13:44 UTC: v26.53.0-f36be01 differs from v26.52.5-2880c9f only in three files of `e2e/`, so no test is repeated. In /home/user/shopview `gc.auto` is now 0, else every git command prints 200 lines.
- **The same evening v26.53.1-e1be285 brought the whole release 26.53.1 into the feature** (252 files): list what the feature shares with it (`git diff --name-only`, then the changed classes): the server's time zone now comes from the location named in the request (SV-15348), time entry window with name search (SV-12503), technicians on a line (SV-15295). 32 tests around these in four browsers: `final/around-zone.sh 1-4`, 25 minutes, all right.
- **A line in `final/judged.json` hides what a later run saw** (10006413 would have been posted with yesterday's figure): before posting a repeat, print the judged lines of these tests, renew or remove them.
- In search words: tests changed by another session, compare test wording since yesterday, list tests of a section, newest tests in TMS, choose your company QuickBooks.

## L1051 — 2026-12-31 — Message of the build session, checked point by point; a time entry for an office user goes through the Technician role; leftover test locations
**Tags:** #technician-production #run-90 #timesheet #office-user #staff #locations #message-check #set-up-on-screen
- **Reports > Timesheet Activities > New offers only technicians** (`210-who-new-offers.spec.ts`: 170 names at TP Main, no office user). An office user's internal time: Settings > Staff > pencil, Role "Technician" (the Technician switch stays OFF: turn it on), Save & Close; New with department and no work order; Role back to "Office User" (Technician goes off by itself). 10008860 does it on the screen now (`onhold-delete.ts`).
- **Compare all live tests with my copy:** `final/fetch.py` first, then compare `cases.json` with the copy from before. A quick comparison of my own said 207 differences, all false.
- **`final/cases.json` is written with `indent=0`;** any other form makes a difference of 26,000 lines.
- **Main test shop, 31 Dec 12:50 UTC:** 179 locations, the administrator is offered 100, South Dallas and Fort Worth are not among them (`211-locations-now.spec.ts`). 136 are leftovers of single runs (names TP F…, TP E…, TP-S…, TP Night…); ShopView has no way to delete a location (L1029). By hand: a user enrolled only at the two locations.
- **The container can restart in the middle of a turn:** /tmp, sign-ins and commits were still there; only the background watches had to be started again.
- In search words: office user internal time, Technician switch after role, who is offered in Select Staff, administrator does not find South Dallas, leftover locations.

## L1050 — 2026-12-31 — Retest of a "too quick" fault (SV-15295): the control on Staging in the same minute, the user's own changes, and the limit the developer names
**Tags:** #work-orders #lead-technician #edit-line #race #slow-connection #control #known-limit
- `technician-production-run/e2e/tests/110-lead-lost.spec.ts`: ROUNDS=m1000 with NET=2000/400 is the ticket's slow connection; new endings `+add`, `+remove`, `+swap` (the user's own change in Edit Line) and QUICK=1 (saves about 1.5 s after the pick, slow connection stays on). The line KEPT … SAME / DIFFERENT compares the technicians before saving with those after a reload.
- **A fix that merges two sources is tried with the user's own change too:** a technician added must stay, a technician taken off must not come back.
- **"Known limit, not in this fix" in a pull request is tried, not believed:** with a slow connection a save about 1.5 s after the pick still leaves nobody on the line; the window did not show the lead then, so it is no fault of the ticket; written as a note with its picture.
- **Whose ticket is it?** The history of the ticket shows who set the QA Assignee and when (`/issue/KEY?expand=changelog`): set by the QA lead to another tester = leave it until he asks.
- `qa_pass_ticket.py` takes `"first": 5` when the numbering goes on after an earlier comment.
- In search words: lead technician lost edit line, slow connection retest, very quick save, own changes kept after merge, QA assignee another tester.

## L1049 — 2026-12-31 — Repeating the tests around a fix: what stops them that is no fault, and a new limit for very long filter lists
**Tags:** #technician-production #retest #around-a-fix #labor-rates #link #header-too-large #record-names #one-user-two-browsers
- **Technician Production, link or reload with more than about 330 choices left out:** the site answers "RequestHeaderSectionTooLarge" (8,192 bytes) instead of the page. SV-15044 packed each left-out choice into 21 characters (before 60), which moved the limit from about 110 to about 330. The report itself loads fine with one of 336 ticked; only reload / copied link fails. Seen because our own tests had made 336 labor rates; test 10008599 step 15 stops on it. In a small shop (`208-empty-link-small-shop`, SW=3) every step is right. Measure with `205-rates-unticked-reload`, `206-one-of-many`.
- **A new round (TP_ROUND) must take name counters that nobody used:** copying the counters of ONE earlier round was not enough (r1231b used fc and fk of other rounds); setting every `made/*.n` to 9 was. Sign: figures doubled, or a technician who "did not work yesterday" has a row.
- **Two browsers with the same second user ("TP Two Locations") throw each other out:** "the top menu did not come", empty name at the top right, "apiRequestContext.fetch: Timeout". Put 10006298, 10006384, 10006385, 10008054 in ONE lane.
- **10008149, 10008150, 10008160 belong to Staging** ("Staging Heavy Duty - 9919"): leave them out of a lane on the test site. The message itself can be checked with `207-error-texts` (server error and lost connection, Retry).
- **After F5 a ticked technician who is out of the list is unticked:** as required (S5-E1a: a link counts the technicians listed when it opens). No fault.
- **The version label carries the main code's name, not the feature's commit:** read the branch of the pull request (`gh api repos/ShopView/shopview/pulls/5336`) to see the fix.
- In search words: request header section too large, 336 labor rates, copied link does not open, top menu did not come two browsers, tests around a fix.

## L1048 — 2026-12-31 — Is a sign-in still alive? The start page answers 200 without any sign-in; ask the sign-in route of the server
**Tags:** #sign-in #sso #401 #google #site-access #negative-control
- **`https://<site>/` answers 200 with no sign-in at all**, so it proves nothing. Ask `POST https://<ticket>api.qa.shopview.com/api/quick-login` (Staging: `api.staging.shopview.com`) with the cookie and a made-up key: `401 sso_required` = the sign-in has ended. The made-up key signs nobody in and ends nobody's session. Always ask once without a cookie as the control.
- **A sign-in can end within half an hour** (sent 31 Dec 08:32 UTC, ended 09:00 UTC in the middle of a test: steps 1 to 3 right, then a Google "Sign in" page and a time-out in the script). The cause is not known. Do the runs that need it first, write-ups later; one that ends mid-run is no fault of the product.
- **Tests with "this month" records:** the records made in December are "last month" from 1 January; make new ones before a repeat (10008807, shop 6).
- **A practice clock-in in a test's own shop changes its totals later** (61 records, 6.01 instead of 6 in shop 6, 31 Dec). `e2e/tests/204-move-practice-clock.spec.ts` (SW=6, DRY=1 first) puts the one short record on the last day of the month before; there is no delete button for time records. The page's sum was right both times: look at the rows before calling a total wrong.
- After a run in a ready shop (`132-sw-run`) prove a corrected test with `corrected_case_gate.py record --hand <id>`.
- In search words: sign-in ended in the middle of a test, google sign in page in screenshot, check cookie alive, sso_required.

## L1047 — 2026-12-31 — Retest of a list that opens outside the window (SV-15355): which openings to try, and the control on Staging
**Tags:** #ship-to #retest #dropdown #window-height #first-opening #control #automated-title #snapshot
- **A list's place depends on more than its length.** Tried and useful: chosen address first / middle / last, 8 and 14 addresses, window heights 1000, 800, 768, 700, FIRST opening after F5 and second opening, a slowed page (3 s), work order AND part sale. One spec does all: `ship-to/e2e/tests/203-sv15355-list-place.spec.ts` (PLAN="8:last,14:mid" HS="1000,700" PS=0|only DELAY=ms OUT=dir), and it runs on Staging too as the control (list bottom at 1183 of 1000 there).
- **In a small window (700) the fixed list is inside the window, but at the first opening the chosen row stands just below the seen part.** Not the ticket's fault; written on the ticket as a note.
- **Windows "New Line" and "Add Part" open by themselves** on a new work order and part sale and lie over the page: close them first, and do not fail when they are not there.
- **One live sign-in opens Staging and every test site** (`/tmp/qa-cookies/<site>-sso.txt` is the same value): ask him for one, not one per site.
- **The posting check refuses a "Note:" that the test does not carry.** A note that changes nothing goes on the ticket and into the report, not into the test's result.
- **A test can become "Automated" between two results** (the build session sets it): the title sweep then says "automated - needs the QA lead"; ask, never switch the guard off.
- **`run90_snapshot.py` and `run70_snapshot.py` try again when TMS answers empty;** an empty answer once looked like lost results.
- In search words: dropdown opens below the window, long address list first opening, list position window height, title number stays on automated test, note refused by new tester check.

## L1046 — 2026-12-31 — A message of another session about two faults, checked: one was filed already, the other needs a record no screen can make
- **Compare the message with the live tickets first, then try more ways than the message names** (`technician-production-run/e2e/tests/199-date-and-back.spec.ts`: nothing narrowed, one labor rate, one technician, both tabs). "The report goes empty after changing the date and back" = SV-15404 only.
- **Its facts stand in its own notes** (`git grep` in the other session's branch): there the job had NO customer, in the message "another organization's customer". Say such a difference.
- **A finished, not invoiced job without a customer stops the whole Completed tab** (answer 500, v26.52.5-42a1b5e; fine after the job is deleted). Made with `201-no-customer-job.spec.ts` (TRIES=45: the change of the customer and the delete of contact and customer at the same moment, 40 more lines so that saving takes longer; hit at try 31). The job page fails too and the job list hides it. The genuineness gate refuses it: not reachable on a screen. Ticket text held in `tickets/job-without-customer`.
- **Does stored data break the report anywhere?** `198-foreign-customer-scan.spec.ts` loads every location by half years on both tabs (test site: 212 loads, all fine). Run it on Staging when the report arrives there: real old data. A failed load there makes the ticket genuine.
- `git grep` or `git show` in the ShopView copy: always `git -c gc.auto=0`, list files with `GIT_NO_LAZY_FETCH=1`; a search over all files hangs.
- In search words: job without customer stops completed tab, message from another session two faults check, scan all locations for failing report load, customer deleted while job is saved.

## L1045 — 2026-12-31 — A story cannot be "Rejected from Testing" in Jira; a half-fixed story gets its two comments with one tool; an old status line started a reader too early
- **"Rejected from Testing" exists only for Story Defects and Bugs.** A Story goes from TESTING QA only to Board Backlog, Blocked, OBSOLETE, Done or QA Complete. A half-fixed story: two comments, developer tagged, stays in TESTING QA, tell the QA lead. Say this BEFORE asking him to approve the move.
- **Two comments in one go:** `qa_pass_ticket.py <KEY>.json` with `keep_status`, then `qa_half_fixed_ticket.py <KEY>-failed.json` (`--dry` first, `--move-only` when the comment is there). Examples: `technician-production-run/tickets/passed-1231/SV-13758*.json`.
- **A script that waits for a word in a status file reads only what came after its own start line:** "US35 DONE" of 25 Dec let the QuickBooks reader of round r35 start at once. Round numbers are used again after some days.
- **A small QuickBooks round:** `stg/next_round.py 33 35 <version>`, then cut `lists.json` to the wanted tests; the reading scripts want the six before/after tests (10007840 to 10007844, 10007846) and both refund tests of a country together.
- **A test run that stops right after "signed in … shop: TP Location-A" and prints nothing more** is looking for "TP Main", which dropped out of the administrator's list of 100 places. Name the lane `re-…` (own administrator, sees all): the same two tests then took under three minutes.
- **A fixed reason must stay fixed when the test compares with a kept picture** ("the same values as in …png"): the reason is one of the compared values (QuickBooks "Message displayed on credit memo"). 10007841, 10007842, 10007843 keep theirs; trying another reason (`ST_OWN=1`) showed it.
- **Staging and test-site sign-ins ended together after about 20 hours** (given 30 Dec 11:30 UTC, gone 31 Dec 07:21 UTC). Do the steps that need the site first; `122-credits-of` needs it. Without it: a credit number is found in QuickBooks with `read.mjs "<test>|CM2-<number>|Credit Memo|<customer>"` for the free numbers of the run; the right one carries the job number in brackets.
- In search words: story no way to rejected from testing, reason value compared with old picture must stay fixed, how long does a staging and test site sign-in last twenty hours, run hangs after sign in location not in the list of 100, half fixed story two comments, reader started too early old status line, run only a few QuickBooks tests again after new wording, small round of the reworded tests.

## L1044 — 2026-12-31 — Repeating a whole feature: notes of an earlier round hide new faults; one own administrator for all places; two faults that came in with fixes
**Tags:** #technician-production #run-90 #judged-notes #regression #more-than-100-locations #site-stall #doubled-records
- **A note written by hand in an earlier round is posted again without a look.** `post_run90.py` takes every line the script cannot read from `final/judged.json`. In round `nine` it would have passed 10006444 and 10006464, whose pictures showed "The server took too long to respond". Before posting a repeated round: `final/judged_check.py <round> [fail|look]` (note beside what THIS run saw), `final/empty_steps.py <round>` (steps with an empty report), `/usr/bin/python3 final/sheet.py <round> out.png <id.step> …` (nine pictures on one sheet, COLS=3), then `final/ready_ids.py <round>` for `--only`.
- **Two real faults were found only because the line did not match and I looked at the code, not only at my script:** 10006387 (no "Date range cannot be over one year." since the fix of SV-15337: `handlesValidationLocally` silences every 400) and 10006385 (the only ticked technician is forgotten after a day on which others worked, since the fix of SV-15340: no read when nobody listed is ticked). A fix of one message or one empty state: test the neighbours that use the same way.
- **10006385 passed on 29 Dec because nobody had worked "yesterday" at that place.** An empty day hides the rule; the day before must have work of OTHERS.
- **More than 100 locations, solved for all tests:** `TP_STAND=1` (`e2e/stand.ts`): the test works as "TP Stand Admin", our own administrator who is enrolled in all standing locations (an enrolled user is shown all their places, no limit of 100). New empty places: `165-quiet` (TP Quiet 1 to 3), use with TP_FORCE. "TP Main" itself had dropped out of the site administrator's list; `final/lane.sh` now starts with fallbacks.
- **A standing place fills up** (90 technicians at TP S6): rows of the test are out of view, "not matching" that is none. Repeat in a TP Quiet place.
- **A two-day test that stopped once must not be started without TP_DAY=0:** it makes the day's records again (hours doubled). `163-remove-doubles` (ID=…, DEL=1) takes the doubles away, clock-ins first.
- **A run result's words cannot be changed later** (no route in the library, 404): the corrected text goes in as a new result.
- **The test site stood still for whole minutes** (02:33 to 02:36, 02:40 to 02:42 UTC, before 01:55 to 02:06): every browser waits, then "The server took too long to respond". Look at the time of the picture and at the other lanes before suspecting the test; a small meter: one request to `/api/auth/me` every 5 seconds.
- **"Testing QA" set by somebody else** (SV-13755, Stefan): comment posted, status left alone (`keep_status` in the spec of `qa_pass_ticket.py`).
- In search words: server took too long to respond, no technicians after changing the date, old note posted for a new run, administrator does not see a location, hours doubled in a two-day test, change the text of a posted result.

## L1043 — 2026-12-30 — Repeating the tests of one story on a new version: a new round needs the old name counters, and the places outside the admin's list of 100
**Tags:** #technician-production #run-90 #round #record-names #more-than-100-locations #site-version #story
- **A new round folder starts its name letters at "fa" again:** the technicians of the earlier round already have that name, so their old work is counted too and every figure is doubled (28 tests "failed" that way). Copy `<old round>/made/*.n` into `<new round>/made/` before the first test. **Sign of it:** seen figure = 2 or 3 times the expected one.
- **"no workplace … matches TP D8" / "cannot open <place>" / "Staff member is already clocked in":** the first two = the place is outside the admin's list of 100 (every "fresh location" test adds one and pushes others out, by chance); the third = the reused name. `final/sched.py` now knows per group `"as": 1` (own administrator for the group; one fresh-location test per group) and `"force": "TP D1"` (another standing place). The set-up makes its invoices as that own administrator too (`final-run.ts`); before, "Create Invoice" never came because the admin was sent to the Work Orders list.
- **The site can get a new version while its version label stays the same** (sv13755, 30 Dec 21:27 UTC, label v26.52.5-42a1b5e): `curl -sI <site>` "last-modified" tells; `watch_tickets.py --site` looks at both now. A background watch ends itself at 1.7 hours, 1.9 was killed at the two-hour limit. **31 Dec: the Staging watch looked at https://staging.shopview.com, an address with no site, for hours without a word.** Staging is https://app.staging.shopview.com; the tool now ends with NOT WATCHING when it cannot read a version. Always read its START line: every thing you asked for must stand in it. Give it `--hours 1.6`: 1.9 is cut off by the 2-hour limit.
- **Queue of one story:** filter `final1/queue.json` + `queue-card.json` by the area in `final/status.csv`; results `final/round_results.py <round>`; post `TP_ROUND=<round> post_run90.py --force --only a,b` (comma, no spaces); two-day tests need a place whose midnight is near (`101-setup -g "zones and locations"` with TP_NIGHT / TP_NIGHTLOC, then TP_DAY=-1 TP_MAKE=1, after midnight TP_DAY=0).
- **A story that passes:** `tickets/passed-1231/SV-13757.json` + `pics_stories.py`: tests repeated, 8 checks in 3 pictures, the tests still to come on Staging and the rules without a test are named; QA Complete (Ship To stories of 25 Dec had open Staging tests too).
- In search words: figures doubled in a repeat run, new round names, repeat all tests of a story, version label did not change, story to QA Complete.

## L1042 — 2026-12-30 — A comparison line made by a script put a wrong sentence into my own ticket (SV-15300); the ticket's own test site has other locations
**Tags:** #retest #ticket #control #script-made-data #time-entry #deleted-user #site-facts
- **My ticket said "a line that already has the technician lists them a second time". Not true for a user:** I had made that line behind the screen (`/api/work-orders/lines/create` with `tech_assigned_id` + `assigned_techs`), and only such a line doubles the name. Made in the New Line window the name shows once, with and without the fix. Slavcho could not reproduce it. **Every sentence of a ticket, the comparison too, is seen with records made on screen.** The correction went into the Passed comment.
- **SV-15300 fixed and QA Complete** (comment 85347): a time entry from Reports > Timesheet Activities > New takes over the line's unassigned labor row. Control the same hour on Staging (no fix): "Deleted user" still shows.
- `technician-production-run/e2e/tests/160-sv15300.spec.ts` (CASES=none,same,other,two,shop; OUT; any site) makes the technicians, the line and the entry on screen; pictures `tickets/pics_15300.py`; Technicians field in New Line = `select_line_roster_add_technician`; roles come from `/api/iam/list-roles` (name in `label`), departments from `/api/departments`.
- **sv15300.qa.shopview.com has only "South Dallas Service Center" and "Fort Worth Fleet Center"** (demo data), the Staging sign-in opens it; its version label v26.53.0-42a1b5e is the one of the main code, so the proof of the fix is the control on Staging.
- "TESTING QA" with a filled QA Branch field, set by DevOps, means: the ticket's site is up, test it.
- In search words: technician listed twice on a line, Deleted user after time entry, line made by API differs from New Line window, retest on ticket site South Dallas.

## L1041 — 2026-12-30 — A fault the developer has already fixed in code is no ticket; and the twelve tests of requirements version 49
- **Before filing a fault on a test site, read the newest commits of the developer's branch.** My Timesheets with a range in the future listed a running clock and showed WO Hours -15.69; Nikola's commit 4c821f5f of the same hour fixes exactly that, only the site did not have it yet. The tests wait for the site's next version (`final/waiting.json`), no ticket. Still wrong there → ticket.
- **An own admin of a lane (`TP_AS`) can open only its first new location:** tests that need a "fresh" location (10008856, 10008857) run one per lane; the other delete tests are tied to TP Main (`loc:` in `onhold-delete.ts`). The set-up on the screen first goes to the test's own location (`hop`).
- **A delete test uses its people up:** move `made/<id>.json` away before the next try, else "Ben is listed" fails.
- Timesheet Activities draws 15 rows and more while scrolling: scroll before saying "nothing for this person".
- **Shop time running:** `/api/technician-tasks/create` with a department and end_date null; check-in takes only a line.
- **Posting results of a rewording round (Ship To):** `ST_SITE=staging ST_ROUND=r34 post_run70.py <section> --only …`, start time in /tmp/claude-0/shipto/r34.start, design lines in judged-r34.json, snapshots before and after.
- In search words: fault already fixed in developer branch no ticket, negative hours my timesheets future date range, lane user cannot open location, staff member listed fails second run.
