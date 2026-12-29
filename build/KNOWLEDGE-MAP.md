# KNOWLEDGE MAP — "I am about to … — has this been done before, and where is it written?"

**Rule 127 (QA lead, 2026-10-13).** Before starting ANY new suite, task, probe or fix: **(1) run
`python3 build/testing-tools/recall.py "<feature or problem words>"`** and **(2) look up the task below.**
Reuse what is found; never rediscover it. When something NEW is learned, write it into the file this map
names for that kind of thing **in the same pass**, then add or extend a row here if no row would lead to it.

How the stores divide (each fact lives in ONE place; this map and `recall.py` find it):
- **`build/LEARNINGS-LOG.md`** — every dated lesson; the last 14 days in full, older entries moved byte-verified to `build/kb/LEARNINGS-LOG/` (titles in its `INDEX.md`). New entries go at the BOTTOM as `## L0nnn — date — title`.
- **`build/APP-ACTIONS-PLAYBOOK.md`** — HOW to do things on ShopView / TestRail / Jira. Now a small index of every section heading → its part in `build/kb/APP-ACTIONS-PLAYBOOK/`. Add a new recipe to the index file; the size check splits it again when needed.
- **`build/rules/RULES-*.md`** — what we MUST / MUST NOT do. **`build/skills/*.md`** — the procedure per kind of job.
- **`build/<project>/PROJECT-STATE.md`** — per suite: sources, people, environments, runs, data, scripts, open items.
- **`build/testing-tools/`** — shared tools (each starts with a comment saying what it does). Per-run scripts live in `build/<project>/run*/`.

---

## Starting something

| I am about to … | Look here first |
|---|---|
| before any probe, test, or 'blocked' on any ShopView area | build/kb/DIGEST-BY-AREA.md (all learnings by area, every L-entry covered — check_digest_coverage.py) then recall.py "<words>" |
| start a NEW suite / feature | `build/skills/15-NEW-PROJECT-INTAKE.md`; then `recall.py "<feature words>"`; then the "Suites done" table below for the nearest match and its `PROJECT-STATE.md` |
| start testing the test cases of a TMS test run (any feature) — or he says "final pass", "nightly run", "Playwright for the automation engineer" | **Rule 168: ask which of the two first** — `build/TESTING-MODES.md` (option text + how each is done): **TMS Evidence Run** (results + screenshots into the run; Bill To 387, `build/bill-to/stg/queues/README.md`) or **Automation Hand-over Build** (Playwright scripts proved steady headless + headed, link to the engineer; Bill To → Mudassir, `build/bill-to/e2e/README.md`) |
| reword a test (title / preconditions / steps / expected) that already has a Playwright script — or hand over a suite whose tests were reworded | **Rule 169: correct the script in the same pass and run it strict twice on the site** — `python3 build/testing-tools/script_for_case.py <case id>` names it (the TMS edit tools print it); worked example 20 Dec 2026: `build/bill-to/e2e/tests/24-design.spec.ts` (10005401–08) |
| create, test or hand over Playwright scripts for any feature — or build a hand-over set for the automation engineer | **`build/PLAYWRIGHT-PLAYBOOK.md` first** (Rule 168 amendment 2026-12-20): §A the exclusion question + the Bill To exclusion list to remind him; then the mistakes never to repeat, traps already solved, speed-ups, hand-over checklist, tools |
| run an existing suite on a new build or a new environment | that suite's `PROJECT-STATE.md` → its `run*/STAGING-READY.md` / `RESUME-HERE.md`; WO Board: `build/wo-board-tech-view/run498-2026-10-08/staging-all.sh` + `wob-run.sh` |
| retest a ticket / judge a test failure and need a FACT about how to test it (route, sign-in, a site's quirk, a ticket's history) | the **"6. Test Tickets"** session (QA lead 12 Nov 2026: "you can learn from the other session which is specialized for testing"), session `session_014ZFsNoTP2SkbapuXd4xY8v`, branch `origin/claude/heic-upload-iphone-test-sz7h5p`: `git fetch origin` then `git grep -n "<words>" origin/claude/heic-upload-iphone-test-sz7h5p -- build/` or `git show <branch>:<path>` — never check it out. **Facts only (Rule 119)**: its rules, ticket layout and skills are not mine |
| decide the scope of a task | Rule 110 in `build/rules/RULES-61-ONWARD.md` (ask: replacement or general scope) |
| save what I just learned (always, unasked — Rule 127) | the store this map names for that kind of thing; the Stop hook `build/testing-tools/learning_gate.py` checks it (`--status`, `--ack "<why>"`); hooks live in `.claude/settings.json` |
| write a status / report for the QA lead | Rules 98, 99, 103; `python3 build/testing-tools/plain_check.py <draft>` before sending |

