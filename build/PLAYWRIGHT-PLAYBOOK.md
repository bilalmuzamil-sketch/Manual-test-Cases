# Playwright playbook — read BEFORE creating, testing or handing over Playwright scripts for ANY feature

**Why this file exists (QA lead, 20 Dec 2026):** *"Save everything from your mistakes and learning related to creating and testing the playwright scripts and everything whoch we ex luded from mudassir's handover today and yesterday. So that going forward when you start creating/testing and handingover the playwright scripts you know which mistakes to not repeat and what to not rediscover whoch have previously discovered already and how to be faster than before and ask me the questions to exclude similar test cases/folders which we excluded when we handdedover the billto to Mudassir and remind me what sort or tests/folder we excluded, so that I can decide easily"*. Standing instruction: Rule 168 amendment of 2026-12-20 (`build/rules/RULES-61-ONWARD.md`).

**How to use it:** §A before any hand-over set (ask him). §B–§D before writing or running any script (mistakes, solved traps, speed-ups). §E when making a suite hand-over-ready. §F to find the tool that already exists. **Anything new learned while doing Playwright work is added here in the same pass** (Rule 127), with its source.

Distilled from the Bill To suite (`build/bill-to/e2e/`, TMS run 62, 15–20 Dec 2026). Lessons are written for ANY feature; Bill To is the worked example. Every bullet ends with its source: `[Lxxxx]` = `build/LEARNINGS-LOG.md` entry (and its addenda), `[README …]` = `build/bill-to/e2e/README.md`, `[PREP]` = `build/bill-to/e2e/HANDOVER-PREP.md`, `[MODES]` = `build/TESTING-MODES.md`, `[PROOF]` = `build/bill-to/e2e/handover/PROOF.md`. Retrieve any entry with `python3 build/testing-tools/recall.py "<words>"`.

---

## A. BEFORE building a hand-over set: ask the QA lead what to leave out (Rule 168 amendment, QA lead 2026-12-20)

**His words (20 Dec 2026):** *"ask me the questions to exclude similar test cases/folders which we excluded when we handdedover the billto to Mudassir and remind me what sort or tests/folder we excluded, so that I can decide easily"*.

Before writing or proving any hand-over scripts for a feature, put ONE question to him (Rules 103/134/151/166 apply: plain words, "A few words used below", my recommendation, a row in `build/WAITING-ON-QA-LEAD.md`). List every kind below, say how many of THIS feature's tests fall in each kind (counted live from the TMS run), name two examples in plain words, and give my recommendation per kind. He ticks what to leave out. Record his answer in the feature's `handover_scope.py` (one rule per kind, his words quoted) — never decide a kind silently.

### The kinds left out of the Bill To hand-over to Mudassir (17–20 Dec 2026) — the reminder list

| # | Kind of test | Why it was left out (plain) | Bill To count | Who decided, when |
|---|---|---|---|---|
| 1 | **Design — how it looks** (area "Design — how it looks") | Judged by measuring the screen and comparing with design pictures; many needed a person to look at the pictures, so a script alone can't give a fair pass/fail | 85 | QA lead, 17 Dec |
| 2 | **Release-day / after-release** (kind "Release-day check" or area "Release day") | Need records made BEFORE the release reached the site; after one run those records are used up and can't be made again | 18 | QA lead, 17 Dec |
| 3 | **Needed a before-release snapshot** ("as today" / "must not change" tests confirmed against values saved on Staging before the release — `stg/BEFORE-VALUES-STAGING.md` §11 B) | Their meaning depends on a before/after comparison that a repeatable script can't redo | 16 (15 were in the set and came out: 251 → 236) | QA lead, 20 Dec |
| 4 | **Customer portal** (area "Customer portal") | Portal only on Staging; real emails read from a mailbox, real test payments through Stripe (which blocks robots at random), contacts must accept invitations | 14 | QA lead, 17 Dec |
| 5 | **QuickBooks** (area "QuickBooks sync") | Need a separate QuickBooks sign-in that ends after ~5 hours, and check an outside system | 11 | QA lead, 17 Dec |
| 6 | **Needed a developer's help** | A record only a developer could prepare (old paid work order, 10000673) or a state ShopView itself can't reach (10006522) | 2 | QA lead, 17 Dec |
| 7 | **No script at all (manual-only)** | Data the product can't create any more (10000959), a setup costing more than three hand runs (10005314), a special location/role setup not yet written (10000935, 10005339, 10005478, 10005479) — named in `e2e/README.md` | 6 | Rule 115 (my call, stated in README) |
| 8 | **One-off checks and helpers** (`tests/zz-*.spec.ts`: probes, seeders, re-checks, Staging-only reads) | Not tests of a requirement; they prepare data or check one moment | all `zz-*` files (`testIgnore`) | Built in, 17 Dec |
| 9 | **Added after the hand-over was built** (10006545–10006549, quick clicks, 18 Dec) | Never in the set until asked; the QA lead chose "A" on 20 Dec: the four quick-click tests go in after two headless + two on-screen proof runs | 5 (4 added, 1 out as kind 10) | QA lead, 20 Dec (W14) |
| 10 | **Needs a special connection setting** (a slowed / throttled connection simulated in the test browser, e.g. 10006545 with `BT_SLOW_RACE=1`) | The result depends on a network setting a normal run doesn't have; it is a disclosed comparison, not a repeatable check | 1 | QA lead, 20 Dec |
| 11 | **A timing race that cannot be proved steady** (the expected message appears only when a click falls in a short gap the app decides — e.g. 10006548, Create Invoice right after picking a payer on Credit Hold) | Failed 4 of 4 proof runs for timing, not product reasons; a hand-over test must pass every time | 1 | Mine, under the QA lead's "A" (added only once proved), 20 Dec |

**🛑 SINCE 28 DEC 2026 ALL KINDS BELOW ARE OUT OF EVERY HAND-OVER WITHOUT ASKING (Rule 168 amendment, his words: "similar needs to be exckuded from every such playwright hand off for ever feature going forward"). Do not ask the question any more: build the set, and TELL him the kinds with this feature's counts. Ship To: 357 of 521 in, 164 out.**

**ALWAYS OUT, no need to ask again (QA lead, 20 Dec 2026, verbatim):** *"mudassir's test should not include anything which requires before release snapshot or a soecial bamdwidth bandwidth setting."* — kinds 3 and 10 are left out of EVERY hand-over set without asking; still NAME them (with counts) in the question so he sees what was left out. Find them with `grep -ln "page.route\|context.route\|emulateNetworkConditions\|BT_SLOW" tests/` (a route that only blocks sign-out or hides a panel is not a connection setting) and the feature's `BEFORE-VALUES-*.md`.

**The question template (copy, fill the counts, keep the plain words):**
> A few words used below: *hand-over set* = the automated tests the automation engineer will run from now on; *before-release snapshot* = values we saved on the site before the feature arrived.
> Before I build <feature>'s hand-over set: which of these kinds should I leave out, as we did for Bill To? 1 Design (N tests) · 2 Release-day (N) · 3 Needed a before-release snapshot (N — always out) · 4 Customer portal (N) · 5 QuickBooks (N) · 6 Needed a developer's help (N) · 7 Manual-only (N, listed) · 8 One-off helper checks (always out) · 9 Anything added after the set is built (ask again each time) · 10 Needs a special connection setting (N — always out) · 11 Timing races that could not be proved steady (N, listed).
> My recommendation: leave out 1–8 and 10, as for Bill To. If you don't answer, I build nothing yet and carry on with other work.

---

## B. Mistakes I made — never again

- **A seed-heavy test with the default limit (21 Dec, L0928).** 10007759 seeds 5 customers and 3 invoiced work orders; the 240 s default ran out at the last step on a slow Staging. Give such a test its own `test.setTimeout(600_000)` when written, not after it fails.

- **A browser-only "hide" leaks into every later test (21 Dec, L0928).** The Bill To harness shares ONE browser per worker (`s.page`); `hideAccountingHub()` adds a route + init script to that browser, so every test after it also has AccountingHub hidden. Test 10007759 (needs AccountingHub ON) passed alone twice and failed twice after 10000789/10000790. Fix: a test that needs the opposite state goes in its OWN FILE with a top-level `test.use({ workplace: … })` (fresh worker → fresh sign-in and browser; Playwright REFUSES a worker option inside a `test.describe`, and that error stops the whole file loading — run `npx playwright test --list <files>` after such a change) and asserts the state it depends on (a 200 answer about an invoice, not the 403 "hidden in this test browser"). Prove such a test both alone AND in the order it will really run in.