## Getting in

| I am about to … | Look here first |
|---|---|
| sign in to a QA branch | `node build/testing-tools/qa-branch-boot.mjs <branch> <route> admin`; playbook §A; WO Board harness `run498-2026-10-08/session.mts` (one sign-in reused) |
| start on a new message while something is still running, or end a turn | Rule 172 · `build/IN-FLIGHT.md` (add the row first; read it at the end) |
| say a run is finished / prove every test was tested on the right site (Staging, QA branch) | `testing-tools/where_tested.py <run> <site word>` · L0995 |
| mark a test Passed in TMS (or check old Passed tests for a new tester) | Rule 171 · `testing-tools/new_qa_gate.py` · first audit `new-qa-audit-2026-12-24.md` · L0949 |
| put tests back to an earlier text | `ship-to/run70/versions_all.py` + `revert_to.py <UTC time>` (TMS keeps every version) · L0975 |
| correct or edit ANY test case (one word or many) | **Rule 177: first `testing-tools/case_edit_guard.py lanes "<words>"`, compare with the writing and build sessions' rules, conflict ⇒ ask him** · **Rule 176: his yes to the exact words first**, recorded with `testing-tools/case_edit_guard.py approve` · **Rule 173**: run the new text first, literally (Ship To: `ST_LITERAL=1`, `run70/proposed_cases.py`), a fresh reader, then write, then `testing-tools/corrected_case_gate.py --check <ids>` · L0969 |
| pass a ticket on its QA branch ("→ QA Status: Passed") | grid every description + How-to-check line × every named view with `build/testing-tools/ticket_coverage_gate.py`; `post_qa_passed.py` refuses without `COVERAGE=` (L0606, skill 09) |
| find the Dashboard (section 12166) tests for given tickets | `build/dashboard-lookup-2026-10-23/RELATED-CASES.md` + `find_related.py` (L0571); runs 525 "Dashboards", 500 |
| list Automated tests changed after automation, and WHY (ticket / PRD version / decision) | `build/wo-board-tech-view/automated-changed-why-2026-10-26/` (`pull_history.py`, `build_rows.py`, PRD version notes via `/wiki/rest/api/content/<id>/version`) (L0574); net-change list `build/wo-board-tech-view/AUTOMATED-TESTS-CHANGED-2026-10-23.md` (L0566) |
| sign in to staging | `build/wo-board-tech-view/run498-2026-10-08/STAGING-READY.md` (THREE cookies: SV_SSO_SESSION, PHPSESSID, CF_CLEARANCE in `/tmp/shopview/app.env`); `build/BLOCKED-shopview-app-session.md`; L0064 |
| sign in to production | playbook §K; `build/ENVIRONMENT-CREDENTIALS.md`; `build/testing-tools/prod-boot.mjs`, `prod-login-boot.mjs` |
| run the WO Board suite (run 498) on production | L0505–L0507, L0510; `run498-2026-10-08/prod-env.sh`, `run-full-prod-1022.sh`, `redo-one-1022.sh`, `pause-at-step-1022.sh`; profile `meName` / `heavyName` |
| reach TestRail / Jira / Confluence | `build/skills/14-ACCESS-RESILIENCE.md`; `build/ATLASSIAN-JIRA-ACCESS-METHOD.md`; `/tmp/testrail/creds.json` keys are `email`, `password`, `host`; `build/testing-tools/tr_client.py` |
| sign a brand-new staging user in for real (a user who never chose anything) | `build/LEARNINGS-LOG.md` L0454 — yopmail inbox + gate cookie; `run498-2026-10-08/c96912-accept.mts` |
| the browser cannot connect (ERR_PROXY_CONNECTION_FAILED) | `bash build/testing-tools/ensure_bridge.sh` before EVERY normal-browser script, the TestRail page scan included |
| the QA branch went to sleep / is down | L0307 (watch the real thing); L0317 (network error → sleep page); `build/testing-tools/wake_branch.mjs`, `wait_branch_up.sh` |
| read a file that is too big to read whole (Rule 128) | `recall.py "<words>" --show 3` (the blocks themselves) · `recall.py --rule N` (a rule + all its amendments) · `recall.py --section "<heading>" --file <path>` · `python3 build/testing-tools/knowledge_health.py` (sizes vs budgets) · `knowledge_health.py shard <file>` / `verify` / `logical` |
| save "before" values ahead of a release, or compare after it (ShopView, AccountingHub, QuickBooks) | Rule 160 · `ship-to/STAGING-READY.md` 2b · ShopView: `ship-to/e2e/tests/82-release-day.spec.ts` MODE=save/check, `63`, `92-before-users` · QuickBooks: `testing-tools/qbo/before.mjs save\|check "<company>"` (L0978) |
| change a shared tool, hook, rule, skill, store or a suite's runner (Rule 129) | first `git grep` what depends on it; `python3 build/testing-tools/selftest_workspace.py` before and after (`--compare <ref>` for regressions); break it on a throwaway worktree to prove the guard; add a self-test check for anything newly load-bearing |
| store a secret | `/tmp` only, chmod 600; `python3 build/testing-tools/scan_secrets.py --staged` before every commit (Rule 82) |