- **Boxes in the wrong place on annotated pictures (21 Dec, L0928).** `annotate_v2.py --mark x,y,w,h` takes the SOURCE picture's pixels; for a 2× capture that is CSS px × 2. Half-size numbers drew every box in the top-left quarter. Always open the finished picture and look before sending it.

- **Rewording a test but not its script.** 17 Dec rewording of four design tests changed TMS text only; the 19 Dec final strict run failed all four on words the tests no longer asked for and they were judged by hand. Guard: Rule 169 — `script_for_case.py <id>`, correct the script in the same pass, run strict twice (20 Dec: 6/6, 6/6). [L0926 add. 5]
- **Auto-poster posted 14 FALSE PASSES.** It judged "passed" by `test-finished-1.png` present / `test-failed-*.png` absent, but with `screenshot: 'on'` a failed AND a self-skipped test both leave `test-finished-1.png`. TMS cannot edit/delete results, so 14 correcting Retest results were needed. Guard: failure = `error-context.md` or `trace.zip` or `test-failed-*.png`; never post more passes than the runner's "N passed"; reconcile the post count with the runner's count before trusting it. [L0886]
- **"Posted 28" that posted nothing.** A loop with `… | tail -1` counted iterations while every post died on a ledger assert. Guard: print every result line and read one item back from TMS before calling a batch posted. [L0926 add. 3]
- **Shortening a fixed pause broke a test (Rule 129 miss).** Replacing a 4 s pause with 2.5 s let the auto-opening "New Line" window pop later and cover the Authorizer list. Guard: a locator handler that closes it whenever it appears, not a shorter clock. [L0918]
- **A "page loaded" marker that does not exist on every page variant.** openJob waited for the Bill To field; Internal/No Charge jobs have none by design → four timeouts. Then `.or(...).first()` picked a HIDDEN element in page order and waited for ever. Guard: the marker must exist on every variant; union locators need `.filter({ visible: true })` before `.first()`. [L0919]
- **Our own sign-in helper undid the app's "Change Location"** by writing localStorage `location` on every page load. Guard: write it only when the store is empty. [L0897]
- **A test leaked state into the next file.** File 14 switched location in the browser and restored only the server side; the next test asked for its work order at the wrong location. Seen only in a full one-worker pass. Guard: the `page` fixture saves and restores the four location keys per test. [L0919]
- **A failed role test left the shared sign-in switched** to a restricted user, so the whole next section ran as that user. Guard: record the admin's permission count at worker start; call `/api/exit-switch-user` before any test whose count dropped; if switching back fails, `signInAgain`. [L0858] [L0925 add. 10]
- **Closing the window "Create Invoice" opens cancelled the invoice** — already in the log (L0789) and repeated, costing a test round. Guard: `settleAfterCreateInvoice()` reloads instead; `recall.py "<button or window name>"` before writing any new flow. [L0856]
- **Hours probing something the playbook already had** (part-sale credit needs Net 30 + Charge Account, playbook §Z.4). Guard: `recall.py "<error text>" --kind playbook` FIRST. [L0882]
- **Knowledge that lived only in `/tmp` queue files.** File 08 needed a location that remits to another location; only the old queue scripts set it, so the hand-over suite failed 7 tests. Guard: put such settings in code (worker option + `test.use`), and commit a run's launcher scripts when the run ends. [L0918] [L0926]
- **Writing a stricter test than the case.** A draft asserted "never, even while loading" where the Expected judged the window once its list had filled. Guard: Rule 137 — assert only what the case says. [L0854]
- **Section dump hid steps 3+** because an inline "Source:" quote cut the Expected. Guard: strip each `Source: …` segment up to the next `Step N:`; compare step count with the highest "Step N:" before writing a spec. [L0854]
- **Pictures that did not prove the claim** (row shown but not the total / full reason / paid state) → four follow-up passes. Guard: decide the evidence for EVERY claim before the run. [L0901]
- **A picture taken before the state settled** showed an interim banner while the test's own later check passed. Guard: wait for the state, then take the picture. [L0926 add. 4]
- **Build written as a constant** in a poster → 15 results named the wrong build after a redeploy. Guard: take the build from the run log's `app-version=` line. [L0914]
- **Stretched pauses hid a pop-up.** pace.ts lengthened a 2.5 s pause to 7.5 s; Staging toasts last ~5 s, so the refusal message was gone. Guard: the extra part of a stretched pause ends as soon as a `.q-notification` shows. [L0923]
- **`timeout: 0` means NO LIMIT in Playwright**, not "just look" → nine tests hit the 240 s limit. Guard: a helper's 0 means "look only" in code and is never passed to Playwright. [L0925 add. 6]
- **A side script ran specs without the main runner's settings** (no BT_APP/BT_SSO …) and failed in global-setup. Guard: source one shared env block, never copy the command. [L0925 add. 21]
- **A CSV wiped to a bare header** by opening it for "w" before the new rows were validated. Guard: build + validate, write to a temp file, rename. [L0925 add. 22]
- **Importing a script ran it** and overwrote a committed file. Guard: copy constants; never import a script that does work at import. [L0926 add. 1]
- **sed-made queue scripts**: one rewrote its own wait line to wait for its own "done" (deadlock); a sed edit with a mid-line `#` swallowed the rest of the line. Guard: read the wait line of every sed-made script; syntax-check with the interpreter that runs the tool (`/usr/bin/python3`). [L0926 add. 3, 4]
- **Promised page refreshes skipped** for 5 h. Guard: the per-section routine is post → page refresh → commit → watch. [L0926 add. 2]
- **Release-day checks consumed their own starting state**, so a final pass could not redo two of them. Guard: a release-day check restores its starting state at its end, or the final pass prepares its own pre-release records. [L0926 add. 3]
- **A hand-over set built before the last tests were added.** Five Bill To tests (10006545–49) came on 18 Dec, after the 17 Dec set, and were simply never in it. Guard: a test added after the set is built is asked about again (§A kind 9). [20 Dec, W14]
- **The hand-over kept tests whose meaning rested on a before-release snapshot** (15 "as today" tests); the QA lead had them taken out on 20 Dec. Guard: §A kind 3 is always asked. [L0926 add. 5]
- **A picture taken between two "straight away" actions breaks the race it is testing.** 10006548 took its step 3 picture (~2 s at 2x) between picking the payer and clicking Create Invoice; on the slower second proof run the save finished first, the app showed its Credit Hold banner, greyed the button, and the click timed out — a false fail. Guard: in a quick-click test, act first, picture after; if the moment still did not happen, the test is NOT JUDGED with its facts, never failed. [20 Dec proof qc2] And the opposite trap, found on the next four runs: a click that lands WHILE a save is running can be silently ignored by the app (it greys the button during the save) — no request, no message. Check that the click sent its request; if not, wait for the save and click once more like a person would, and record it. [20 Dec proofs qc1–qc4]

## C. Already discovered — reuse, never rediscover

### Sign-in & sessions
- Same `sv_sso_session` cookie opens QA sites and Staging; carry it host-only; suite needs only `BT_APP` + `BT_WORKPLACE` (+ `BT_SSO`) to switch site. [L0883] [README Run it]
- Staging answers `GET /api/auth/me` with 404 — take `organization_id` from `/api/workplaces`; test the sign-in with `/api/auth/me/fe-permissions`. Find a user id via `/api/staff?search=<email>`. [L0883] [L0858]
- ONE admin session at a time: every quick-login as `admin` ends the previous one (incl. someone else's) → one worker, one Staging job at a time, queues wait for the previous DONE line; a nightly run needs its own account. [L0884] [L0878] [L0925 add. 7] [README nightly]
- Staging SSO cookie has a FIXED end (~24 h); sign out/in returns the SAME cookie; a private (Incognito) window gives a new one. Check without disturbing a job: `fe-permissions` with only `sv_sso_session` → `not_authenticated` = alive, `sso_required` = dead. [L0925 add. 4–5] [README nightly]
- A "new" cookie can be the old one — `cmp` with the saved file before announcing it works; write its end to `staging-sso.expires`; the saved end is an estimate (keeper script pushes it while alive). [L0917] [L0925 add. 3] [L0926 add. 1]
- proof.sh waits near the cookie's end for a DIFFERENT cookie; a part whose sign-in was refused is VOID (moved to `proof/void/`, exit 3, retried after 5 min) — never a test result. [L0925 add. 3] [L0922]
- The app keeps the active location in the browser (localStorage `location`, `timezone`, `country_code`, `current_shop_id`); cookie-only boot leaves it empty → "No active location" greys out portal collection. [README Collect In Portal]
- Restricted roles: `fixtures/roles.ts asUser(…)` = switch-user on the admin session + new context; make records BEFORE switching; always exit-switch-user after. [L0853]

### Waiting & timing
- Replace fixed pauses with waits on what the next step needs (visible element, response, value read back) — 844 pauses was the usual cause of "passes here, fails slower". [PREP finding 1]
- Wait for the request a click sends, never the clock: `clickCreateInvoice()` waits for `invoices/create` (it took 9.3 s once). [L0925 add. 15]
- A window the app opens by itself (e.g. "New Line" on an empty job) is waited for, allowed to finish opening (~700 ms), closed, CHECKED hidden, retried — `closeNewLine()`; locator handler unlimited, `stopAutoNewLine()` when opening it on purpose. [L0918] [L0923] [L0925 add. 1–2]
- Every test that opens a job page uses `openJob()` (phone too), never a bare goto. [L0925 add. 14]
- After a tab click wait for that tab's own content; a menu-search loop must never end silently. [L0925 add. 18]
- Half-loaded pages: `gotoReady()` re-opens the same address (5 tries, last two after 20 s); a GET is retried on timeout/502–504, a WRITE never — unless it can be read back (read-back-then-retry, e.g. complete status). [L0920] [L0925 add. 12, 15]
- `page.reload()` can wait 60 s for "load" → `waitUntil: 'domcontentloaded'` / `reloadPage()`. [L0918] [L0921]
- Measure the site's speed from traces before blaming code (unzip trace.zip, `*.network`, median/p90 by start time); `fixtures/pace.ts` scales fixed pauses ×1–3 (`BT_PACE=0` off). [L0921] [README nightly]
- After "Create Invoice", watch up to 25 s for the payment window on Staging (6 s is too short). [L0892]
- Use `expect.poll` on rows instead of a fixed pause after a location switch. [L0919]

### Screen traps
- Read a label from the element that owns it; CSS `capitalize` means compare `textContent` case-insensitively; buttons "Open Payments"/"Close" are title case app-wide. [L0857] [L0874] [L0915]
- Work order left card (pills, Customer card, Bill To) sits OUTSIDE `<main>` — read from body / `[role=status]`. [L0852] [L0878] [L0913]
- Hidden-but-present elements: a collapsed field is a 1×1 clipped box (`toBeHidden()` says visible) — query by accessible role; `main tbody tr` first() can be hidden → `tbody tr:visible`. [L0853] [L0874]
- Icon ligature words in text ("searchSearch", "No. arrow_drop_up", "$ Credit Limit") — use `getByRole(name, exact)` or strip them. [L0857] [L0875] [L0853]
- Search boxes behind a "Search" button; remembered filters/searches (Status chip, asset-tab search, AccountingHub Customer filter stored per user on the server) must be cleared first. [L0871] [L0873] [L0891] [L0921]
- Filter chips take TYPED full names then tick checkboxes; long pickers (Taxes, ~90 tiers) need typing before picking. [L0871] [L0875] [L0896]
- Quasar select lists are virtual-scrolled and open at the current pick — scroll to top before reading "the first item"; click the visible `label`, not the hidden focus input (`force` still needs a box in view). [L0925 add. 8–9]
- Edit-window address fields are search boxes: first Save only closes the suggestion menu (`saveCustomerWindow()`). [L0857]
- Delete/Reverse need a typed reason before the button enables; a deposit-applying payment lists as $0.00. [L0874] [L0878]
- A new feature can add matching elements (e.g. "Include Payment Link" box) → strict-mode clash; prefer `data-test-id`. [L0896] [PREP h1 table]
- A negative check ("column absent", "no overflow") needs a positive control; a layout check over zero rows proves nothing. [L0857] [L0858]
- Design: automate by MEASUREMENT (colour family, weight, boxes, overlap via `fixtures/design.ts`); borders/roundness/likeness stay a human glance; typical false "fails" (fixed footer overlap, colour thresholds, transparent borders, capital letter only) are judged by picture. [L0858] [L0913]
- PDFs checked by text position (`fixtures/pdf.ts` blocks); legacy design centres address blocks, modern left-aligns. [L0854] [L0857]

### Test data
- Each test seeds its own records through the app's own calls with a run stamp; no cleanup. [README Run it] [L0852]
- Shared sites pile up records (Staging passed 8,000 customers): never rely on "first N rows" or a typed prefix; give each run a unique word at the START of names; find system records by name then full scan. [L0925] [L0925 add. 16] [README nightly]
- Lists search the typed words as one phrase — search the run stamp alone. [L0873]
- Staging data quirks: leading-space names sort first, duplicate names, completing the last line completes the job, freshly made customers/contacts may be missing from pickers for seconds (retype/reopen), pickers show only customers with a contact/asset, Authorizer list needs `is_authorizer` contacts. [L0884] [L0913] [L0914] [L0915] [L0892]
- When a case states an amount, set the tax of every customer the invoice can land on. [L0892]
- Part-sale parts go "Quoted" → Authorize → pick; low-stock parts refuse picking → try the next / remove the request. [L0882] [L0875] [L0870]
- Org-wide switches (document design, location settings) are switched and restored in `finally`, read back. [L0854]
- A redo/resume script decides its start by STATUS, never by balance. [L0895]

### Staging-specific
- Check the feature exists first (`stg/billto_on_staging.sh`); global-setup stops if the site lacks it. [L0883] [README Run it]
- All Staging locations start with "Staging" — pick and check the FULL name; location picker = top-bar "Profile" button. [L0897] [L0896]
- A worker option (`workplace`) per FILE via top-level `test.use` — Playwright refuses it inside a describe. [L0918] [L0926 add. 3]
- Staging half-loads pages ("This section could not load") and sometimes stops answering for ~60 s; the page guard reloads, but a reload wipes on-screen state — redo it once (`payWindow`). [L0920] [L0925 add. 15, 19–20]
- A lost background request ("Network Error" toast) is retried once; a repeat fails. [L0925 add. 13]
- Accounting Hub blocks Reverse on paid invoices — `hideAccountingHub()` hides it in the test browser only (now also answers the restrictions request 403). [README AccountingHub] [L0915]
- A service being down (Accounting Hub 502) is environment, not script — probe it before judging. [L0874] [L0881]

### Posting results / pictures
- `stepShot` at each `// step N` gives one picture per step (on for Staging); take it of the page the line uses (second tab, phone context, portal page). [L0884] [L0896]
- Keep each step's output folder (`--output=…/<step>`) — the next run wipes `test-results/`. [L0857]
- Soft mode (`BT_SOFT=1`) records every check and pictures every step for hand-judged design tests. [L0912]
- A "no email" claim needs a picture with a positive control (`run62/mailbox_list.mjs`). [L0926 add. 4]
- Failures are never auto-posted; they are judged by hand from trace + pictures. [L0884] [MODES §1a]
- Stripe's sandbox checkout can silently ignore "Pay" (no payment request leaves the page; its hidden robot check was loaded) — the test presses Pay again at ~9/21/33 s; after two such stops, stop retrying (CAPTCHAs are never bypassed) and post the last complete run with the gap said. [L0926 add. 4]

### Running long proofs
- Background Bash tasks stop at 2 h; a full pass is ~3–3.5 h (251 × ~42–48 s) → detached, limit 18000 s, wake on the status line. [L0918] [L0920] [L0875]
- The cloud container can restart/pause (idle or mid-run) and kill detached processes; /tmp survives → run in resumable parts (one file per part, skip parts whose JSON exists). [L0865] [L0922]
- Every check-in first confirms the run is alive (`ps … "[p]laywright test"`); wait on a PID, not `pgrep -f` of a name in your own command line. [L0864] [L0897]
- After any restart notice compare the chain's `/proc/<pid>/environ` HTTPS_PROXY with `env`; differ ⇒ kill and relaunch from a fresh shell. "relay: ECONNREFUSED 127.0.0.1" is the container's relay, not the site. [L0925 add. 10–11, 17]
- Never edit a running chain script in place — write a copy and `mv`. [L0919]
- A full pass in one worker is the only run that shows state leaking between files. [L0919]

## D. Faster next time

- Before any new flow, probe or "blocked": `recall.py "<button / window / error text>"` (+ `--kind playbook`) and `build/SITE-FACTS.md`. [L0856] [L0882] [MODES §1]
- Start from the template package (`build/global-search/e2e` → `build/bill-to/e2e`): fixtures boot/api/ui/test, one worker, case id first + `@c<case>` tag. [L0852]
- Automate only what passed by hand; write the probe as the spec. [README intro]
- Reuse the shared helpers that each closed a real flaky failure: `gotoReady`, `clickCreateInvoice`, page guard, `closeNewLine`/`openJob`, per-run name word. [README Hand-over status]
- Start long passes detached and resumable on day one (`proof.sh`, `proof-chain-resumable.sh`); queue every step; one Staging job at a time. [L0918] [L0922] [L0884]
- Judge a run from its FACT lines: summary "N passed", the JSON report, `proof_summary.py` (counts a killed part's passed tests); a killed pass writes no JSON — the log is the record. [L0886] [L0922] [L0920]
- Root-cause each failure from its trace/error-context + pictures, never guess (Rule 165); log it in `automation-fixes.csv`. [L0920] [MODES §2]
- Prefer one shared-code fix over many spec edits — but shared changes reset readiness of all tests, so batch them; fix spec-only when the fault is local. [L0925] [L0925 add. 18]
- Port a suite to another site by host + sign-in + workplace variables only (location ids matched across QA and Staging). [L0883] [L0899]
- Read app behaviour from the served JS bundle (no sign-in) to decide whether a screen check is worth it. [L0896]
- Use a slowdown with `page.route` in the test browser only to reach a race the app prevents at normal speed — and say so in the result. [L0926 add. 4]

## E. Hand-over checklist

1. Ask which mode (Rule 168): TMS Evidence Run or Automation Hand-over Build — wait for his pick. [MODES]
2. **Ask the exclusion question in §A first** (every kind left out of the Bill To hand-over, with this feature's live counts and my recommendation); record his answer in the feature's `handover_scope.py` and `handover-cases.txt`. Bill To: 258 in scope on 17 Dec → 251 with a script (7 manual-only; one of them, 10000887, is now also a before-snapshot test) → 236 after the 20 Dec before-snapshot exclusion. [Rule 168 amendment] [L0911] [L0926 add. 5]
3. Also list hand checks with reasons: data the product cannot make on demand (pre-release invoice, imported invoice, back-dated service), special location setups, real-mailbox emails, Intuit sign-in. [README Not automated]
4. Spec files of left-out tests stay (Rule 115); the hand-over config simply does not select them (`playwright.handover.config.ts` + `handover-cases.txt`, no shell variables). [README Hand-over scope] [MODES §2]
5. Make scripts portable: no machine paths (`evDir()`, `BT_EVDIR`), no secrets (`.env.example`), one-off checks skipped unless `BT_ONEOFFS=1`, Chromium install documented. [PREP findings 2–4, Progress]
6. Replace fixed pauses with waits; add helpers for the site's known traps. [PREP finding 1] [MODES §2]
7. Prove it: whole-file runs, one worker, no retries, headless AND headed (Xvfb), on Staging. READY = passed a headed and a headless whole-file run both started after the last change to its spec or the shared code, no failure since. [README Hand-over status] [MODES §2]
8. Every failure root-caused, fixed, logged (`automation-fixes.csv` + learnings), re-proved; repair rounds via `proof_repair.sh`. [MODES §2] [L0925]
9. Rewording a test already scripted ⇒ correct the script, run it strict twice (Rule 169). [L0926 add. 5] [MODES]
10. README: final status + run conditions for the nightly job — own quick-login account, one run at a time, SSO fixed end, `BT_PUBLIC_API_KEY` from the secret store, ~3 h per pass, pace, unique names. [README nightly] [L0919]
11. Status page (Staging style) showing "proved ready", not "passed once". [MODES §2]
12. Hand over by link to the suite folder (repo access checked); Slack draft only when asked. [MODES §2]

## F. Tools and files that already exist

| Path (under `build/`) | What it does |
|---|---|
| `testing-tools/recall.py` | find earlier learnings / playbook blocks before probing |
| `testing-tools/script_for_case.py` | finds the Playwright script for a case id (Rule 169) |
| `testing-tools/annotate_v2.py` | annotates step pictures (run with `/usr/bin/python3`) |
| `testing-tools/push_results_to_run.py` | writes results into a TMS run (`--screenshots yes\|no`) |
| `TESTING-MODES.md` | the two modes' option text and procedures (Rule 168) |
| `SITE-FACTS.md` · `APP-ACTIONS-PLAYBOOK.md` · `KNOWLEDGE-MAP.md` | per-site facts · app recipes · where every answer lives |
| `global-search/e2e` | original template package |
| `bill-to/e2e/README.md` · `HANDOVER-PREP.md` | how to run, not-automated list, nightly conditions · hand-over prep log |
| `bill-to/e2e/.env.example` · `ci/github-actions-example.yml` | env vars (no values) · CI matrix headless + headed |
| `bill-to/e2e/fixtures/boot.ts` | sign-in, location keys in browser |
| `bill-to/e2e/fixtures/api.ts` | seeding through the app's own calls, run stamp, GET retry |
| `bill-to/e2e/fixtures/ui.ts` | screen helpers: openJob, openCustomer, gotoReady, closeNewLine, clickCreateInvoice, hideAccountingHub, counterSale |
| `bill-to/e2e/fixtures/test.ts` | worker options (`workplace`), stepShot, page/load-error guard, switch-user guard, evDir, soft mode |
| `bill-to/e2e/fixtures/roles.ts` | restricted-role runs via switch-user |
| `bill-to/e2e/fixtures/pace.ts` | scales fixed pauses by measured site speed |
| `bill-to/e2e/fixtures/pdf.ts` · `design.ts` · `parts.ts` | PDF text by position · design measurement · part add/pick |
| `bill-to/e2e/make_mapping.py` → `TMS-MAPPING.csv` | run item → case → spec/test |
| `bill-to/report/handover_scope.py` → `e2e/handover-scope.csv` | hand-over in/out list with reasons |
| `bill-to/e2e/playwright.handover.config.ts` · `handover/handover-cases.txt` | selects only hand-over cases |
| `bill-to/e2e/handover/proof.sh` · `proof-chain-resumable.sh` · `proof_repair.sh` · `proof_repair_rounds.sh` · `proof_more_rounds.sh` | detached, resumable proof passes and repair rounds |
| `bill-to/e2e/handover/proof_summary.py` → `PROOF.md` | per-test result per pass |
| `bill-to/report/make_automation_csv.py` → `automation-tests.csv` · `automation-fixes.csv` | readiness per test · every cause fixed |
| `bill-to/e2e/tests/zz-guard-check.spec.ts` | one-off proof of the switch-back guard (positive control) |
| `bill-to/run62/post_staging.py` · `design_post.py` · `mailbox_list.mjs` | post passes with step pictures · post hand-judged design tests · mailbox picture |
| `bill-to/report/make_staging_csv.py` · `make_progress_csv.py` · `refresh_staging_page.sh` | status-page data and refresh |
| `bill-to/stg/billto_on_staging.sh` · `BEFORE-VALUES-STAGING.md` · `relday/relday.spec.ts` · `qb/s16stg.mts` · `queues/` | feature-present check · before-values · release-day spec · QuickBooks runner · committed queue scripts |
| `bill-to/LESSONS-BILL-TO.md` | Bill To lessons digest |
| `bill-to/stg/final/tools/ev_pics.py` | bannered pictures from an evidence folder's `marks.json` |
| `bill-to/stg/final/final_rule169.sh` | worked example: run the scripts changed by a rewording strict, twice |