## Making the data a test needs

| I am about to … | Look here first |
|---|---|
| create technicians, customers, assets, Approved work orders, leads | the plain-English blocks in `build/wo-board-tech-view/run498-2026-10-08/ruling-rewrites-2026-10-12/preconds-trim/build_preconds.py` (TECHS, CUST, WOS, COMPLETE); by script: `run498-2026-10-08/staff.mts`, `data.mts`, `case-seed.mts`, `e84-seed.mts` |
| bring a work order to Review / Complete / Invoiced / Paid | `COMPLETE` block in `build_preconds.py`; `run498-2026-10-08/s4-batchG.mts` (real Invoiced and Paid) |
| put shifts on the Schedule | `run498-2026-10-08/shifts.mts`; Rule 125 + `qa-set-tz.mjs` / `tz-match-check.mjs` first |
| a technician cannot clock in ("already clocked into different line") | L0316 (`FRESH_CLOCK=1`); `run498-2026-10-08/clockout.mts` |
| need a second organisation | `run498-2026-10-08/orgb-*.mts`; playbook "§X — CREATING A SECOND ORGANISATION ON A QA BRANCH" (there are two §X sections) |
| see the screen as another person | `run498-2026-10-08/viewas.mts` (switch-user); impersonation: `imp-batch.mts` |
| prove a role is default / change permissions | Rule 118 (Reset To Template, Save is the tell); `run498-2026-10-08/role-restore.mts`; `build/CUSTOM-ROLES-PERMISSION-VIU-PROCESS.md` |

## Testing particular kinds of behaviour

| I am about to test … | Look here first |
|---|---|
| a drag-and-drop board (cards, columns, reassign, reorder) | `run498-2026-10-08/s3-batch*.mts`, `s4-batch*.mts`, `s9-batch*.mts`, `wob.mts` (shared page actions) |
| a lead-technician change and its history | L0304 (the work order's log, not the line's); `c96962-rerun.mts`; C96962 is the model test (L0305) |
| keyboard focus / tab order | `run498-2026-10-08/kbd-batch.mts`, `probe-kbd.mts` (roving focus: one tabindex per board) |
| an offline / failed-save alert | L0317 (QA branch → sleep page; judge offline on staging); `s4-batchD.mts` (refused request instead) |
| anything with times or time zones | Rule 125; L0312 (the harness shows UTC), L0313; `tz-match-check.mjs`; a two-day test: "different day" must hold in the zone the report uses (PKT midnight ≠ UTC midnight); **L0724: America/Edmonton is UTC−6 in winter 2026 — compute expected local times from the UTC instant with zoneinfo** |
| run tests in TMS / Credit Terms QA site (sv-11638) | L0719 (TMS API), L0721–L0767 (seeding, shared Admin, vendor Taxes, Public API search, QuickBooks not connected, past-dated invoices, Reverse, PO → vendor invoice, imports; Accounting-module-only features, A/P Aging vendor filter, Staging move L0726); `build/credit-terms/run66/` scripts and `tms_push.py`; state in `build/credit-terms/PROJECT-STATE.md` |
| Google Analytics events / reports | L0314, L0375 (keep every uid; day 2 = later Pakistan-time day; ga_calc.py <folder>); playbook "GOOGLE ANALYTICS CHECKS WITHOUT GOOGLE ANALYTICS"; `ga-week.mts` + `ga_calc.py`; by hand: `ruling-rewrites-2026-10-12/HOWTO.html` (F12 → Network → filter `collect`) |
| report filters (Sales By Customer, Parts Velocity, Inventory Value) | `run498-2026-10-08/medium-batch.mts`, `prod-filters.mjs` (same clicks on production) |
| Parts pages keeping a filter (Purchase Orders, Vendors, Vendor Invoices) | `parts-filter2.mts`; the filter is the Search box at the right of the page header |
| run a whole TMS run of a REPORT feature (data made from each test's set-up, steps followed, pictures, results posted) | `build/technician-production-run/RESUME.md` and `e2e/` (data.ts, steps.ts, engine.ts, rules.ts, special.ts, sched.sh), `post_run90.py`; L0987, L0988, L0989 |
| check a feature for regressions before its release (same steps on Production and Staging, words compared by script) | L0985; `build/ship-to/regression/` (PLAN, RESULTS, regdiff.py) and `build/ship-to/e2e/reg.ts` + `tests/130..142-reg-*` |
| test a released feature on production / plan what comes after a release | Not done: Rule 126 amendment (29 Dec 2026), the Staging run is that test; only for a very genuine reason, put to the QA lead first |
| whether something is a regression | Rule 121 (same on production ⇒ not a regression); `build/PROD-VS-STAGING-COMPARE-METHOD.md`; `run498-2026-10-08/prod-*.mjs` |
| sign-out / session changes in another tab | L0311 (pause and read the stack); `freeze-diag*.mts` |

## Recording results and changing test cases

| I am about to … | Look here first |
|---|---|
| write results into a TestRail run | `python3 build/testing-tools/push_results_to_run.py` (playbook §W); Rules 113, 122, 123, 124 |
| move tests waiting on a fast-follow ticket out of a run | `python3 build/testing-tools/fast_follow_sweep.py --run N --suite-root <id>` (dry run, then `--write`); L0561 (QA lead 21 + 23 Oct 2026) |
| attach annotated screenshots | `build/testing-tools/annotate_v2.py SRC OUT --scale 2 --mark "x,y,w,h:good|bad:text"` (coordinates in 2x pixels); Rule 116; `size_pics.py` for Jira |
| edit ONE TestRail case safely | `python3 build/testing-tools/safe_case_edit.py <id> <fields.json>` then `served_page_scan.mjs` (make `<OUT>/evidence/` first; needs `ensure_bridge.sh`); playbook §J |
| rewrite a test that passed on a ruling | Rule 114(d) as amended 2026-10-13 (the QA lead's ruling = one dated line, never our chat; anyone else's = word for word); worked set `build/wo-board-tech-view/run498-2026-10-08/ruling-rewrites-2026-10-12/` |
| shorten / fix preconditions without losing anything | `preconds-trim/build_preconds.py` (shared blocks); skill 18; L0305 |
| tell the automation engineer what changed | Rules 65/71; `ruling-rewrites-2026-10-12/FOR-ENGINEER.md`; check the automation flag LIVE first — Vladimir changes it (`automated_edit_scan.py` reads every case's history) |
| delete test cases | snapshot first: `run498-2026-10-08/case-deletes-2026-10-12/` |
| find what the QA lead or the PO answered earlier | `python3 build/testing-tools/find_ruling.py "<words of the question>"` (searches this session's transcript); the run comments; `RESUME-HERE.md` |

## Tickets and questions

| I am about to … | Look here first |
|---|---|
| prepare or file a Jira ticket | `build/skills/06-DEFECT-PREP.md`; Rules 62, 110, 112, 113, 116, 120; label `board-tech-view` for WO Board; `jira.sh` takes a body FILE; Product Area `customfield_10153` |
| give him a test's run link | `python3 build/testing-tools/test_link.py <run> <C-ids…>` — read live, never from memory (L0450, L0460) |
| ask a developer for access or help | Rule 107 amendment 2026-10-12: first test what the PRODUCT owns on the QA branch; an ask is the last step (L0314) |
| send the PO questions | `build/testing-tools/make_question_sheet.py`; skill 07; a Google Sheet editable by @shopview.com |
| decide whether something is really blocked, or waits for a developer/colleague | **`unblock_gate.py <case id>` = 0 first (Rule 157, 26 Dec 2026; ways written in `build/unblock-ladder.json`); old-data records without a developer: L0983, `ship-to/e2e/rules30.ts`, `tests/118`** · Rules 97, 104, 107; `python3 build/testing-tools/blocker_gate.py --check <claim>`; `ls build/BLOCKED-*.md` |

---

## Suites done — find the nearest one and reuse its work

| Suite | Where | What it is good for next time |
|---|---|---|
| **WO Board & Tech View** (epic SV-10043, run 498, Oct 2026) | `build/wo-board-tech-view/PROJECT-STATE.md` | drag-and-drop boards, lead technicians, Schedule shifts, display/field/density preferences, analytics events, keyboard focus, regression across List/Parts/Reports, staging-ready one-command runs |
| Global Search V2 | `build/global-search/PROJECT-STATE.md` | Playwright e2e specs (`build/global-search/e2e`, the sign-in fixture other harnesses reuse), search ranking, staging seeding |
| Inline Add and Edit Parts | `build/inline-add-edit-parts/PROJECT-STATE.md` | parts on work orders, TestRail render repair (`render-repair-2026-08-31/`), served-page scan tool |
| Report Suite | `build/report-suite/PROJECT-STATE.md` | report pages and their filters |
| Schedule | `build/schedule/PROJECT-STATE.md` | Schedule screens and shifts |
| Filters | `build/filters/PROJECT-STATE.md` | list filters |
| Custom Roles & Permissions | `build/custom-roles/PROJECT-STATE.md` | permission checks after every release |
| Fees & Discounts | `build/fees-discounts/PROJECT-STATE.md` | pricing |
| Simple Flow / Simple Flow V2 | `build/simple-flow/`, `build/simple-flow-v2/PROJECT-STATE.md` | V2/upgrade method (skill 17) |
| Invoice UI Refresh · Invoice Design Selection · Printer Friendly WO · Digital Inspections V2 | `build/invoice-ui-refresh/`, `build/invoice-design-selection/`, `build/printer-friendly-wo/`, `build/digital-inspections-v2/` (each `PROJECT-STATE.md`) | invoices, printing, inspections |
| I am about to test the A/R & A/P aging reports (SV-11315, sv11315, TestRail group 90418, run 557) | `build/aging-reports/PROJECT-STATE.md` · L0619 |
| write a test result comment (any status) | `build/skills/RESULT-COMMENT-FORMAT.md` (Rule 148, approved 9 Dec 2026; L0764) |
| work with ShopView on a v26.50.x QA site (pages, parts, part sales, credits, deposits, Accounting Hub, sign-in, reports) | `build/APP-ACTIONS-PLAYBOOK.md` § "HOW SHOPVIEW WORKS ON v26.50.x" (read first), part 044 §Z (part sales, credits), `build/SITE-FACTS.md`, L0874–L0882; `python3 build/testing-tools/recall.py "<words>" --kind playbook` before any probe |
| get unblocked / ask the QA lead / call something Blocked | **Rule 164 first: search how the same SHAPE of problem was handled before** (`recall.py`, the project LESSONS/PROJECT-STATE/RESUME/OPEN-QUESTIONS, his earlier answers via `find_ruling.py`); covered ⇒ apply and say "handled as on <date>"; the question leads with the precedent. **Rule 165: no guessed cause without a fresh check** (`plain_check.py` enforces). L0890 |
| make a status / progress / testing report page (artifact) for any project | **Rule 163 first: ask which style, offering https://claude.ai/artifact/SeNDKkFD7BvPfXKHEraShA (Staging progress, he loves it) and https://claude.ai/artifact/UVnj6Ek1Azt5aZ9RN2w1oD (test-site snapshot)**; sources `build/bill-to/report/pages/staging/`, `build/bill-to/report/pages/test-site/`; data scripts `build/bill-to/report/make_staging_csv.py`, `make_progress_csv.py`, `make_status_csv.py`; L0885 |
| test Bill To (TMS run 62, QA site qb1) | **`build/bill-to/LESSONS-BILL-TO.md` first (every Bill To learning by topic, L0767–L0882)**, `build/bill-to/PROJECT-STATE.md`, L0813 (pages remember Status filters — clear first; retest captions; one prefix), L0812 (build marker changed mid-day — read app-version meta before posting; retest of fixed tickets), L0811 (portal deposit links only from sv12289 — CORS; Stripe Sandbox checkout in frames; s20.mjs; SV-14105), L0810 (batch invoice = AccountingHub "Print N selected", customer page print = statement, s19.mjs), L0767, L0768 (QuickBooks company QA 1 CA, company chooser route), L0777–L0780, L0794 (Design tests: pictures on the TMS case, picture-only styling = PO question), L0809 (regular bugs from a feature test, Staging session from today's sign-in stg_session.mjs, scrollable report ≠ bug), L0808 (why our tickets went Obsolete + genuine_gate.py before any defect), L0807 (AccountingHub on qb1: Go live page, routes, S-NNNNN numbering, import backlog delays, deposit before Complete, s18.mjs), L0806 (Rule 112 exception for Bill To only; one media token uploads several ticket pictures; design pictures stay local), L0805 (Customer Portal on sv12289: contact sign-ups via plus-address + Gmail, portallib/sp16/p89; this portal build lacks S16 → Blocked; first QuickBooks send for a new customer always fails once; QA sign-in ~9 h), L0804 (QuickBooks name twins: a ShopView rename renames the QuickBooks customer too — rename inside QuickBooks; System Failure rows clear with Export; qbread rename/new/customerById; s16.mjs runner), L0803 (qb1 QuickBooks mappings from another company fixed with p83_qbmap.mjs; read QuickBooks customers via options sync; twin trap), L0802 (blocked Bill To tests read against the app code: stale page, paid reopen, twin names, Change Customer, accounting on QA sites), L0801 (email-arrives tests via plus-addresses + Gmail connector, s09mail.mjs), L0800 (Public API tests on qb1, tms_unstage.py undoes a Staging move, API changelog = docs/api/v1/changelog.md), L0799 (app source code ShopView/shopview + switching an organization feature on a QA site, p81_flags.mjs), L0798 (recall.py now indexes every committed note and script; check_recall_coverage.py), L0797 (TMS title-prefix sweep tool `tms_prefix_sweep.py`, Rule 133 in TMS), L0796 (invoice made behind the screen at a "To this address" location prints ", ," = SV-14079 is our artefact; QuickBooks link per location; QuickBooks export expires daily), L0795 (job queue, session location, contact department) (location guard, remit, design switch, routes) |
| test Ship To (TMS run 70, sites sv13430 / qb1) | **`build/ship-to/PROJECT-STATE.md`** + `RESUME.md`; per-test plan `build/ship-to/run70/PLAN.csv`; runner `build/ship-to/e2e/run.sh`; **the whole run once more on Staging: L1017 + L1019, `build/ship-to/stg/make_round.py` + `start_round.sh`; run shows old wording: `testing-tools/run_update_versions.py`** |
| write / run the Bill To Playwright tests (for the QA person, Claude, the nightly run) | `build/bill-to/e2e/README.md` (run steps, env vars, status per section), `fixtures/roles.ts` (restricted-role tests via switch-user), `fixtures/api.ts` (seeding), `make_mapping.py` → `TMS-MAPPING.csv`; L0852, L0853 (hidden Address 2 trap) |
| find which screen / menu holds a control (no recorded route) | L0780: fetch the site's page scripts (index → chunks, loop until none missing) and grep the visible text; then walk it with a probe |
| read or compare anything INSIDE QuickBooks (invoice, credit memo, cheque, tax report), use a QuickBooks sign-in the QA lead sent | **`build/testing-tools/qbo/`** (serve · company · read · full · rep · names · add_tax_ca), L0934 |
| save a learning so it is found again | L0935, `build/testing-tools/prove_recall.py` + `recall_questions.json` (add a question in the words you would search with) |
| find which QuickBooks company a ShopView site syncs to / QuickBooks accounts | playbook part `build/kb/APP-ACTIONS-PLAYBOOK/056-quickbooks-sandbox-companies-which-site.md`, L0768, L0746 |
| sign in to Staging or a QA site (ShopView or QuickBooks) — which cookie, which host, is it still alive | playbook part `build/kb/APP-ACTIONS-PLAYBOOK/056-quickbooks-sandbox-companies-which-site.md` (SIGN-IN QUICK GUIDE), `build/testing-tools/signin_check.mjs`, `build/testing-tools/qb_link_map.mjs`, L0770 |
| know what is switched on / connected on a test site (Accounting Hub, QuickBooks, portal, which org, sign-in, limits) before probing or calling something new or blocked | `build/SITE-FACTS.md` (Rule 156; printed at session start) |
