# ShopView App Actions Playbook — Proven Per-Action Recipes (NON-SECRET)

> ## 🔎 NEVER GIVE UP ON A BLOCKER WITHOUT SEARCHING THE REPO FIRST (user directive 2026-08-28)
> Almost every "this is impossible" in this workspace has already been hit, solved, and written down.
> Before telling the user something cannot be done, spend two minutes searching — **use the EXACT ERROR
> STRING as the search key; that is what finds it.** Targeted greps / bounded slices only — never bulk-read
> "to get oriented".
> ```
> grep -rn "<exact error string>" build/ --include=*.md | head -20
> grep -rn "<endpoint | tool | symptom>" build/APP-ACTIONS-PLAYBOOK.md | head -20
> ls build/*/FINDINGS.md 2>/dev/null            # past per-ticket investigations
> git log --all --oneline --grep="<keyword>" | head -20   # someone may have fixed it in a commit
> ```
> **🔴 STEP 0 IS `git fetch origin` — ALWAYS, before you measure or report ANY repo fact.** A stale
> checkout answers confidently and WRONGLY with no signal it's stale.
> **OTHER SESSIONS' BRANCHES — FACTS ONLY, NEVER RULES (Standing Rule 98).** Other sessions keep their
> own copies (for example `origin/claude/slack-session-0sxnd9`, which has its own `build/rules/` and
> `build/skills/`). You may search them for FACTS — an access method, an endpoint, a known problem with
> a test site and how it was solved — without checking them out:
> ```
> git fetch origin                                                              # STEP 0, never skipped
> git grep -n "<exact error string>" origin/claude/slack-session-0sxnd9 -- build/ | head -20
> ```
> **Never take a rule, standard, procedure or rule number from them.** My rules are this copy's
> `CLAUDE.md` and my own `build/` process docs. Another copy's rules may be numbered or worded
> differently — that is expected; don't compare, report or sync it. **"Not on this branch" is still
> never proof that a fact doesn't exist** — search before saying something can't be done.
> **Find it → use it, say where. Can't → report the exact searches you ran. Solve something new →
> write it down the same pass** (Rule 27).

> ## ⛔ BEFORE ANY APP ACTION: run the 30-second pre-action check in **§U.0**
> Five questions — have I done this before · **is there more than one surface for this action and am I
> on the one the product uses** · whose state am I changing · will I have the evidence · does the setup
> match what the ticket requires. It exists because a mistake already written down here got repeated
> anyway (SV-8779 → SV-8815). **§U.0b** lists the four harness traps that eat an hour each.
>
> **Looking for a route, a control id, or a limit? → §W, the navigation map.** Routes that work and the
> four that render but are dead · every `data-test-id` by the action you want · the five reads that lie
> and what to read instead · the field-name and length limits. **Check §W before hunting the DOM.**
>
> **Building evidence or a Jira comment? → §V.** Frozen states, real geometry, the annotation rules,
> and **§V.9/§V.10**: generate the comment with a script, lift content rather than retyping it,
> tone-gate it, and **one complete comment instead of a chain of corrections**.

> ## 🟥 READ-FIRST — NEVER RE-DISCOVER
> **Every test / VIU / staging worker MUST read this playbook (the "STAGING ACTION
> RECIPES" index directly below) AND `CLAUDE.md` "Durable key facts" BEFORE doing ANY
> staging/QA action** — create a WO, add a part, add a fee/discount, switch a role,
> change location, hit an endpoint, drive a UI flow, log into Jira, push to TestRail.
> **REUSE the recorded recipe — do NOT re-derive an endpoint / ID / payload / UI path /
> gotcha-fix that this session (or another) already proved.** Re-discovering known
> actions from scratch wastes testing time; that is exactly what this file exists to
> prevent (user directive 2026-07-27).
>
> **The MOMENT you discover a NEW working recipe** (a new endpoint, payload field, ID,
> UI click-path, or the concrete gotcha-fix that unblocked success) — **append it here
> immediately, in the same session.** Success-proven knowledge ONLY (never failed
> attempts / dead-ends), per "Keeping this current" at the bottom. This is Standing
> Rule 27 in `CLAUDE.md`. **NO SECRETS EVER** — cookie NAMES only, never values.

**How to use this.** This is the durable "how to do X in ShopView" reference, mined
from ~2.5 weeks of committed test artifacts (VIU runs, the by-role regression run,
custom-roles run 312, and the bug-fix re-test). Each recipe gives the concrete
**UI path** (click-path from the top nav + SPA route), the **API endpoint(s)** the
button actually calls (verb + key payload fields), **Preconditions**, the
**Gotcha/Unblock** that got the action working, and a **Confidence** grade. Use it
so future runs *reuse* a proven procedure instead of re-researching each action.
When you need to do something listed here, follow the recipe; only re-investigate
genuinely new actions, and then **add them here** (see "Keeping this current").

> **Access/setup** (cookies, MITM bridge, boot2 hydration, quick-login, role
> assignment, restore) is in **`build/TESTING-RUNBOOK.md`**. Non-secret **ids and
> rules** (staff_id, org id, role ids, enforcement model) are in **`CLAUDE.md`**.
> **NO SECRETS EVER** — every value below is a non-secret identifier or an endpoint.

**Confidence legend:** `High` = executed end-to-end with the endpoint + HTTP status
observed in the artifacts. `Medium` = affordance/gate confirmed but full flow not
driven in the harness. `(verify)` = named in the task/spec but **not** directly
evidenced in the committed artifacts — confirm before relying on it.

**Base URLs:** SPA `https://app.staging.shopview.com` · API
`https://api.staging.shopview.com` (all `/api/...` paths below are on the API host).

---

# STAGING ACTION RECIPES (quick-reference index)

Consolidated, copy-paste-ready staging/QA recipes so no worker re-discovers a proven
action. Each is terse: **what · method+endpoint (minimal payload) · the gotcha · helper
location · source**. Fuller per-action detail (UI click-paths, confidence grades) is in
the sections further down (Navigation Map, WORK ORDERS, PARTS, etc.) and in the dated
"proven" appendices. **Helpers live in `build/testing-tools/`** (`staging-admin.mjs` =
`login()`/`api()`/`changeLocation()`; `staging-boot2.mjs` = `boot2()` SPA hydration;
`staging-bridge.mjs` = fresh MITM bridge; `testrail-api.mjs` = TestRail). **Do NOT invent
any endpoint/ID not recorded here or in `CLAUDE.md`** — if only partly known, it is marked
"(verify)".

**Index:**
[A. Auth & session](#a-auth--session) ·
[B. Environment / location](#b-environment--location) ·
[C. Work Orders](#c-work-orders) ·
[D. WO Lines](#d-wo-lines) ·
[E. Parts](#e-parts) ·
[F. Adjustments / Fees & Discounts](#f-adjustments--fees--discounts) ·
[G. Roles & permissions testing](#g-roles--permissions-testing) ·
[H. Settings](#h-settings) ·
[I. UI automation (Quasar)](#i-ui-automation-quasar) ·
[J. TestRail API](#j-testrail-api) ·
[K. PRODUCTION access & fix-verification](#k-production-access--fix-verification-sv-8721-proven-2026-07-29) ·
[R. PRODUCTION: work order → INVOICE seeding](#r--production-seed-a-work-order-all-the-way-to-an-invoice-proven-2026-08-10-sv-8769--sv-8814) ·
[L. Git practice with parallel workers](#l-git-practice-with-parallel-workers) ·
[M. Figma: extract ALL frames from a design link](#m-figma-extract-all-frames-from-a-design-link-proven-2026-07-31-filters) ·
[Jira/Confluence access](#jiraconfluence-access)

**Dated "proven" appendices (same index, later sections):**
[§AB. "Honest notes" are not an excuse to skip a check](#ab--honest-notes-are-not-an-excuse-to-skip-a-runnable-check-hard-rule-2026-09-03) ·
[§AC. PRINTED DOCUMENTS: QA a print-layout ticket](#ac--printed-documents-invoice--estimate--credit-memo-how-to-qa-a-print-layout-ticket-proven-2026-09-10-sv-9870--sv-9849--sv-9857) ·
[§AD. THE BEFORE-vs-AFTER EXHIBIT](#ad--the-before-vs-after-exhibit-how-to-build-the-one-picture-an-executive-actually-reads-standing-rule-73-2026-09-10) ·
[§AE. CORE RETURNS: seed one from scratch](#ae--core-returns-seed-one-from-scratch-on-a-part-sale-or-a-work-order-qa-leads-recipe-2026-09-18) ·
[§AF. INVENTORY PURCHASE ORDERS](#af--inventory-purchase-orders-package-quantities-the-two-receive-screens-and-the-four-things-that-look-broken-but-are-not-proven-2026-09-10-sv-9833) ·
[§AG. "The button is enabled and nothing happens"](#ag--the-button-is-enabled-and-nothing-happens-how-to-turn-that-into-a-finding-instead-of-a-shrug-proven-2026-09-10-move-part-to-line) ·
[§AH. CUSTOMER CREDITS: issue, attach, cancel, read state](#ah--customer-credits-issue-one-attach-it-to-an-invoice-cancel-it-and-read-its-state-proven-2026-09-18-sv-9697)

---

## A. Auth & session
- **Quick-login (admin/tech):** `POST /api/quick-login {key:'admin'|'tech'}` → 200 + a fresh
  `PHPSESSID`. Gated by valid session cookies. Prefer quick-login SSO over raw-cookie API (raw
  can 409). Both `{key:'admin'}` and `{key:'tech'}` return 200 on staging (tech-403 is fixed;
  on qb, tech quick-login is FLAKY — retest each run). Helper: `login(key)` in `staging-admin.mjs`
  (returns `{sessCookie, data, status}`; rebuilds cookie with the fresh PHPSESSID, keeps
  `cf_clearance` + `sv_sso_session`). *Source: CLAUDE.md Durable key facts.*
- **Cookie names / domain (values are SECRETS — `/tmp` only, NEVER in repo):** `sv_sso_session`,
  `PHPSESSID`, `cf_clearance`; staging domain `.staging.shopview.com`, qb domain `.qa.shopview.com`.
  Helpers read them from `/tmp/cln/cookies.json`.
- **Cookie lifetime ~24 HOURS** — expire only after ~24h OR a new deployment; they do NOT expire
  after ~1h (plan long VIU runs in one window). A 401 `sso_required` / 409 before 24h ⇒ suspect a
  deployment or stale set → re-request cookies. *Source: CLAUDE.md.*
- **Diagnostic ladder:** no cookies → 401; `sso_required`/only sso+cf → 409; **poisoned shared
  PHPSESSID → 500 on everything** (API root still 200). Fix a poisoned session: re-run quick-login
  `{key:'admin'}` WITHOUT sending the old PHPSESSID → fresh PHPSESSID → all 200 again.
- **Chromium UI automation (boot2 hydration):** Chromium can't TLS through the egress proxy directly.
  `boot2(roleKey, opts)` in `staging-boot2.mjs` does quick-login → optionally `change-location` →
  reads `GET /api/auth/me/fe-permissions` → seeds cookies + localStorage (`user`,
  `fe_permissions_wrapper`, `token`) THEN navigates (the DEV login BUTTONS don't reliably work).
  It points Playwright at `$HTTPS_PROXY` (read LIVE — port rotates). Exits code 2 with
  `COOKIES_EXPIRED` on a 409. *Source: CLAUDE.md, TESTING-RUNBOOK.md.*
- **Fresh MITM bridge (fallback when the direct proxy path fails):** `staging-bridge.mjs` — a small
  local proxy that accepts Chromium's CONNECT and relays via Node fetch (honours
  `NODE_USE_ENV_PROXY=1` + `NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt`). Reads `$HTTPS_PROXY`
  live; **rebuild every run, never hard-code the port.** Prints `BRIDGE_LISTENING 127.0.0.1:<port>`;
  launch Chromium with `--proxy-server=http://127.0.0.1:<port> --ignore-certificate-errors
  --no-sandbox --ssl-version-max=tls1.2`.
- **node-fetch / undici proxy gotcha:** node-fetch IGNORES the proxy → use **undici `ProxyAgent`**
  (or Node global `fetch` with `NODE_USE_ENV_PROXY=1`). *Source: CLAUDE.md Simple Flow env note.*
- **⭐ QUICK-LOGIN ON SHOPVIEW — the CORRECT method (QA-lead ruling, proven sv9500 build v26.35.6-4b694be,
  2026-08-28). Read this before ever touching quick-login:**
  1. **PROBE FIRST.** `GET /api/auth/me/fe-permissions` on the API host. **If it returns 200 you are
     already logged in — DO NOT call quick-login.** (`/api/auth/me` 404s on this build; use fe-permissions.)
  2. **Call quick-login ONCE per run, and ONLY to CHANGE ROLE.** Every call rotates your session.
  3. **Take the new `PHPSESSID` from the `Set-Cookie` — INCLUDING when the response is 403.** A 403 from
     quick-login is **not** a failed login; it still logs you in. **Leave `sv_sso_session` alone; it does
     NOT rotate.**
  4. **NEVER reuse a cookie jar after a 409 "Session has expired."** That response hands back a **DEAD
     PHPSESSID that 409s forever.** **Disable cookie persistence** so a poisoned value can't be stored and
     reused. (This — not a short TTL — is what made the session "keep dying": a poisoned PHPSESSID kept
     getting reused.)
  5. **NEVER call quick-login while another session is using the same account** (e.g. the user's own
     browser is open on the branch). That is what LOGS THE USER OUT. Two *normal* browsers coexist fine;
     a quick-login rotates the shared account's session and kicks the others. **CONFIRMED LIVE 2026-08-28:
     the QA lead's own browser on `sv8504.qa.shopview.com` WAS logged out the moment I quick-logged-in on
     the same account — OBSERVED-MECHANISM, not inferred.** ⇒ For same-user testing where you don't need to
     change role, use the localStorage-seed bypass below (no rotation, user's browser untouched).
  6. **CAPTURE the rotated PHPSESSID with a DIRECT node fetch (or a network-response listener) — an
     IN-PAGE `page.evaluate(fetch)` CANNOT read `Set-Cookie`,** so the context keeps the OLD (now-dead)
     PHPSESSID and every later call 409s. Proven 2026-08-28: direct-fetch captured PHPSESSID → fe-permissions
     200 alive end-to-end; in-page fetch → 409. This is the exact mechanism behind the "morning worked, then
     failed" drift. **How NOT to over-generalize this into "never quick-login": see
     `build/LEARNING-DISCIPLINE.md`.**
- **⭐ PER-TICKET QA BRANCH (`sv####.qa.shopview.com`) SPA UI — when you DON'T need to change role, SEED
  localStorage instead of logging in at all (proven SV-8504, 2026-08-28). This is the DEFAULT for testing
  as the current user, and it never disturbs the user's own session:**
  - **Do not click `button_quick_login_admin` here** — the user's browser is on the same account, so per
    rule 5 above it would log them out. (This was the whole cause of the "session keeps expiring" saga.)
  - **The symptom without quick-login:** the raw API works with the cookies (`fe-permissions` → **200**),
    but the *SPA UI* still redirects every route to `/login`, because a fresh headless browser has empty
    `localStorage` and cannot complete the Google-SSO round-trip that a real browser uses to hydrate.
  - **✅ THE BYPASS — seed `localStorage` from the live API, no login action at all:**
    1. Set the 3 cookies (domain `.qa.shopview.com`); `page.goto('/')`; confirm `GET
       /api/auth/me/fe-permissions` → **200** (session valid). If 409, the `sv_sso_session` is genuinely
       expired — ask for a freshly-grabbed one (grab within ~seconds of the user viewing the branch).
    2. Fetch `GET /api/auth/me/fe-permissions` (→ the `data` object) and pick a staff id from
       `GET /api/staff?...` (any admin). `POST /api/iam/change-location {workplace_id, workplace_timezone}`.
    3. Seed these keys, then navigate:
       `localStorage.user = JSON.stringify({data:{details:{user_id:<staffId>, first_name, last_name, email,
       avatar_url:null, clockable:false, default_workplace:<WP_ID>}, permissions:<fe.fe_permissions>}})` —
       **`default_workplace` is REQUIRED** (`userHasDefaultWorkplace()` reads it; without it the router
       bounces to `/administration/locations`); `localStorage.fe_permissions_wrapper = JSON.stringify(<fe
       data: {fe_permissions,view_mode,cross_toggles,...}>)`; `localStorage.location =
       JSON.stringify("<WP_ID>")`; `localStorage.current_shop_id = "<shopId>"`; `localStorage.timezone`,
       `country_code`, `bookkeeping_enabled`. Then `page.goto('/workorders?status=imported')` (etc.) — the
       app boots, no `/login`, and **the user's browser stays logged in the whole time.**
    - The router guard (index chunk): `O=getUser(); U=userHasDefaultWorkplace(); N=O&&has("settingsApp")` →
      `if(O&&N&&!U…)→/administration/locations`; `if(O&&!N&&!U…)→/no-location`; no user → `/login`. So seed
      `user` (with `default_workplace`) + `fe_permissions_wrapper` and all three guards pass.
  - **Session TTL ≈ 24 h when you DON'T quick-login** (same as a normal browser). The "session died in
    ~10 min" was NOT a short TTL — it was (a) quick-login rotating the shared account's session and
    (b) reusing a **409-poisoned PHPSESSID** (see quick-login rule 4). Disable cookie persistence and never
    quick-login here, and the session lasts. Still, grab cookies reasonably fresh.
  - Chromium via the fresh MITM bridge (below); build marker from `<meta name="app-version">`
    (sv8504 was `v26.35.6-3b9cbae`). Canonical script: `build/sv8504-sorting-2026-08-28/` (seed_load3 / SORT_TEST).
- **fe-permissions read:** `GET /api/auth/me/fe-permissions` → `{data:{fe_permissions:[<codes>],
  view_mode, cross_toggles}}` (array of code STRINGS, not a bool map). quick-login is stateful on the
  shared PHPSESSID → probe roles strictly SEQUENTIALLY.
- **PRODUCTION access (`app.shopview.com` / `api.shopview.com`) — proven 2026-07-29 (SV-8721 prod
  verification):** real login `POST /api/login {username, password}` → 200 + set-cookie `PHPSESSID`
  (session is PHPSESSID-only, NO SSO / no cf_clearance needed via the agent proxy; quick-login 500s on
  prod). **A fresh login for the SAME user EXPIRES the previous PHPSESSID** (old session → 409 "Session
  has expired") — log in ONCE per run and reuse that session for API + browser + cleanup. Prod test org
  = `72b2cc90-6964-4429-a207-76e55f946936`; workplaces via `GET /api/staff/my-workplaces` — **Trucks
  Hill 2 = `b617914c-16e9-4485-8e8b-193cd86aa416` (Africa/Accra, HAS canned lines — use it for WO
  seeding)**; QA Testing = `8badadec-0344-4bc3-b668-7beaedfefa8d` (Africa/Abidjan, NO canned lines).
  Same-as-staging on prod (all confirmed live): `iam/change-location`, `work-orders/create`
  (is_vehicle_here required), `part/make-request`, `perform-request-status-action {action:'order'}`,
  `inventory/orders/{id}` (incl. the `*_decimal` fields), `work-orders/delete` (deleting the WO also
  removes its un-received PO). **DIFFERENT on prod:** `POST /api/work-orders/lines/create
  {canned_line_id,…}` → 400 "Labor or fixed prices must be set" even with a fixed-price canned line —
  use **`POST /api/work-orders/{id}/lines/create-from-canned-line {canned_line_id, status:'authorized'}`
  → 201** instead. Chromium boot2-style hydration works on prod: PHPSESSID cookie on `.shopview.com` +
  localStorage `user` = `{data:<login-response data>}` (has `token`/`role`/`details`) +
  `fe_permissions_wrapper` = fe-permissions `data`; Playwright pointed straight at `$HTTPS_PROXY`
  worked (no bridge needed). Credentials/cookies in `/tmp` only. **Node-fetch proxy fix (proven
  2026-07-29):** in sandboxes where plain node `fetch` bypasses the egress proxy (403 "Host not in
  allowlist" while `curl` gets through), run node with **`NODE_USE_ENV_PROXY=1`** (Node 22.22+,
  undici EnvHttpProxyAgent) — fetch then honors `$HTTPS_PROXY` and prod login/API work; no code
  change needed. **Receive-screen Tax field (prod + staging):** a manual vendor-invoice dollar
  input defaulting to $0.00 when the org's workplace tax rate is 0 (`workplace_tax` in the order
  JSON); typing a dollar amount live-recalculates Total = Subtotal + Tax (verified: 15.32 + 0.77
  → 16.09, SV-8721).

## B. Environment / location
- **QA-BRANCH HOST NAMING — now proven on three data points (2026-08-04), so never re-derive it:**
  a per-epic QA branch is served at **`sv<epic-number>.qa.shopview.com`**, and its API host follows
  the **`sv<number>api.qa.shopview.com`** shape — **`api` glued on with NO dot**. The three points:
  `sv8582` → Report Suite epic **SV-8582** · `sv8785` → Filters epic **SV-8785** · `sv8685` →
  Schedule epic **SV-8685**. (Same shape as the older per-ticket envs `sv7301api…`, `sv7387api…`.)
  ⚠️ **Only the Report Suite pair is VERIFIED** (`sv8582api.qa.shopview.com` answered live
  2026-08-03). For **`sv8785api`** and **`sv8685api`** the API host is **INFERRED from the pattern
  and NOT YET VERIFIED** — those two branches have deliberately had **zero requests** made to them,
  because the QA lead reserved VIU permission on both until Report Suite is finished. So: given an
  epic number you can predict the hosts, but **state the API host as inferred until it answers.**
- **QA-BRANCH COOKIES — which cookie is shared and which is per-branch (observed 2026-08-04 across
  three branches; values are SECRETS, `/tmp` only, never in repo):** the **`sv_sso_session`** token
  and the **`cf_clearance`** token appear to be **SHARED across branches** (byte-identical for
  `sv8582`, `sv8785` and `sv8685` — single sign-on plus one Cloudflare clearance for the whole
  `.qa.shopview.com` domain), while **`PHPSESSID` is PER-BRANCH** (a different value for each).
  Practical consequence: **you still need a per-branch set**, one file per branch — the convention
  is `/tmp/<project>-viu/cookies.json` (`chmod 600`, dir `chmod 700`), same JSON shape for all, so
  the helper scripts work unchanged. **These cookies live roughly 24 hours** (or until a deployment,
  per §A), and **`/tmp` is ephemeral**, so on any resumed or newly-authorised VIU **ask the QA lead
  for a fresh set** rather than assuming a stored one is still good.
- **Org ID (staging, shared):** `d55bc308-...` (shared across Custom Roles + Simple Flow + F&D staging).
- **Change active workplace/location (self-unblock — required before reading/writing a WO in a
  non-default workplace, else `work-orders/view/{id}` returns 400/no-data):**
  `POST /api/iam/change-location {workplace_id, workplace_timezone}` → 200. Helper:
  `changeLocation(sessCookie, workplaceId, timezone)` in `staging-admin.mjs`; boot2 accepts
  `{workplaceId}` / env `SV_WORKPLACE`+`SV_TZ`. **On qb, AVOID `change-location`** (suspected
  500-incident trigger; admin default is already Lethbridge = the QB location). *Source: CLAUDE.md.*
- **Workplaces (`GET /api/staff/my-workplaces`):** Heavy Duty 9919 =
  `b3c8c820-f815-4cf1-8938-10956c5ee71a` (America/Edmonton); Lethbridge 4310 =
  `f8a8b802-7780-4b16-bf10-343caeb616b2`; QB Location = `d5366a95-582d-4a06-96e2-20f8cb937866`.
- **qb (SV-7387) env sleep/wake:** env auto-sleeps. Wake:
  `POST https://fz4hhptxi8.execute-api.ca-central-1.amazonaws.com/default/toggleQaEnv
  {"action":"wake","env":"sv7387"}`, then poll API ROOT `https://sv7387api.qa.shopview.com/` until
  200 (~60s; 503 while booting). *Source: FEES & DISCOUNTS appendix below.*

## C. Work Orders
- **Create WO (API):** `POST /api/work-orders/create {company_id, vehicle_id, workplace_id,
  start_date, is_vehicle_here:true}` → 201. **`is_vehicle_here:true` is REQUIRED.** Customer defaults
  auto-apply fees on new WOs (`appliedBy=customer_default`). **Gotcha:** create can 500 in some staging
  sessions → create via the UI instead (UI recipe: `/workorders` → New → pick Customer + Asset →
  Save → Confirmation "over credit limit" → Create). *Source: CLAUDE.md, UI-seeding appendix 2026-07-15.*
- **Delete WO:** `POST /api/work-orders/delete {work_order_id}`. **Move the WO to Uncomplete first**
  (a Complete WO → 400 "Completed work order cannot be deleted"). On staging, WO delete can be
  UI-only (top ⋮ → Delete Work Order) if the API 404s.
- **List / read:** list `GET /api/work-orders` / `GET /api/work-orders/simple-list`; detail
  `GET /api/work-orders/view/{id}` (carries `adjustments[]`, `adjustmentsSummary`, `editable`,
  `deletable`); lines `GET /api/work-orders/lines/{woId}`.
  **List paging/sort (proven 2026-10-16, SV-11310):** `GET /api/work-orders?pagination[page]=N&pagination[rowsPerPage]=500&pagination[sortBy]=status&pagination[descending]=false&search=&showMyWorkOrders=0`
  → `{data:{pagination, work_orders:[{number,status,...}]}}` — the way to find a work order of a given status
  (a `status=` query param is rejected 400). Statuses: `GET /api/work-orders/statuses`.
- **Work Orders List — measuring the Status pills (proven 2026-10-16, SV-11310):** the pill is
  `td.cell.status .q-badge:not(.q-badge--floating)` (the floating ones are the red/blue count bubbles). The
  table is auto-layout, so the Status column — and the pill, which fills it — sizes to the **longest status
  rendered on screen**: check widths **per screen and across tabs/searches**, never one screen. On staging the
  admin account carries a **saved Status sort**, so most screens show one status; to get a mixed screen,
  **search a partial work-order number** (e.g. `S2-363`). List vs Board vs Tech View: `toggle_display_option` →
  `display_option_list`. Search: `page_search_toggle` (focuses the input). Tabs: `tab_all` / `tab_estimates` /
  `tab_work_orders` / `tab_completed`.
- **Vehicles:** `GET /api/vehicles?company_id={id}`; create `POST /api/vehicles/create
  {company_id, customer_id:<CONTACT id>, unit}`; VIN edit `POST /api/vehicles/change` → 201.
- **Existing-WO detail bounces to `/workorders` on mount (all roles incl. admin)** — create a FRESH
  WO to reliably land on `/workorders/{id}/lines`, or in-SPA `history.pushState` + dispatch
  `popstate` (see UI automation). *Source: CLAUDE.md, Navigation Map below.*

## D. WO Lines
- **`POST /api/work-orders/lines/create` SUCCEEDS with a canned line** — body `{canned_line_id,
  work_order_id, status:'authorized'}` (get a `canned_line_id` from the canned-lines list). It only
  returns **HTTP 500 when called WITHOUT a canned line / labor** (bare or empty body). So: to add a WO
  line via API, ALWAYS supply a `canned_line_id`; for a line that needs labor / has no canned line, use
  the **UI New Line dialog** (WO detail → Lines tab → New Line → pick a canned line → Save & Close) as
  the fallback. *(confirmed live 2026-07-27, SV-8721 side project; supersedes the earlier "always 500s
  → use UI" note. On qb, lines/create still 500s on ALL payloads incl. `create-from-canned-line`.)*
  **UPDATE 2026-07-29 (staging):** `lines/create` with a canned_line_id now returns **400 "Labor or
  fixed prices must be set"** on staging too (same as prod) — use
  **`POST /api/work-orders/{id}/lines/create-from-canned-line {canned_line_id, status:'authorized'}`
  → 201** on staging as well (proven live 2026-07-29). Note: a line created from a canned line can
  AUTO-CREATE a part request (with the canned line's part category) — remove it via
  `part/remove-request/{id}` if the test needs a clean line.
- **Change line status:** `POST /api/work-orders/lines/change-status {line_id, status:'authorized',
  workOrderId}` → 200 (enum `authorization_required|authorization_declined|authorized|complete`).
  Bulk: `POST /api/work-orders/lines/change-lines` → 201. Delete: `POST
  /api/work-orders/lines/delete-lines` → 200 (deletable in any status except Complete).

## E. Parts
- **ADD PART to a WO/line (API — the recorded recipe; do NOT re-discover):**
  `POST /api/work-orders/part/make-request {line, work_order, description, quantity,
  part_source_type:'inventory'|'vendor', part_number, sell_price, cost, part_category_id}` → 201.
  **`part_category_id` is REQUIRED** (categories: `GET /api/inventory/categories` → {value,label}).
  Edit: `POST /api/work-orders/part/change-request {id, description|quantity|part_number|
  part_source_type}` → 200 (recalcs sellPrice/margin; vendor→inventory locks cost). *Source: CLAUDE.md
  Simple Flow facts + Custom Roles Phase-2b appendix.*
- **Add part via UI (reliable when API awkward):** WO detail → New Part Request dialog. Fields:
  Part Number / Description / Quantity (+ Sell Price when `seeFinancialData` ON — sell-price field is
  ABSENT for roles without SFD). For inventory source: `select_part` a catalogue PN (forces
  Source=Inventory) → qty via `input_bin_quantity_{binId}`.
- **Remove a WO part:** `POST /api/work-orders/parts/delete {part_id, work_order_id}` (returns picked
  inventory + enables WO delete).
- **Cored part (seed data):** genuine cored inventory part **P550848** (core_charge=1, has
  core_part_id). Core OK/Not-OK is a LINE-level control governed by WO Lines Create & Edit; needs a
  received core-bearing part to appear.
- **Inventory / orders / deliveries:** parts `GET /api/inventory/parts?...&search=`; create
  `POST /api/inventory/parts/create` → 201, delete `POST /api/inventory/parts/delete` → 201; PO list
  `GET /api/inventory/orders`, order detail `GET /api/inventory/orders/{id}`; deliveries
  `GET /api/inventory/deliveries`. Edit a PO item pre-receive: `POST /api/inventory/orders/change-item
  {order_id,item_id,part_number,quantity_ordered,price,category,description}` → 200.
- **`GET /api/inventory/orders/{id}` now ALSO returns full-precision fields `price_decimal`,
  `total_cost_decimal`, `total_price_decimal`** (the SV-8721 5-decimal fix fields) alongside the legacy
  rounded `price` / `total_price`. Use the `*_decimal` fields to verify 5-decimal cost precision on
  Receive. *(confirmed live 2026-07-27, SV-8721 side project.)*
- **Receive parts:** `POST /api/inventory/orders/accept` (driven from `/accept-delivery/{orderId}`:
  fields `invoice-number`, Invoice Date, per-line `delivered` qty, Tax, note; over-qty → "Received
  More Than Ordered" warning). *Source: CLAUDE.md Simple Flow facts.*
- **WO Receive Parts screen (UI route):** `/order/{orderId}?receive=1&returnTo=WorkOrder&returnId={workOrderId}`
  — this is the Receive Parts screen reached from a work order (the PO Receive screen with the WO as the
  return target). *(confirmed live 2026-07-27, SV-8721 side project.)*
- **Delete an UNPICKED part REQUEST:** `POST /api/work-orders/part/remove-request/{requestId}` → 200
  (the id in the URL, empty body). **`parts/delete` returns 400 "part_id Not found" for a request that
  was never picked** — `parts/delete` is for picked inventory parts; requests use `remove-request`.
  Useful to clear the part a canned line auto-creates. *(proven live 2026-07-29, sell-price verify.)*
- **New Part Request modal (UI recipe):** WO lines page → the LINE's ⋮ kebab (inside
  `[data-test-id=table_work_order_lines]`, the menu containing "Request part | Add line note | Save as
  canned line | …") → **"Request part"**. Dialog test-ids: `input_workorder_part_description`,
  `input_workorder_part_quantity`, `select_part` (PN catalogue), `select_workorder_part_source`,
  `select_part_category`, `select_part_vendor`, `input_part_cost`, `input_workorder_part_core_charge`,
  `input_workorder_part_sell_price`, `input_workorder_part_margin`; save buttons
  `button_workorder_part_save` (= Save & Close) / `…_save_add_part` / `…_save_add_line`.
  **Category DEFAULTS to "Uncategorized"** when nothing is picked. *(proven live 2026-07-29.)*
- **Receive Parts screen driving (test-ids + endpoints):** vendor top-left =
  `select_assign_vendor_{orderId}` (Quasar select → `.q-menu .q-item`; fires
  `POST /api/orders/{orderId}/assign-vendor {vendorId, orderItemIds:[]}`); invoice # =
  `input_invoice_{orderId}`; per-item `input_part_number_{itemId}` (fires
  `POST /api/orders/items/{itemId}/part-number {partNumber}`), `input_cost_{itemId}`,
  `input_sell_{itemId}`, `input_qty_{itemId}`; submit = `button_receive_po_{orderId}` (disabled until
  vendor + invoice + PN + cost/sell present — sell>0 is part of the gate). Screen data =
  `POST /api/inventory/orders/receive-view {orderIds:[…], vendorIds:[…]}`. **GOTCHAS (proven
  2026-07-29):** (1) Cost/invoice edits fire NO API call on blur and do NOT persist across reload —
  they submit only with the final Receive; (2) after a vendor is assigned, re-opening the URL that
  still has `&vendorless=1` renders "All parts on this purchase order have been received." even though
  nothing was received (artifact — drop `vendorless=1` and reload); (3) the Sell field does NOT
  auto-calc from Cost on this screen in the current build (staging AND prod — the 2026-07-29
  sell-price bug, see build/simple-flow/sell-price-investigation-2026-07-29/live-verify-2026-07-29/).
- **Returns:** create `POST /api/work-orders/part/make-return-request` → 200; delete
  `POST /api/work-orders/part/remove-return-request {part_return_request_id}` → 200; list
  `GET /api/work-orders/part/list-return-requests`. A return can't be deleted on a Complete WO —
  uncomplete first.

## F. Adjustments / Fees & Discounts
- **Add a WO adjustment:** `POST /api/work-orders/adjustments/add {workOrderId, kind:'fee'|'discount'|
  'processing_fee', name, calculationType:'flat'|'pct_labor'|'pct_parts'|'pct_subtotal'|
  'pct_grand_total', amount, maxCap, scope:'whole_wo'|'labor_line'|'part_line', targetId, taxable,
  templateId, description}`. **Part-sales percent uses `pct_subtotal`** (`pct_total` → 400 "Invalid
  calculation type"). *Source: CLAUDE.md + F&D appendices.*
- **Remove:** `POST /api/work-orders/adjustments/remove {adjustmentId, workOrderId}` → 204.
- **Change:** `POST /api/work-orders/adjustments/change {adjustmentId, workOrderId, name, amount,
  maxCap, taxable}` (kind/calc immutable). **A `processing_fee` → HTTP 409 "cannot be edited through
  this endpoint" = REMOVE-ONLY (spec-correct);** manual add of a processing_fee → 400.
- **Base calc note:** processing-fee base = net subtotal (labour+parts+shop)×(1+tax) EXCLUDING
  whole-WO fees (§5-R4, VIU-confirmed 2026-07-23). Customer default fees auto-apply on WO create.
- **Templates:** `GET/POST /api/adjustment-templates`; `POST /api/adjustment-templates/{id}/change`;
  `DELETE .../{id}`. Customer defaults: `GET/POST /api/customers/{companyId}/default-adjustments`
  (POST `{templateIds:[…]}`). Fuller F&D contract + Quasar dialog driving in the F&D appendices below.

## G. Roles & permissions testing
- **RESET TO TEMPLATE FIRST (Standing Rule 26/26a):** before ANY permission/role verification on the
  shared org, reset every in-scope role to its template/default so you test spec-defaults, not drift.
  Record pre-reset → reset → post-reset (the diff IS a finding). Path: Settings → Roles & Permissions →
  pencil → Reset to Template → Save. If a role RE-DRIFTS mid-run (concurrent session), reset AGAIN and
  continue (persistently, Rule 26a). Leave roles at template when done. Custom-role reset API:
  `POST /api/roles/{id}` (re-PUT template perms).
  **Reset-to-template UI is a TWO-CONFIRM flow (proven 2026-09-07, sv8911) — data-test-ids:** open the
  role editor via `action_edit_{roleId}` → click **`reset_template_edit`** → a **confirm dialog** appears
  ("Reset to template… replaces all current selections with the … template defaults"); you MUST click its
  **Reset** button (`.q-dialog` → button text "Reset") — the toggles only flip after this. Then **Save**
  = `submit_edit_role`; Save opens a **"Confirm Permission Updates"** diff dialog — click its **Confirm**
  button. If, after confirming the reset dialog, the toggles don't change AND `submit_edit_role` stays
  disabled, the role was already at template. Role perms via API: `GET /api/roles/{id}` →
  `fe_permissions[].code` (e.g. `woMoveLabor`). Template default list (no perms field on `/api/role-templates`)
  is only knowable by resetting + reading the role back.
  **⚠️ Move-labor caution: at TEMPLATE DEFAULT, Parts Technician has NO `woMoveLabor` (cannot move labor).**
  On the shared d55bc308 org it drifts ON — always reset before judging a per-role move-labor result.
- **Impersonate a role holder (PREFERRED live-role test):** `POST /api/switch-user {user_id}` (user_id =
  staff `id` from `GET /api/staff?limit=200`, which lists `role_label` per staff). End impersonation with
  a fresh admin `login()`. *Source: CLAUDE.md Rule 14 self-seed playbook.*
- **Create a fresh staff per role (alt):** `POST /api/iam/create {email, firstName, lastName, roleId,
  departments:[...], workplaceId}` → 201 `{user_id}`. On staging a fresh staff needs invite-confirmation
  → PREFER switch-user impersonation.
- **Assign a role to the Tech user (self-service):** `POST /api/staff/{staff_id}/change {first_name,
  last_name, email, workplace_id, role_id}` → 201. **Use Tech `/change` staff_id `6fb22c1b-...`** — the
  staff-LIST id `a7fd0a88-...` **404s on `/change`.** EXACT-match `email==='tech@shopview.com'` before
  changing (never substring). Invalid `role_id` → 500 (does not persist). **NEVER role-swap Tech
  mid-session** → causes the `/no-location` SPA bounce (technique artifact, not a permission result).
  Restore Tech afterward (Technician role `131b5274-...`; safety-net `staging-restore-tech.mjs`).
- **Roles list:** `GET /api/organizations/{org}/roles` (authoritative; `/api/roles` 405s);
  `GET /api/roles/{id}`. 11 system roles, all `default=true`; Office + Time Clock non-editable.
- **Role change forces re-auth:** changing a user's role invalidates the held session → next request
  409 "Session has expired." → re-login; poll fe-permissions until the new set applies (409 is expected).
- **Enforcement model:** backend enforces only resource-level View/Edit; granular perms (Delete, WO
  sub-perms, cross-toggles) are FE-only display gates → **FE-block + BE/API-allow = PASS (Rule 24)**;
  verify denials in the UI (endpoint often returns 400 validation, not 403).

## H. Settings
- **Read:** `GET /api/organizations/settings`. **Write:** `POST /api/organizations/settings/change`
  (send the FULL settings object). Simple Flow behavior is settings-driven (no feature flag).
- **Feature flags:** route `/administration/feature-flags`; org flags
  `GET /api/organization/feature-flags?organization_id={org}`.
- **PRICING MATRIX (parts sell-price rules) — route + API (proven live 2026-07-29):** UI =
  Settings → PARTS → **Pricing** = route `/administration/pricing` (permission `settingsParts`);
  tabs "Pricing Matrices(N)" + "Fixed Rules(N)"; click a matrix row → "Edit Price Matrix" dialog
  (Name, Category multi-select, rule rows Min Cost / Max Cost / Markup % / Margin %). API: list
  `GET /api/pricing-rules/list?limit=200&page=1` → `{data:{collection:[{id,name,categories:[catIds],
  rules:[{rule_id,type:'markup_for_interval',min_cost,max_cost,markup,margin}],is_default}]}}`;
  create `POST /api/pricing-rules/matrix`; edit `POST /api/pricing-rules/change-matrix`; delete
  `POST /api/pricing-rules/remove-matrix`. Fixed sell prices: `GET /api/parts/list-fixed-price`.
  Map category ids via `GET /api/inventory/categories`. **Known state 2026-07-29:** staging org
  d55bc308 has "Default matrix 07/12/2023" covering **Uncategorized** (cat id `b25c5c04-…`, 21 rules,
  e.g. $24.01–55 → markup 150%); prod test org 72b2cc90 has "Default matrix" covering Uncategorized
  (cat id `00e200b1-…`, 1 rule $1–2500 → markup 800%).

## I. UI automation (Quasar)
- **Escalation ladder when a click won't take:** (1) selector click → (2) fire the element's own
  handler / `dispatchEvent` → (3) **bounding-box / element-center COORDINATE click**
  (`page.mouse.click`) → (4) JS set value + dispatch `input`/`change` → (5) keyboard → (6) call the
  EXACT endpoint the button calls, ONLY after confirming the FE gate/dialog was reachable (disclose it;
  never PASS on gate presence alone). *Source: HEADLESS-AUTOMATION section below.*
- **Reach an in-page tab / WO detail (bounce fix):** land on `/workorders` then `page.evaluate(()=>{
  history.pushState({},'','/workorders/{id}/lines'); dispatchEvent(new PopStateEvent('popstate'))})`.
  Close the auto New-Line dialog via `.q-dialog i:text("close")` (Escape does NOT close Quasar
  persistent dialogs). JS-click a tab: `document.querySelector('[data-test-id=link_finance_tab]').click()`.
- **Quasar selects:** click `.q-dialog .q-select` by INDEX (labels wrap the whole dialog — never
  `label:has-text()`); options in `.q-menu .q-item`. Inputs: `input.q-field__native` by index.

## J. TestRail API
- **⚠️ TestRail is the ONLY real/production system — NEVER create/update/delete cases, runs, or
  results without EXPLICIT user permission (Standing Rule 6).** Log ONLY Passed cases to a run; keep
  Failed/Retest/Blocked local.
- **Project 1 / single suite 1 "Master"**; API v2, Basic auth. Helper `testrail-api.mjs` reads creds
  from `/tmp/testrail/creds.json` (email + password-OR-key + host) — **never hard-code creds.** Calls
  hit `{host}/index.php?/api/v2/{path}`.
- **`add_case` REQUIRES `custom_atmstatus:3` + `custom_automation_type:0`** (non-API cases). Place any
  case with API content in a section whose title includes "API" (Rule 4).
- **Result statuses:** 1 Passed · 2 Blocked · 3 Untested · 4 Retest · 5 Failed.
- **⚠️ `get_sections` NEEDS PAGING, AND IT FAILS SILENTLY IF YOU FORGET (proven live 2026-08-05,
  Filters).** This project now has **625 sections**. An unpaged `get_sections/1&suite_id=1` returns
  only the **first 250**, with no error and no warning — and because the Filters group is section
  **4110**, well past 250, an unpaged call finds **ZERO Filters sections and therefore zero cases**,
  which reads exactly like "the group is empty" rather than "you truncated the list". **Always page:**
  loop `&limit=250&offset=N` until a chunk comes back shorter than 250, then walk the `parent_id` tree
  down from the group id to collect the subtree. **Also note the URL form:** the query separator must
  be `&`, not `?` — `get_sections/1?suite_id=1` returns
  `HTTP 400 {"error":"Invalid characters in URI: [/api/v2/get_sections/1?suite_id]"}`. The same paging
  rule applies to `get_cases`, `get_tests` and `get_results_for_run`.
- **Corroboration of DECLARED NORMALISATION #2 below, from a second project (Filters, 2026-08-05):**
  retitling **C29624** made **5 of run 352's 429 historical result records** read back with a different
  `case_title`, and `case_title` was **the only field that differed across all 429** — status, comment,
  who, when, elapsed, defects and version were byte-identical. Two independent projects, same
  behaviour, so it is safe to rely on.
- **⚠️ DECLARED NORMALISATION #2 — `get_results_for_run` ECHOES THE CASE'S *CURRENT* TITLE (proven live
  2026-08-05, Report Suite).** Historical result records carry a **`case_title`** field that TestRail
  fills in **at read time from the case as it stands now**, not from the title the case had when the
  result was graded. **So retitling a case makes its old result records read back differently with NO
  run write whatsoever.** Proven: 3 of run 359's 532 result records differed pre-versus-post a
  `update_case` batch, the ONLY differing field across all 532 was `case_title`, the 3 belonged to
  exactly the 2 cases retitled, and `status_id` · `comment` · `created_on` · `created_by` · `elapsed`
  · `defects` · `version` · `test_id` · `id` were **byte-identical on all 532**. **CONSEQUENCE for
  Standing Rules 34/47/50: verify a run untouched on those fields and treat `case_title` as DERIVED —
  a raw whole-record compare will otherwise report a false "results changed" and stop a clean batch.**
- **⚠️ DECLARED NORMALISATION #2b — `case_refs` IS THE SAME KIND OF ECHO AS `case_title` (found 2026-08-05,
  Report Suite).** A result record also carries a **`case_refs`** field, filled in **at read time from the
  case's References as they stand now**. So **writing `refs` on a case makes its old result records read
  back differently with NO run write** — exactly as retitling does (#2). Both are DERIVED; neither is a
  graded field and neither can be written by us. **Verify a run untouched on the graded fields
  (`status_id` · `comment` · `defects` · `elapsed` · `version` · `assignedto_id` · `created_by` ·
  `created_on` · `test_id` · `case_id` · `id`) and treat `case_title` AND `case_refs` as echoes** — a raw
  whole-record compare will otherwise report a false "results changed" and stop a clean batch. Confirmed by
  reading a live run-359 result record whose `case_refs` reproduced its case's full Rule-20 reference
  string verbatim.
- **🛑 DECLARED NORMALISATION #3 — `update_case` RE-RENDERS ANY TEXT FIELD YOU *OMIT* FROM THE PAYLOAD
  (found the hard way 2026-08-05, Filters).** Send a partial payload — say only `custom_expected` — and
  TestRail may push the fields you did **not** send back through its HTML pipeline: `custom_preconds`
  and `custom_steps` came back **wrapped in `<p>…</p>` with every `\n` converted to `\r\n`**. A field
  **sent explicitly is stored verbatim**. **THE MITIGATION, APPLY IT WITHOUT EXCEPTION: on EVERY
  `update_case`, send ALL THREE text fields — `custom_preconds` + `custom_steps` + `custom_expected` —
  even when you are changing only one**, setting the unchanged ones to their exact pre-write snapshot
  value. It costs nothing and it is the only reliable protection.
  **WHY IT MATTERS SO MUCH HERE: these projects render that markup LITERALLY to the manual tester.**
  This is not cosmetic — on the very same day, **10 Filters cases and 16 Schedule cases** had to be
  repaired for showing raw `<ol>`/`<li>` to the tester. A partial payload silently manufactures that
  same defect.
  **HOW IT WAS FOUND:** write **1 of 110** (**C29557**) sent only `custom_expected`, returned **HTTP
  200**, and the Rule-50 byte-check flagged **two UNINTENDED field changes**. The batch **stopped
  immediately**, the two fields were **restored byte-exact** from the pre-write snapshot, and all 110
  subsequent payloads carried all three fields and verified clean. An untouched control case
  (**C29558**) was byte-identical **including `updated_on`**, so the re-render was caused by the
  partial payload, not by anything ambient. **A "200 OK" tells you nothing about this — only the
  byte-check catches it.**
  **⚠️ IT IS CONDITIONAL OR INTERMITTENT — DO NOT ASSUME YOU ARE SAFE (independently verified
  2026-08-05, all three active projects).** The same day, in the **same project 1 / suite 1**, the
  **Report Suite** pass sent **469 partial payloads** (`custom_expected` only) over content
  structurally identical to the Filters cases — same plain numbered text, same `\n`, same `---`
  separators — and was **NOT affected at all**; **Schedule** sent all three fields on all 165 payloads
  and was **immune by design**. So the trigger condition is **NOT characterised**, and it fired on one
  pass while sparing another hours earlier. **Therefore treat every partial payload as unsafe rather
  than trying to predict it.** (Independent audit that established this: all **753** live cases across
  groups 4281 / 4254 / 4110 re-read **twice**, by `get_cases` and by per-case `get_case`, with **0
  field differences**, and every project's committed pre-write snapshot diffed field-by-field against
  live — **0 damage signatures introduced anywhere**.)
  **THIS IS NOT A NORMALISATION YOU MAY USE TO EXPLAIN AWAY A MISMATCH.** Unlike the `refs` re-join
  and the `case_title` / `case_refs` echoes, this one is **silent data corruption**, not a benign
  server transformation. If a byte-check flags `custom_preconds` or `custom_steps` moving on a write
  that did not intend to touch them, **the write FAILED**: stop the batch, restore from the snapshot,
  and re-send with all three fields (Rule 50).
  **SCOPE:** the exposure is the three text fields above. The other text-ish custom fields
  (`custom_mission`, `custom_goals`, `custom_steps_separated`, `custom_testrail_bdd_scenario`) are
  **null on all 753 of our cases**, so they cannot be damaged today — but if any project ever populates
  one, it joins the send-it-every-time list.
- **`/api/reporting/reports/{slug}/export` REQUIRES `variant` (proven live 2026-08-05, `sv8582`,
  `v3.5-16cf83f`).** `?format=pdf&range=this_year` alone returns **HTTP 400** `{"errors":[{"error":"Invalid
  export variant. Allowed values: summary, expanded."}]}`. The working shape is
  `?format=csv|pdf&range=<preset>&variant=summary|expanded[&locations=<id>[,<id>]]`. Accepted `range`
  values on that build: `this_year` `last_year` `this_quarter` `last_quarter` `this_month` `last_month`
  `this_week` `last_week` `today` `yesterday` (all 200); `custom` needs `start_date`+`end_date`;
  **`last_12_months` returns 400 "Selected date range is invalid."** `locations` is a **comma-separated**
  list (not `locations[]`), and an unknown id gives 400 `Invalid location id "…"`. Report slugs:
  `sales-by-customer` `sales-by-representative` `parts-velocity` `technician-utilization`
  `work-in-progress` `inventory-value`. Filenames come back on `content-disposition`, and each CSV opens
  with a UTF-8 BOM then `"Date Range: …"` and `"Locations: …"` metadata lines above the header row.
- **Known runs — do NOT write without permission:** Custom Roles run **312**, section **3527**;
  Simple Flow / F&D / Schedule / Report Suite run **325** (and R359 Reports). Section IDs per project
  in CLAUDE.md.
- **THE `refs` FIELD HAS A PER-ENTRY LIMIT OF 248 CHARS AND IS COMMA-DELIMITED (probed live
  2026-08-03, Report Suite verifier-fix pass).** TestRail treats `refs` as a COMMA-separated list of
  references: it **splits on `,`, TRIMS each entry, and re-joins with a bare `,`** (sent
  `"AAA, BBB,   CCC ,DDD"` → stored `"AAA,BBB,CCC,DDD"`). Any **single entry longer than 248
  characters rejects the WHOLE `update_case`** with **HTTP 400 `Field :refs does not match the
  required pattern.`** — 248 passes, 249 fails, and it is a *pattern* error not a length error, so
  it is easy to misdiagnose. **Total** length is unbounded (674 chars across 40 short entries → 200).
  **Consequences:** (a) **write Rule-20 `refs` COMMA-FREE and ≤ 248 chars, using semicolons as
  separators** — this is already the house style: all 475 Report Suite `refs` are comma-free single
  entries, longest 245, and one earlier author wrote `"the 10; 000-row cap"` to dodge the comma in
  10,000; (b) never put a comma inside a quoted list in `refs` (`"Today, Yesterday, …"` silently
  becomes many references) — describe the list instead; (c) **when verifying a `refs` write, compare
  under the normalisation** `','.join(p.strip() for p in s.split(','))`, or a byte compare will
  report a false mismatch. Probe + validator: `build/report-suite/verifier-fixes-2026-08-03/tools/`
  (`refs_final.json` asserts comma-free + ≤ 248 before every run).
  **⚠️ THIS IS THE ONE DECLARED NORMALISATION PERMITTED BY STANDING RULE 50** ("verify exhaustively —
  byte-level means nothing is skipped, sampled, or assumed": **every case, every field, no sampling**,
  and then **exact** byte comparison). It may be applied **only because it is recorded HERE with
  its evidence**, and it must be **asserted explicitly as the expected transformation** in the audit
  log — never treated as "close enough". Every OTHER field is compared **raw byte-for-byte**, and any
  **NEWLY discovered normalisation must be added to this section, with its evidence, BEFORE it may be
  relied on** to explain away a mismatch. Until it is recorded here, **a mismatch means the write
  FAILED** — stop the batch and report both byte sequences (Rule 50).
- **TestRail swallows angle-bracket `<placeholders>` as HTML — never use `<` `>` in case text; write
  plain words instead** (e.g. "Expand, then the technician's name" — not an angle-bracket
  placeholder). Confirmed live 2026-07-29: TU-DAY-01/C30418's expected result imported 2026-07-22 as
  "Expand 's daily breakdown" — the placeholder was eaten as an HTML tag. Sweep any import/push
  payload for `<` before sending.
- **WHO CREATED / LAST UPDATED A CASE (how to spot FOREIGN cases — not ours)** *(proven 2026-07-31;
  this is how Vladimir Tomovic's 5 Report Suite cases C38919–C38923 were identified)*
  - **In the UI:** case page → **bottom-left "People & Dates" panel** → **Created** (name + date) and
    **Updated** (name + date).
  - **Via the API:** `get_case/{id}` returns **`created_by` / `updated_by` as USER IDS** (+
    `created_on` / `updated_on` epoch). `get_cases` returns them in bulk too, so one paged pull covers
    a whole suite. Resolve ids with **`get_user/{id}`** — **`get_users` is ADMIN-ONLY** for our Lead
    account (`Access Denied. You are not a TestRail administrator. Field:project_id is a required
    field.`, and adding `&project_id=1` does NOT fix it). Our own id: `get_user_by_email&email=…`.
  - **User map (project 1):** 1 Vladimir Tomovic · 2 Nebojsa Glavinic · **3 Bilal Muzamil = US (the
    account we push with)** · 4 Viktoria Videnovic · 5 Ayesha Khan · 6 Mudassir Qamar · 7 Ahtasham
    Amjad · 8 Chris Amani · 9 Sasha Grossman. Ids 10+ do not exist.
  - **Practical tells beyond `created_by`** (measured over 474 of our Report Suite cases vs his 5):
    **`refs` empty** (ours: 474/474 populated — Rule 20 means we never ship a case without one) ·
    **`template_id` 2 = Steps** (ours: 1 = Text, 474/474) · **`custom_automation_type` unset** (ours:
    always 0) · **`type_id` 7 "Other"** (ours: 6/5/1/2) · **titles over 80 chars** (ours: 0/474 —
    the ≤80 title rule) · **no expected results at all** (automated cases keep the assertion in code).
    **⚠️ `custom_atmstatus` is NOT a usable tell** — it is 3 ("Automated") on his cases AND on 16 of
    ours. Field decode from `get_case_fields`: atmstatus `1 Not Automated · 2 Cannot be automated ·
    3 Automated · 4 Pending`; automation_type `0 None · 1 Ranorex`.
  - **The reusable READ-ONLY checker:** `build/testrail-foreign-cases-2026-07-31/foreign_overlap_check.py`
    — pulls every live case under a group, splits ours vs foreign by `created_by`, and ranks the
    best-matching OF-OURS cases per foreign case on **normalised assertion text** (title + preconds +
    steps + expected, not the title alone), printing the tells + a verdict-ready table.
    `source /tmp/tr-creds.env && python3 foreign_overlap_check.py --group 4281` (Report Suite; Filters
    **4110**, Schedule **4254**; `--top N --min-score X --csv out.csv --refresh`). Similarity only
    **suggests candidates — a human confirms** DUPLICATE / AUTOMATED EQUIVALENT / NEW COVERAGE (the
    true duplicate found on 2026-07-31 scored just 0.264, because his cases carry no expected results
    to match on; trust the RANK, not the value, and read the top handful).
  - **STANDING EXPECTATION — re-check after every authorized push.** As the last step of any push
    manifest/execution log (right next to the Rule-34 run-sync), re-run the checker on the group to
    (1) catch **new foreign cases** and (2) catch **new overlaps** between someone else's cases and
    ours, so drift is found the same day instead of at audit time. Always report **"ours N / live
    total M"**. **Never edit/delete/move a foreign case or add one to a run** — identify it, exclude
    it from our counts, raise it with the author (see CLAUDE.md standing convention).
  - **⚠️ THE OVERLAP CHECKER ONLY FINDS HALF THE PROBLEM — ALWAYS RUN THE REVERSE ONE TOO
    (Standing Rule 45a).** `foreign_overlap_check.py` answers *"do THEIR cases duplicate OURS?"*.
    It **cannot** find the shape that actually cost us on 2026-07-31: an assertion of theirs with
    **NO counterpart in ours**. **Their case existing where ours does not is a COVERAGE SIGNAL, not
    a nuisance.** The reverse checker is
    **`build/gap-rootcause-2026-07-31/reverse_coverage_diff.py`** (READ-ONLY, `get_*` only, no POST
    code path):
    ```
    source /tmp/tr-creds.env
    python3 build/gap-rootcause-2026-07-31/reverse_coverage_diff.py \
      --group 4281 --group 4110 --group 4254 --scope-to-section \
      --md OUT.md --csv OUT.csv --json OUT.json
    ```
    Flags: `--scope-to-section` (compare only against OUR cases in the same report/area folder —
    **use it**, it cuts most cross-report noise) · `--sig-size N` (signature tokens, default 3) ·
    `--ours-uid 3` · `--cache-dir /tmp/trrcd` · `--refresh`. Groups: Report Suite **4281**, Filters
    **4110**, Schedule **4254**.
    **How to read the output — the useful block first.** It splits each foreign case into
    **assertion units** (a single foreign case routinely mixes one assertion we cover with one we do
    not) and labels each **COVERED-BY / CANDIDATE GAP / CONTRADICTS-OURS**, naming the **missing
    token**. Two things make it readable rather than noisy:
    - **`STRENGTH`** — **STRONG** = the missing word IS in our own vocabulary, it just never
      co-occurs with the rest (a meaningful absence); **PHRASING** = a word we never use anywhere
      (*"refetch"*, *"widened"*) = their wording, not our gap. **Only STRONG units set the
      case-level verdict.**
    - **`CLOSED-LIST COLLISIONS`** — **read this block first.** It finds OUR cases that enumerate a
      closed list (*"exactly"*, *"in order"*, *"only these"* — the Rule 42 time-bomb shape) on the
      same subject as a foreign case, and names the term their case asserts that our closed list
      never mentions. **This is the detector for the actual 2026-07-31 defect:** for **C38923** it
      narrowed **474 of our cases to 8** with the two real defects — **SBR-EXP-10 = C30285** and
      **SBR-EXP-11 = C30286** — ranked **3rd and 4th**.
    **Honest limits (say them when quoting it):** lexical, not semantic — a gap phrased in words we
    use elsewhere can read as COVERED-BY, and a synonym can read as a gap; the per-unit verdicts on
    step-only automated cases carry real false-alarm noise from setup prose (**that is why the
    collision block and the STRONG filter exist**); it compares written text on both sides and
    **proves nothing about the running build** (Rule 12). It **suggests — a human rules.** A
    CANDIDATE GAP goes to the QA lead; **never author or push from it unasked** (Rule 6), and
    **never touch the foreign case** (Rule 38).
    **Live baseline 2026-07-30T20:20Z** (read-only, zero writes): Report Suite **4281** = live 479 =
    ours 474 + **foreign 5, all Vladimir Tomovic (user id 1; we are id 3)**; Filters **4110** = 110 =
    ours 110 + **0 foreign**; Schedule **4254** = 165 = ours 165 + **0 foreign**. Output kept at
    `build/gap-rootcause-2026-07-31/REVERSE-DIFF-2026-07-31.md`.

## K. PRODUCTION access & fix-verification (SV-8721, proven 2026-07-29)
One indexed block for verifying a bug fix on PRODUCTION (`app.shopview.com` / `api.shopview.com`).
Terse entries; where the full detail already lives elsewhere in this playbook, this points there
(consolidated, not duplicated). All proven live 2026-07-27→29 on the SV-8721 5-decimal side project.
- **PROD login & session:** `POST /api/login {username, password}` → 200 + fresh `PHPSESSID`
  (PHPSESSID-only — NO SSO cookie on prod; quick-login 500s). **GOTCHA: a fresh login EXPIRES the
  same user's prior PHPSESSID** (old session → 409 "Session has expired") — log in ONCE per run,
  reuse for API + browser + cleanup. `cf_clearance` NOT needed via the agent proxy. Full entry: §A
  "PRODUCTION access". *(proven 2026-07-29)*
- **PROD browser automation:** boot2-style Chromium hydration works on prod — `PHPSESSID` cookie on
  `.shopview.com` + localStorage `user` = `{data:<login-response data>}` + `fe_permissions_wrapper`;
  Playwright pointed straight at `$HTTPS_PROXY`, **no MITM bridge needed**. Full entry: §A.
  *(proven 2026-07-29)*
- **PROD test org / workplace:** org `72b2cc90-6964-4429-a207-76e55f946936`; seed WOs in
  **"Trucks Hill 2" `b617914c-16e9-4485-8e8b-193cd86aa416`** (HAS canned lines; "QA Testing"
  `8badadec-…` has none). Full entry: §A. *(proven 2026-07-29)*
- **PROD API difference — WO line create:** `POST /api/work-orders/lines/create` → 400 "Labor or
  fixed prices must be set" even with a canned line → use
  **`POST /api/work-orders/{id}/lines/create-from-canned-line {canned_line_id, status:'authorized'}`
  → 201**. Full entry: §D. *(proven 2026-07-29)*
- **Node fetch proxy fix (this sandbox):** plain node `fetch` BYPASSES the egress proxy (403 "Host
  not in allowlist" while `curl` works) → run node with **`NODE_USE_ENV_PROXY=1`** (Node 22.22+,
  undici EnvHttpProxyAgent); confirm reachability with `curl` via `$HTTPS_PROXY` first. Full entry:
  §A. *(proven 2026-07-29)*
- **5-DECIMAL FIX-VERIFICATION RECIPE (works on staging AND prod, end-to-end):**
  (1) seed a throwaway WO (`work-orders/create`, §C; on prod use Trucks Hill 2) + a line
  (`create-from-canned-line`, §D);
  (2) add parts via `part/make-request` (§E) with **precision-stressing costs** — the customer trio
  `0.240 / 0.027 / 0.089` + a 4-decimal `45.6789` + a 5-decimal `124.96545`;
  (3) order them (`perform-request-status-action {action:'order'}`);
  (4) open the Receive screen `/order/{orderId}?receive=1&returnTo=WorkOrder&returnId={woId}` (§E);
  (5) check on-screen 5dp costs + line totals + Subtotal, AND the order-detail
  `GET /api/inventory/orders/{id}` **`price_decimal` / `total_cost_decimal` / `total_price_decimal`**
  fields vs the legacy rounded `price`/`total_price` (§E);
  (6) **Tax on the Receive screen = a manual dollar field** (defaults from the workplace tax rate —
  $0.00 on a 0%-rate org); typing a value live-recalculates Total = Subtotal + Tax (verified
  15.32 + 0.77 → 16.09);
  (7) clean up: `work-orders/delete` (§C — deleting the WO also removes its un-received PO).
  *(proven on staging 2026-07-27 + prod 2026-07-29, SV-8721)*
- **Jira evidence method (inline screenshots + editable comment):** attach PNGs to the issue first —
  `POST /rest/api/3/issue/{KEY}/attachments` with header `X-Atlassian-Token: no-check` (multipart
  `file=@…`) → then reference each as `!filename.png!` (optionally `|width=853`) in a **v2
  wiki-markup comment** (`POST /rest/api/2/issue/{KEY}/comment {"body":"<wiki markup>"}`) → renders
  inline. **Comments are editable in place:** `PUT /rest/api/2/issue/{KEY}/comment/{id}` with the
  full new body → 200; always re-GET to verify the text + `!refs!`. **Before/after evidence:** pull
  the ticket's ORIGINAL attachments for the "before" side instead of re-reproducing the bug.
  *(proven 2026-07-29, SV-8721 comment 74275)*
- **TestRail import gotcha (angle brackets):** `<placeholders>` get swallowed as HTML — full entry:
  §J. *(proven 2026-07-29)*
- **⚠️ TestRail `refs` (References) field — TWO hard gotchas, both cost a failed push:**
  **(1) MAX LENGTH 250 CHARACTERS.** Over it, `add_case`/`update_case` returns **HTTP 400
  `{"error":"Field :refs does not match the required pattern."}`** — a misleading message that
  looks like a charset problem but is purely length. Keep refs **≤240 chars** for margin; when a
  Rule-20 ref won't fit, trim it and move the overflow detail into the case's internal `notes`
  (never drop the ticket half or the spec anchor). **(2) TestRail NORMALIZES `refs` as a
  comma-separated reference list and STRIPS THE SPACE AFTER EVERY COMMA** — so a re-GET
  verification of a refs string containing `", "` will FALSELY MISMATCH (content identical,
  spacing only). **Write refs COMMA-FREE**: use `;` and ` + ` as separators. Check both before a
  batch push — `assert len(refs) <= 240 and "," not in refs` — rather than discovering them
  mid-run. Also: **`update_case` does NOT move a case between sections** — use
  `POST move_cases_to_section/{section_id}` with `{"suite_id":1,"case_ids":[...]}` and verify with
  a re-GET of `section_id`. And **`tr.paged` helpers must join the 2nd query param with `&`, not
  `?`** (`get_tests/352?` → HTTP 400 *"Invalid characters in URI"*).
  *(both refs gotchas proven on the Filters push 2026-07-31: the comma one on the morning pass,
  the 250-char one mid-run on FLT-PARTS-13 at 298 chars)*
  **SHARPENED (Report Suite push 2026-07-30): the boundary is EXCLUSIVE — a refs string of
  EXACTLY 250 chars is REJECTED (SBR-NAV-01 / C30195, HTTP 400), while 243 chars pushes fine
  (IV-EXP-02 / C30588). So the real ceiling is ≤249; the "≤240 for margin" rule above is the one
  to assert on, and asserting `<= 250` is NOT safe.**

## AE. QuickBooks Unexported report + deposits/receives (proven 2026-09-10, SV-9866)

> Two sections used the name §AE. The other one is now **§AE-2** (CORE RETURNS: seed one from scratch, on a part sale or a work order (QA lead's recipe, 202). An older note saying "§AE" may mean either.
- **Report:** route `/reports/unexported-items`; endpoint `GET /api/bookkeeping/unexported-items?filters[0][field]=groupName&filters[0][value]=customer|vendor|journal_entry`. Row fields `type · typeLabel · group · number · customer · referenceId · errorMessage · date`. Tabs are Customers / Vendors / Journal Entries.
- **⚠️ The table is a Quasar VIRTUAL-SCROLL container, NOT paginated.** 30 rows render, the window does not scroll, and there is **no pagination control** — it looks like "only 30 of 588 are reachable" and that is FALSE. Scroll the `.q-virtual-scroll` ancestor of the `<table>` (32 → 74 rows and onward). Never report a pagination defect here without doing that first (Rule 75).
- **`/administration/QuickBooks` renders BLANK unless `localStorage.bookkeeping_enabled === "true"`.** The route guard reads that localStorage key directly (`isQuickBooksEnabled()`); the value ships in the login payload at `data.details.bookkeeping_enabled`. **Seed it in any boot script** next to `user` / `fe_permissions_wrapper` / `token`, or the page is empty and looks like a dead route. (The sidebar item under Administration → INTEGRATIONS is separately absent on both staging and the QA branches — only IBS shows — so the page cannot be reached by clicking either.)
- **`/api/bookkeeping/settings` is PUT-only** — `GET` returns 405 `Method Not Allowed (Allow: PUT)`. The bookkeeping mappings can be WRITTEN but not READ, so on a shared env you cannot snapshot them to restore afterwards. Do not clear a mapping on staging for a test.
- **Create a deposit:** `POST /api/deposits {workOrderId, amount, paymentMethod:'CASH'|…, depositDate, memo}` → 201 `{creditNumber:"DEP-####", status:"held"}`. UI: Finance tab → `button_new_deposit` → `select_create_deposit_payment_method` / `input_create_deposit_amount` / `input_create_deposit_memo` → **Submit Deposit must be clicked by coordinate** (a global `hasText` locator misses it). Add Deposit is offered on Estimate / Approved / In Progress / Review — **not** on Complete or Invoiced.
- **Customer payment:** `POST /api/customer-account/create-customer-payment` → `{bookkeepingSyncDeferred:true}` when a QuickBooks sync is queued. UI: `button_new_payment` → `select_payment_method` → `button_make_payment`.
- **Receive a vendor part — the payload the screen actually sends:** `POST /api/orders/receive-requested-parts` → **200**, body `{vendor_id, invoice_number, invoice_date, note, total, tax, items:[{id, cost, description, line_id, …}]}`. Blind-shaping this 500s; drive `/order/{orderId}?receive=1&returnTo=WorkOrder&returnId={woId}` and capture it. **Two traps:** (1) the per-item checkbox `checkbox_item_<itemId>` **STARTS TICKED** — clicking it turns receiving OFF and the button greys out with "Select at least one part to receive"; set `input_qty_<itemId>` instead. (2) **Assigning a vendor re-renders the group**, so the `input_invoice_*` / `input_qty_*` ids must be re-enumerated afterwards or `page.fill` times out.
- **`POST /api/inventory/orders/receive-view {orderIds:[…]}`** returns the receive screen's model, including `vendorMissing` per vendor group — handy for checking state without the UI.
- **Invoicing can be gated by IBS:** Create Invoice fires `GET /api/invoices/ibs/retrieveIBSApproval?workOrderId=…` → **400** while the work order shows **"Over Limit"**, and the click then only re-renders the estimate preview (no dialog, no write) — it looks like a dead button. Also seen: `GET /api/invoices/{woId}/details` → **500** on a particular work order, which kills the flow before it starts. Screen candidates by calling `details` first.
- **Work-order list:** `GET /api/work-orders?...&filters[0][field]=status&filters[0][value]=estimate|approved|in_progress|ready_for_review|complete|invoiced|paid` → `data.work_orders` (**not** `data.collection`); `totalPrice` is in **cents**. Statuses: `GET /api/work-orders/statuses`.

### QA branch asleep or "expired" sign-in — try these BEFORE asking for cookies (2026-10-26, SV-11685)
- `POST /api/quick-login` answering **302 → `https://sleep.qa.shopview.com/...?api=svNNNN`** means the branch back end is
  **asleep**, not that the cookies died. Wake it the way the sleep page's **Wake Up** button does:
  `POST https://fz4hhptxi8.execute-api.ca-central-1.amazonaws.com/default/toggleQaEnv {"action":"wake","env":"svNNNN"}`
  → "svNNNN is waking up."; poll `https://svNNNNapi.qa.shopview.com/` until it stops answering 302/503 (~90 s).
- The `sv_sso_session`/`PHPSESSID`/`cf_clearance` set is for **`.qa.shopview.com` — it works on every QA branch**. If one
  branch's saved cookies give 401 `sso_required`, try the newest set in `/tmp/qa*/cookies.json` (any ticket) before asking.

## L. Git practice with parallel workers
- **⚠️ Parallel workers SHARE ONE git index** — a bare `git commit` after `git add <own paths>` also
  commits whatever a sibling worker staged in between, sweeping their half-written files into the
  wrong commit. **Happened TWICE on 2026-07-30/31** (content survived both times, but history got
  muddied).
- **THE FIX (proven working): always commit PATH-SCOPED** — `git commit -- <explicit paths>` (or
  `git commit <paths>`), which commits only those paths regardless of what else is staged. **Never a
  bare `git commit` after staging, and never `git add -A` / `git add .`,** whenever other workers may
  be active. **Syntax gotcha:** `git commit -m "<msg>" -- <paths>` errors ("did not match any
  file(s)") — write the message to a temp file and use **`git commit -F /tmp/msg.txt -- <paths>`**
  (multi-line messages work cleanly this way too). *(proven 2026-07-31)*

## M. Figma: extract ALL frames from a design link (proven 2026-07-31, Filters)
**Use when** the user hands over one or more `figma.com/design/<fileKey>/...?node-id=A-B` links and
wants every frame/board captured. **Do NOT WebFetch the figma.com URL** (returns the app shell only)
and do not assume the Figma MCP is connected — it usually is not.

- **Creds:** a Figma **personal access token** goes at **`/tmp/figma-token`** (`chmod 600`; secret →
  `/tmp` only, NEVER committed; scripts must read the file, never inline the value). Verify with
  `GET https://api.figma.com/v1/files/<fileKey>?depth=1` → HTTP 200 + the file name. **`/tmp` is
  ephemeral — on a fresh container ASK THE USER for a token** (Figma → Settings → Security →
  Personal access tokens → scope *"File content read-only"*).
- **⭐ WHICH ACCESS ROUTE, and in what order (learned the hard way 2026-07-30/31, Filters — this
  ordering saves a day):** **ASK FOR A REST TOKEN FIRST when there is a BACKLOG of frames.** The
  **Figma MCP** `get_screenshot` needs no token and is cheap per call, but it has a **low per-seat
  tool-call cap** (*"You've reached the Figma MCP tool call limit for your View seat"* — no
  `retry-after`, so Rule 35's +9 h applies): it managed **6 boards then stopped**. **REST
  `/v1/images` with a token has no such cap** — it rendered the **remaining 6 in ONE call with no
  429** and finished an 85-board set that had been stuck for two days. So: **MCP is fine for one or
  two boards; a token is the only sane route for a backlog.** The two budgets are independent, so a
  capped MCP does not mean REST is capped, and vice versa.
- **⚠️ A LAYER TREE CANNOT ANSWER "IS THIS CONTROL PRESENT?" — ONLY A RENDER CAN.** This cost us two
  wrong "control X is absent" claims that we wrote into our own design notes as *corrections*: a
  toolbar sort icon and a `Status ↓` column indicator were both declared absent from a tree read and
  are plainly there in the PNG. **The reason:** an icon lives inside a component `INSTANCE` under a
  layer name containing no keyword you would search for. **Rule:** use the tree for *text* and
  *structure*; for any presence/absence question, render the board, crop the region and read it at
  2–3×. And when a render lands, **re-check every absence claim you made from the tree** — record the
  verdicts in a table (correct / wrong / indeterminate), and say plainly which ones the render could
  not settle (e.g. a heading row hidden behind an open panel).
- **Node-id format gotcha:** the URL uses a **dash** (`11817-27678`); the **API uses a colon**
  (`11817:27678`). Convert both ways.
- **Step 1 — enumerate the whole tree (Rule 17 completeness):**
  `GET /v1/files/<fileKey>/nodes?ids=<id1>,<id2>,...` (all ids in ONE call), then walk it:
  descend through `CANVAS` and `SECTION`, and **collect at the first `FRAME` / `COMPONENT_SET`**
  (do not recurse into a frame or you collect its inner layers as separate boards).
  **Dedupe by node id** — a link often points at a whole CANVAS that *contains* the other links, so
  the union is far smaller than the sum. *(Filters: 4 links → 118 hits → **85 unique boards**.)*
  State the exact total found before rendering.
- **Step 2 — read the exact on-screen labels WITHOUT any image:** walk the same tree collecting
  `TEXT.characters` per board, **skipping `visible:false`** layers. This is the Rule-9 wording source
  and it survives a rate limit. Also read `componentProperties`/`variantProperties` on `INSTANCE`
  nodes — that is how you prove a state (e.g. a chip rendered with variant `Disabled` vs `Selected`),
  and `COMPONENT_SET` children names give the full variant list (`Default/Hover/Selected/Disabled`).
  Layer NAMES also identify unlabelled icons (`Filter-lines`, `Columns`, `Switch-vertical` = sort).
  **⚠️ Never report a `visible:false` layer as design content** — Figma components are full of hidden
  placeholder text ("By ownership", "Administrator", "Placeholder").
- **Step 3 — render:** `GET /v1/images/<fileKey>?ids=<comma ids>&format=png&scale=2` returns
  `{images:{id:url}}` (signed S3 URLs), then `curl -L -o <file> <url>`.
- **⚠️ THE BIG GOTCHA — the images endpoint has a hard, long-window cap.** After ~24 renders it
  returns `HTTP 429 {"err":"Rate limit exceeded"}` with **`retry-after: ~37874` (≈10.5 HOURS)**.
  `scale=1` is capped identically (cost is not per-pixel), and no amount of backoff helps inside a
  session. The **`/nodes` endpoint is a separate budget and keeps working** — which is why Step 2
  matters. Practical rules: **render in small batches with a pause, most-important boards FIRST**,
  make the fetcher **resumable** (skip any file already on disk, cache the signed URLs to json), and
  when capped, fall back to (a) PNGs already exported for the same node ids in an earlier pass, and
  (b) the Step-2 text/variant extraction — then state the honest split in the deliverable.
- **⚠️ AND YOU MUST STILL GO BACK FOR THE MISSING FRAMES — Standing Rule 35 (mandatory, no
  authorization needed).** A rate limit is a DELAY, never an end state: "all the frames needed"
  means **100%**. When capped, create/update a **`PENDING-FIGMA-FETCH.md` queue file in that
  project's design folder** holding: an **OPEN** status header with the check-and-run instruction ·
  the file key · the exact **missing node ids + target filenames** · the **UTC error timestamp** ·
  **DUE-AT = error time + 9 HOURS** · the fresh `retry-after` for reference · the **exact resumable
  command** · and a **RETRY LOG** table (attempt #, timestamp, outcome, frames obtained, still
  missing, `retry-after`, next DUE-AT) wrapped in `<!-- RETRY-LOG-START -->` /
  `<!-- RETRY-LOG-END -->` markers so the fetcher appends its own rows and re-arms DUE-AT. Then
  **re-attempt at/after DUE-AT automatically without asking**; on another 429, append + re-arm
  (new error time + 9 h) and **repeat until every board has a PNG**. Check the queue at **every
  session start** and **before/after any work on that project or any design ingest**
  (`ls build/*/design-*/PENDING-FIGMA-FETCH.md`). **A design pass may NOT be called complete while
  a queue is OPEN** — state the shortfall ("73/85 PNGs; 12 pending, due-at <ts>") in the design
  notes AND the project's PROJECT-STATE.md. There is **no background timer** across sessions — the
  queue file + that mandatory check IS the mechanism. Live example (open):
  `build/filters/design-2026-07-31/PENDING-FIGMA-FETCH.md`.
- **Naming (Rule 19):** `<Section-Name>__<Board-Name>__<node-id-with-dash>.png` — board names repeat
  constantly ("Mobile" ×4, "Step 1" ×3), so the node id is mandatory to disambiguate.
- **Python gotcha:** do NOT name a helper script `enum.py` — it shadows stdlib `enum` and breaks
  `import json` with a circular-import error.
- **Helpers (copy these):** `build/filters/design-2026-07-31/tools/` — `enumerate_frames.py`
  (tree walk + dedupe), `texts.py` (visible-text per board), `render.py` (batch image request),
  `fetch_all.py` (**the resumable/idempotent fetcher — reads `frame-inventory.json`, skips boards
  already on disk, caches signed URLs in `imgurls.json`, runs from any cwd, and on a 429 prints +
  logs the error time / `retry-after` / DUE-AT into `PENDING-FIGMA-FETCH.md`; exit 0 = complete,
  2 = rate-limited & re-armed, 3 = short for another reason**). Canonical example output:
  `build/filters/design-2026-07-31/DESIGN-NOTES.md` (85-board inventory + design-vs-cases flags)
  and `build/filters/design-2026-07-31/PENDING-FIGMA-FETCH.md` (the Rule-35 retry queue).

## Jira/Confluence access
- **LOG IN TO JIRA / FILE OR READ A TICKET — the whole recipe is `build/ATLASSIAN-JIRA-ACCESS-METHOD.md`
  (§0a "THE FAST PATH" is copy-pasteable) with runnable scripts at `build/atlassian-login/`
  (`bridge.mjs` · `login.mjs` · `jira.sh`). Do NOT re-derive it.**
- Live browser login (headless Chromium via a fresh MITM bridge → id.atlassian.com email+password →
  a **6-CHARACTER ALPHANUMERIC** email code (digits + uppercase letters) — **not** 6 digits, typed into
  **six separate boxes** `input[data-testid^="otp-input-index-"]`) is the PRIMARY way to reach
  `shopview.atlassian.net`. **Check whether the Atlassian MCP even exists before planning around it**
  — there were zero MCP servers on 2026-08-04; REST v3 with the session cookie is the reliable path.
  Creds/cookies/codes in `/tmp` only, and `/tmp` is wiped by a container reset.
- **Writes with cookie auth need `Origin` + `Referer` on `shopview.atlassian.net` or every POST/PUT
  is `403 XSRF check failed`**; `/rest/api/3/search` is **410** → use `/rest/api/3/search/jql`
  (pages by `nextPageToken`). Full gotcha table: that doc's §5a.
- **Posting evidence (attachments + inline images + comment edit):** see §K "Jira evidence method".
- **FILING A DEFECT TICKET — the organisation's REQUIRED format: see the section of that name below.**

## Filing a defect ticket — the organisation's required format (ALL projects, ALL future tickets)

**Standing instruction from the QA lead, 2026-08-04. Every defect ticket we file, on every project,
uses these SEVEN sections IN THIS ORDER.** Do not re-derive this (Rule 27). Canonical worked examples:
`build/report-suite/defect-pack-2026-08-04/TICKET-1…6*.md` (filed as SV-8818…SV-8823).

| # | Section | What goes in it |
|---|---|---|
| 1 | **Description** | Simple, layman-understandable. Plain words, **no jargon, no codes, no endpoints**. What is wrong, so anyone in the business understands it — plus why it matters. |
| 2 | **Branch / Environment** | **Stated explicitly, never assumed:** the branch/URL tested (e.g. `https://sv8582.qa.shopview.com`), the API host, the **build marker** (`<meta name="app-version">`, e.g. `v3.4.1-0ed4433`), the org/location ids, and the **date/time observed**. |
| 3 | **Steps to reproduce** | **REAL numbered steps a layman can follow**, using the **exact on-screen labels** (Rule 9). **If data is needed, include the steps that CREATE it.** **NAME THE EXACT TEST DATA — see the hard requirement below; a step that does not name it is non-compliant.** **NO API calls in this section**, and no "requires a large dataset" hand-waving — a person clicking the product must get end to end. If the fault genuinely cannot be reached from any screen, **say exactly that** and point at section 7. |
| 4 | **Expected behaviour** | What should happen, in plain words. Quote the governing requirement if there is one (Rule 25). |
| 5 | **Current behaviour** | What actually happens, in plain words. |
| 6 | **Images** | Attach them **AND embed them inline so they RENDER in the description** — not merely a file list. If no image exists, **say so and say why** (never imply one). |
| 7 | **Technical details for developers** | **LAST.** ALL the codes, endpoints, request/response bodies, request ids, timings, row counts, spec references, extracted file text, repo evidence paths. Everything technical lives here **and nowhere above**. |

### TWO THINGS THAT MUST NEVER APPEAR IN A TICKET

1. **No reference to our test cases** — no "QA test cases affected" section, no internal case IDs
   (`SBR-EXP-10`), no C-ids, no TestRail links. Keep that mapping in OUR records (e.g.
   `build/report-suite/defect-pack-2026-08-04/CASE-IMPACT.md`).
2. **No "this QA branch is not final / this finding is provisional / close it if already fixed"
   disclaimer.** **The QA lead's reasoning, recorded:** *every QA branch is always non-final — they keep
   changing it — so saying so adds nothing, and it is OUR job to keep the test cases accurate, not the
   developer's job to caveat our findings.* **A defect hedged as provisional invites dismissal.**

> ⚠️ **DO NOT OVER-APPLY #2.** This drops the **Jira-facing text only.** The **Standing Rule 49 re-check
> obligation still stands INTERNALLY** — the `RECHECK-QUEUE.md` files stay exactly as they are, and a
> finding taken from a non-final build is still re-checked when the build moves. A future pass must not
> read "no provisional disclaimer" as "no re-check duty".

### HARD REQUIREMENT ON SECTION 3 — NAME THE EXACT TEST DATA (QA lead, 2026-08-04)

**His words, verbatim:** *"This is not reproducible with the canned line I used, either you used a
different canned line (You should always name the canned line you used) unblock yourself by using
different canned lines."*

**THE RULE: a reproduction that does not name the data it used is NOT A REPRODUCTION.** Steps to
reproduce must name **every piece of data the behaviour could depend on, by its exact on-screen
name** — because the reader will pick a *different* one, get a *different* result, and close the
ticket. That is exactly what happened to SV-8821.

**NAME ALL OF THESE (every one that the flow touches; write "any" ONLY where you have PROVEN it does
not matter, and say how you proved it):**

| What | How to name it |
|---|---|
| **the canned line / pre-set job** | its exact name, e.g. *HD CVIP air brake trailer single/tandem* — and its price shape (fixed labour · fixed line total · hourly rate), because the catalogue mixes all three |
| **the customer** | the exact company name, e.g. *Aaborough Works* |
| **the contact person** | the exact name — **and whether one is set at all**, which is itself a behaviour-changing state |
| **the part** | part number **and** whether it is cored / special-order / in stock |
| **the asset** | year + make + model **and** VIN/serial, e.g. *2020 Ford Transit, VIN 86J8FAC1VALJ43SJY* |
| **the work-order state** | Estimate · Approved · Complete · **Invoiced** · Paid — these behave differently |
| **the location / workplace** | e.g. *Staging Heavy Duty - 9919* — writes are workplace-scoped |
| **the role / user** | who you were signed in as, e.g. `admin@shopview.com` (Administrator) |
| **the date range** | the exact from/to used, and the report's own date basis |
| **money** | the resulting totals, so the reader can confirm they built the same thing |

**COMPLIANCE TEST — apply it to your own text before filing:**
- ❌ *"Create a work order with a canned line."* — non-compliant.
- ✅ *"Create a work order and add canned line **HD CVIP air brake trailer single/tandem** (fixed
  labour, $350.00). The total should read **$406.09**."* — compliant.

**AND STATE WHAT YOU RULED OUT.** If several values were tried, list them and their results — a
short table of *"these behave the same"* saves the reader the work you already did, and it is the
proof that the variable is not the cause. If a value could **not** be tried, say which and why.

**RATIONALE — this is exactly how SV-8821 was lost.** Its steps said *"choosing a pre-set (canned)
job so it carries a price"*, naming none. The seeding script behind the evidence had silently
filtered the catalogue to `c.fixed_price && workplace === HD` — **11 of the 79 canned lines** — so the
report rested on a narrow slice nobody could see. The QA lead used a different one, saw it work, and
closed the ticket. **Re-testing then showed the canned line was never the variable at all: the real
condition was that the work order had no CONTACT person, which disables the Finance tab entirely
("Please select a contact for the asset") and makes the failure unreachable from any screen.** Naming
the data in the first place would have surfaced that in the first hour. Full evidence:
`build/report-suite/defect-pack-2026-08-04/repro-sv8821/` and the corrected SV-8821 description.

### INLINE IMAGES — the mechanism that actually works (proven 2026-08-04)

A hand-built ADF `media` node **fails**: `PUT /rest/api/3/issue/{key}` returns **400
`ATTACHMENT_VALIDATION_ERROR`** because the media `id` must be a **media-services UUID**, not the
attachment id. The working route is **wiki markup through API v2**, which makes Jira resolve the
filename server-side:

1. `POST /rest/api/3/issue/{KEY}/attachments` (multipart `-F file=@…`, header
   **`X-Atlassian-Token: no-check`**) → note the returned `id` and **check `size` against the source file**.
2. `PUT /rest/api/2/issue/{KEY}` with `description` as a **wiki-markup STRING** containing
   **`!the-file-name.png|width=900!`** → HTTP 204.
3. **VERIFY it truly renders inline, do not assume:** `GET /rest/api/3/issue/{KEY}?fields=description&expand=renderedFields`
   → the stored ADF must contain a **`mediaSingle` › `media`** node whose `attrs.id` is a **36-char UUID**,
   **and** `renderedFields.description` must contain a real
   **`<img src=".../rest/api/3/attachment/content/<attachmentId>">`**. An attachment with no media node
   is *attached but not inline* — that fails this format.

Wiki-markup quick reference: `h2. Heading` · `*bold*` · `_italic_` · `{{monospace}}` ·
`{noformat}…{noformat}` (code blocks) · `{quote}…{quote}` · `* bullet` · `# numbered` · `----` (rule) ·
`||header||header||` then `|cell|cell|` (tables) · `!image.png|width=900!`.
Reusable converter: `/tmp`-side `md2wiki.py` pattern documented in
`build/ATLASSIAN-JIRA-ACCESS-METHOD.md` §5a; give descriptions to v2 as wiki markup, **not** ADF, when
they contain images.

### THREE HARD GATES BEFORE AND WHILE FILING (QA lead, 2026-08-04 — Standing Rules 51 / 52 / 53)

**These three came in AFTER the six tickets below were filed, and each one corrected something that
pass got wrong. Read them before you file anything.**

**1. API-RELATED TICKETS ARE NEVER FILED WITHOUT ASKING — EVERY TIME (Rule 51).**
His words: *"do not create the tickets which are related to API , if there are any ASK me (ask again if
I have previously given a go ahead for the API tickets with the Non API tickets) and create them ONLY
if I ask you to create them"*. **A BATCH APPROVAL DOES NOT COVER THE API ITEM INSIDE IT** — ask again,
naming it, even if he already approved the batch.
**The reachability test:** if the defect is **invisible to a user and to a manual tester — reachable
only by calling an endpoint directly with a request the product's own screens never send — it is
API-RELATED.** If **the same failure also happens through the product's own screens**, it is a
**user-facing** defect that merely happens to be characterised technically (a 500 in the evidence does
**not** make it API-related).
**Method:** list API-related findings in **their own section of the defect pack BEFORE filing** (canonical
vehicle: a dated `API-SPLIT.md` beside the pack, e.g.
`build/report-suite/defect-pack-2026-08-04/API-SPLIT.md`), ask separately in plain words, file only on a
yes. **Already filed one? Withdraw on his ruling — CLOSE it by workflow transition with a plain-language
comment, set priority Low first, and NEVER DELETE** (deletion is irreversible; a withdrawn ticket with
its reasoning on the record is worth more). **Keep the finding in the pack — we withdraw the ticket, not
the finding.** Read alongside **Rule 24**: FE-blocks + BE-allows is a **PASS**, not a defect at all.

**2. PARENT = THE EPIC; THE OWNING STORY IS *LINKED*, NOT PARENTED (Rule 52).**
His clarification, verbatim and operative: *"So Yes, attach the tickets to the Epic as Parent but when
you liunk th etickets to the stories they should be linked as their story defects. You did it correctly
before."*
**Do NOT reparent a defect onto a story, do NOT convert it to a `Story Defect` subtask, do NOT create
replacement issues or close the original as a duplicate to get a story parent.**
**Why this shape is CORRECT and not a workaround:** in project **SV**, **`Bug` (10008) is hierarchy
level 0** — same level as `Story` (10245) and `Task` (10005) — so **its parent may only be an `Epic`
(10006, level 1)**. The only story-level child vehicle is **`Story Defect` (10007), a SUBTASK at level
−1**, and **Jira REFUSES the level-0 → subtask conversion** (both attempts proven 2026-08-04):
`PUT /rest/api/3/issue/{key}` with `issuetype:10007` + `parent` → **400
`{"pid":"Issues with this Issue Type must be created in the same project as the parent."}`** (misleading
— the parent *was* in the same project); `issuetype` alone → **400 `{"issuetype":"Issue type is a
sub-task but parent issue key or id not specified."}`**. An unwinnable pair.
**The LINK TYPE is his to name — never guess.** Available in this Jira (`GET /rest/api/3/issueLinkType`,
read live 2026-08-04): **Blocks** · **Cause** (`caused by`/`causes`) · **Cloners** · **Duplicate** ·
**Fixes** · **Polaris work item link** · **Relates** · **Split**. **None is a defect-of / is-defect-for
type**, so if a "story defect link" is asked for, **change nothing and ask which of the eight he means.**

**3. PRIORITY IS ALWAYS `Low` — NEVER `High` (Rule 53).**
His words: *"never mark the priority as High for the tickets you create always keep the priority as
LOW"*. Priority is **his to raise, not ours to assert**. Severity belongs in the ticket's words and in
the `Severity` field, **never** in `Priority`.
**⚠️ AND NEVER "RESTORE" A FIELD HE HAS CHANGED.** He works in the Jira UI **under this same account**,
so **his edits are indistinguishable from ours in the changelog** — the author column reads our own
name. A change with no action of ours is **his triage**, to be **asked about, never reversed**. Tells: a
**selective, semantically coherent** change (only the `High` ones moved) or a **transition that sets a
resolution**. On 2026-08-04 a pass read his four `High → Low` downgrades as drift and "restored" them;
he re-applied `Low`, and the changelog now carries **`High → Low → High → Low`** on all four.

### Fields to set on a ShopView `SV` bug (from `createmeta`, 2026-08-04)

`project` · `issuetype` (**`Bug`**) · `summary` · `description` · `labels` · **`priority` — ALWAYS
`Low`** (Rule 53; the field offers Highest/High/Medium/Low, we use `Low`) · `customfield_10418`
**Severity** (High/Medium/Low — put the real severity HERE) · **`customfield_10153` "Product Area" —
REQUIRED** (Reports & Dashboards · Work Orders · Customers · …).
**Parent:** the **Epic** (see gate 2 above) — a `Bug` is hierarchy level 0 so an Epic is the only parent
it can take. **Attach the owning story as a LINK** (`POST /rest/api/3/issueLink`), not a parent.
**Withdrawing a ticket:** read `GET /rest/api/3/issue/{KEY}/transitions` and use the closest close
transition — on `SV` that is **`Close` (id 8) → status `OBSOLETE`**, whose post-function sets
**`resolution: Done`** with no resolution screen. Comment first (v2 `POST /rest/api/2/issue/{KEY}/comment`
takes a plain string), then transition, then read back status + resolution + priority + comment.

---

## Navigation Map

How to reach each screen. SPA routes are under `app.staging.shopview.com`. Top nav
items are **gated by permission** (a hidden item means the role lacks the perm).

| Screen / Feature | Nav path (from the top) | SPA route | Notes |
|---|---|---|---|
| Work Orders list | Top nav → Work Orders | `/workorders` | Gated by `workOrdersView`. |
| Work Order detail | WO list → click a row | `/workorders/{id}/lines` | **Existing-WO detail bounces to `/workorders` on mount for ALL roles incl. admin.** Only a **freshly-created** WO reliably lands on the detail/lines page — create fresh to test line/part/finance flows. |
| WO Finance tab | open WO → **Finance** tab | (within WO detail) | Gated by `invoicingPaymentsView` **AND** `seeFinancialData`. Holds Create Invoice / Add Deposit / invoice kebab (Reverse / Issue Credit). |
| WO Parts tab | open WO → **Parts** tab | `/workorders/{id}/parts` | Direct URL to `/parts` sub-route returns page-not-found without WO context (SPA needs WO loaded). Order Parts is meant to gate this tab (visibility looked identical ON/OFF — needs manual confirm). |
| WO Lines / Notes / Stats tabs | open WO → tab | (within WO detail) | Tabs render as Lines / Parts / Notes / Stats (+ Finance when invoicing+SFD on). |
| Schedule (calendar) | Top nav → Schedule | `/schedule` | Gated by `scheduleView`; shows ALL users' appointments. Create/delete = click/drag on the grid (no persistent button). |
| Parts (department) | Top nav → Parts | `/parts` | Gated by Parts Department parent. Parent OFF → nav item gone and inner pages redirect to `/workorders`. |
| Part Sales | Parts → Part Sales | `/parts/part-sales` | **Route is flaky in the harness** (sometimes never reaches `domcontentloaded`; `page.evaluate` hangs) while admin/catalog/vendor routes load fine. `/part-sales`, `/partsales` are NOT valid (page-not-found). |
| Catalog | Parts → Catalog | `/parts/parts-catalogue` | Read-only without Create&Edit. |
| Inventory | Parts → Inventory | `/parts/inventory` (also `/inventory`) | "New Inventory Part" button with Create&Edit. |
| Part History (inventory) | Parts → Inventory → **clock icon** next to a part | `/parts/inventory` | Clock icon (tooltip **"Part History"**) opens that part's history. This is a **separate feature** from the WO View History Logs permission. **Part Sales has NO history.** (Confirmed with product owner.) |
| Vendors | Parts → Vendors | `/parts/vendors` (also `/vendors`) | Supply-chain sub-tabs: Purchase Orders, Vendor Invoices, Returns, Vendors. |
| Parts → Returns | Parts → Vendors → Returns tab (or Parts → Returns) | `/parts` → Returns | Returns list; row three-dots → "Return to inventory" / "Delete Return". |
| Customers | Top nav → Customers | `/customers` | Gated by `customersView`; OFF → nav gone and `/customers` redirects to `/workorders`. Customer detail tabs: Work Orders / Part Sales / Contacts / Assets(vehicles) / Notes / Payments. |
| Reports | Top nav → Reports | `/reports` | Gated by `reportsPageAccess`. Left nav groups: A/R Aging (Summary/Detail/Collection), A/P Aging (Summary/Detail/Unpaid Invoices), Sales Tax, Timesheet Activities. |
| A/R & A/P aging reports | Reports → left nav | `/reports/ar-aging-summary`, `/reports/ap-aging-summary`, `/reports/ap-unpaid-invoices`, `/reports/ar-aging-collection` | Now follow **Reports** permission (all-or-nothing), per updated spec. |
| Timesheet Activities | Reports → Timesheet Activities | `/reports/punch-clock-activities` | Default report view; gated by `timesheetsView` (+ reports). |
| Administration (Settings home) | left sidebar → Settings group | `/administration`, `/administration/settings` | No perms → `/administration` redirects to `/workorders`; no SETTINGS group in sidebar. |
| Roles & Permissions (roles list) | Settings sidebar → **Roles & Permissions** | `/administration/roles-permissions` | Heading "Roles & Permissions". "Create custom role" button. Gated by `settingsApp` (App Settings). |
| Create/Edit role | Roles list → "Create custom role" (or pencil) | `/administration/roles-permissions/new` · `/administration/roles-permissions/{id}/edit` | Template picker modal → Apply → `/new?template=...`; Skip → blank `/new`. View-only summary at `/{id}/summary`. |
| Staff | Settings sidebar → Staff | `/administration/staff` | Role user-counts link here as `?roleName=<RoleName>`. |
| Locations / Departments / Taxes | Settings sidebar (App group) | `/administration/locations`, `.../departments`, `.../taxes` | App Settings group also holds Settings + Staff + Roles & Permissions. |
| Service settings | Settings sidebar → Service group | `/administration/labour-types` (Labor Rates), `/canned-lines` (Canned Lines), Asset Types, Inspection Templates | Gated by `settingsService`; OFF → these redirect to `/administration/locations`. |
| Parts settings | Settings sidebar → Parts group | Pricing, Bin Locations, Categories | Gated by `settingsParts`. |
| Finance settings | Settings sidebar → Finance group | Payment Methods | Gated by `settingsFinance`. **No QuickBooks entry present** (relocation not implemented). |
| Data Import | Settings sidebar → Imports group | Contacts, Assets, Vendors, Inventory, Invoices | Gated by `settingsDataImport`. |
| Wages | (per-staff) Staff → Edit Staff Member | (modal) | `settingsWages` reveals Salary Type + Hourly Rate on the staff modal. |
| Integrations | Settings sidebar → Integrations | `/administration/quickbooks`, `/administration/finance/quickbooks` (routes exist) | Shows only **IBS**; QuickBooks absent. |

---

## WORK ORDERS

### Create a WO
- **UI path:** Top nav → Work Orders (`/workorders`) → **New / New Work Order** button → New Work Order dialog (Customer selector + Asset selector) → Create.
- **API:** `POST /api/work-orders/` (create). Dialog offers inline **Add** buttons for Customer and Asset that open working create forms.
- **Preconditions:** `workOrdersView` + `workOrdersCreateAndEdit`. Customer selector lists customers even when `customersView` is OFF (feature-access vs data-access).
- **Gotcha/Unblock:** `work-orders/create` returns **HTTP 500 in some sessions** — reuse an existing record or create via the UI. Custom Quasar dropdowns for Customer/Asset resist automation; the New WO dialog's Add-Customer/Add-Asset buttons are **NOT gated** by `customersCreateAndEdit` (they appear and function regardless — a known FE-gating gap). **Create fresh** whenever you need to reach a WO detail page.
- **Confidence:** Medium (dialog + affordances confirmed; full automated save flaky).

### Open / navigate a WO
- **UI path:** Work Orders list → click a row → WO detail `/workorders/{id}/lines`.
- **API:** `GET /api/work-orders/view/{id}` · `GET /api/work-orders/lines/{wo}` · list `GET /api/work-orders` / `GET /api/work-orders/simple-list`.
- **Gotcha/Unblock:** **Existing-WO detail bounces back to `/workorders` on mount for every role (incl. admin).** Deep-links and row-clicks both bounce. **Workaround: create a fresh WO** — only freshly-created WOs reliably land on the detail/lines page — then run line/part/finance actions there.
- **Confidence:** High (bounce reproduced across all roles).

### Add a line
- **UI path:** WO detail → Lines tab → **New Line** button → New Line dialog (includes "AI - SHOPCOACH LINE BUILDER" entry).
- **API:** `POST /api/work-orders/lines/create`. Canned-line pick source: `GET /api/work-orders/canned-lines` **(verify — not evidenced in artifacts; the `/canned-lines` seen is the Service-settings SPA route)**.
- **Preconditions:** `workOrdersView` + `workOrderLinesCreateAndEdit` (New Line button + ShopCoach builder are gated by `workOrderLinesCreateAndEdit`; hidden when OFF).
- **Gotcha/Unblock:** `work-orders/lines/create` can return **HTTP 500** in some sessions. Line persisted end-to-end when created via the New Line dialog (Lines count incremented).
- **Confidence:** High (line added + persisted).

### Change a line's status (approve / authorize a line)
- **UI path:** WO detail → Lines grid → per-line **Approve** button (or bulk **Set line status**).
- **API:** `POST /api/work-orders/lines/change-status` body `{line_id, status:'authorized', workOrderId}` → **200**. Status advances `authorization_required` → `authorized`.
- **Preconditions:** line in an approvable state; `workOrderLinesCreateAndEdit`.
- **Confidence:** High (executed, 200).

### Bulk line status change
- **UI path:** WO detail → Lines grid → select lines → bulk-action menu (**Set line status | Delete lines | Split work order**) → Set line status.
- **API:** `POST /api/work-orders/lines/change-lines` → **201** (body `{data:[]}` on success). Bulk-complete works even for another tech's line (SV-8042 own-data bypass — needs manual confirm with default Technician role).
- **Confidence:** High (executed, 201, from SV-4112).

### Delete a line
- **UI path:** WO detail → Lines grid → select line → bulk-action menu → **Delete lines**.
- **API:** `POST /api/work-orders/lines/delete-lines` → **200**. Guard: `POST /api/work-orders/lines/check-delete` **(verify — endpoint named in task, not evidenced)**.
- **Preconditions:** `workOrderLinesDelete`. **A line is deletable in any status EXCEPT Complete.**
- **Confidence:** High for delete-lines (executed 200, Lines count decremented); (verify) for check-delete guard.

### Approve / authorize a WO (send for approval)
- **UI path:** WO detail → approvals / Send-to-Portal action.
- **API:** `POST /api/work-orders/approvals/create-approval-request`.
- **Gotcha/Unblock:** This `create-*` endpoint returns **HTTP 500 for BOTH Office and Admin** in-session (the create-* session quirk) — a clean 403 could not be isolated. WO/line status ladder: **Uncomplete / Approved / Authorized / Complete**.
- **Confidence:** Medium (endpoint mapped; 500 quirk observed).

### Uncomplete a WO, then delete it
- **UI path:** WO header three-dot menu → (Uncomplete) → then Delete Work Order.
- **API:** `POST /api/work-orders/delete` body `{work_order_id}`. **Move the WO to Uncomplete first** — delete requires it.
- **Preconditions:** `workOrdersDelete`. Without it: header menu shows only Audit Log/Timesheets (no Delete) **and** the endpoint returns **403 "Access denied."** (verified for Parts Manager).
- **Confidence:** High (403 gating confirmed; Uncomplete-first rule documented).

### Edit WO header / change service advisor
- **UI path:** WO detail → header fields / service-advisor selector.
- **API:** `POST /api/work-orders/change-service-advisor`.
- **Gotcha/Unblock:** FE hides it for Technician, but the **backend does NOT enforce it** — a Technician POST to `change-service-advisor` actually changed the field (FE-only display gate). Expected-denial cases must be verified in the **UI**, not by the endpoint.
- **Confidence:** High (FE-only gate proven).

### Edit asset fields on a WO (mileage / engine hours / plate / VIN)
- **UI path:** WO detail → vehicle/asset fields (VIN via **Edit Vehicle** form).
- **API:** `POST /api/work-orders/change-mileage` · `.../change-engine-hours` · `.../change-licence-plate` (all → **201**); VIN via `POST /api/vehicles/change` → **201**.
- **Confidence:** High (all four executed + persisted).

### Complete the Review step (why it blocks Create Invoice)
- **UI path:** WO detail → Review action (surfaces when the WO is in a reviewable state).
- **Gotcha/Unblock:** An **unclicked Review button blocks Create Invoice.** Create Invoice only enables after Review is complete (WO moved Approved → Reviewed → Complete). The Review action's visibility is gated by the `woReviewWorkOrders` sub-toggle.
- **Confidence:** High (Create-Invoice prereq confirmed across roles).

---

## PARTS

### Add a part to a line
- **UI path:** WO detail → Lines → line **more_vert** menu → **Request part** / Add Part window → Save & Close.
- **API:** part request creation flows through the WO part endpoints; category edit on an existing request uses `POST /api/work-orders/part/change-request` → **200** (recalculates sellPrice/margin; category select editable for inventory parts).
- **Gotcha/Unblock:** The Add-Part combobox + Save&Close flow is **harness-flaky** (SV-5132: modal sometimes doesn't close). Needs a role with add-parts permission (`woAddParts`; stock Technician role has it false).
- **Confidence:** Medium (change-request 200 confirmed; add-part flow flaky).

### Order / pick a part
- **UI path:** WO detail → Parts grid → blue **Order** button (part in "Auth to order") or green **Pick** button (in-stock part).
- **API:** `POST /api/work-orders/part/perform-request-status-action` body `{part_request_id, action:'order'|'pick'}` → **201**. Order: `authorized_to_order` → `waiting_to_receive`; Pick: in-stock → moves toward Received.
- **Preconditions:** `woOrderParts` (+ SFD) for Order; `woPickParts` for Pick. **Both are FE-only gates** — the endpoint returns **400 validation, not 403**, with only `workOrdersView` (confirm the Pick/Order control renders in the UI to test the gate).
- **Confidence:** High (order + pick both executed, 201).

### Receive a part (so it has a real part number)
- **UI path:** Parts / receiving flow (mark the ordered part received).
- **Gotcha/Unblock:** **Invoicing is blocked by parts that are "Requested", show `(-)`, or have no part number/badge.** The **OVER LIMIT** customer badge does **NOT** cause this — the real cause is a blank/missing part number. Fix: **delete the bad request and re-add the part WITH a number, then receive it** so it becomes a genuinely RECEIVED numbered part. (Auto Pick bug SV-6873: approving a quoted part can pick 2×qty — verify.)
- **Confidence:** High (documented as the Create-Invoice unblock across multiple runs).

### Catalog: create / edit / delete a part
- **UI path:** Parts → Catalog (`/parts/parts-catalogue`) → **New Catalog Part** (create) / open part → edit / delete.
- **API:** `POST /api/parts-catalogue/add-catalogue-part` → **201** · `POST /api/parts-catalogue/change-catalogue-part` → **200** · `POST /api/parts-catalogue/remove-catalogue-part?id=<partId>` → **200**.
- **Preconditions:** Catalog View/Create&Edit/Delete. Cost & price columns gated by **SFD** (ON shows Average Cost/Sell Price, OFF hides them; item still creatable).
- **Gotcha/Unblock:** **Backend does NOT enforce catalog edit/delete** — Office (view-only) `change-catalogue-part` returned **200** and persisted; Parts Tech (no delete perm) `remove-catalogue-part` returned **200**. FE hides the controls but the API is open — verify denials in the UI.
- **Confidence:** High (all three executed).

### Inventory: create / delete a part
- **UI path:** Parts → Inventory (`/parts/inventory`) → **New Inventory Part** (create) / row delete.
- **API:** `POST /api/inventory/parts/create` → **201** · `POST /api/inventory/parts/delete` → **201**. List: `GET /api/inventory/parts`. Orders: `GET /api/inventory/orders`.
- **Part history:** Each part row has a **clock icon** (tooltip **"Part History"**) under Parts → Inventory that opens that part's history. This is a **separate feature** from the work-order View History Logs permission and is NOT gated by it. **Part Sales has NO history at all.** (Confirmed with product owner.)
- **Confidence:** High (create + delete executed as Parts Manager, 201).

### Vendors: create / delete
- **UI path:** Parts → Vendors (`/parts/vendors`) → **New Vendor** form (Name required; Country, Taxes) → Save & Close.
- **API:** `POST /api/parts-catalogue/add-vendor` → **201** · `POST /api/parts-catalogue/remove-vendor` → **201**. Vendor detail (with sensitive fields credit_term/credit_limit/tax_id): `GET /api/parts-catalogue/vendor/{id}`.
- **Gotcha/Unblock:** UI vendor save can be blocked by a **Google Maps overlay**; the API create needs a **valid `tax_id` UUID** (returns 400 validation without one, never 403). Vendor credit: `POST /api/parts-catalogue/vendor/credit/create` → **200**.
- **Confidence:** High (add/remove executed as Parts Manager, 201).

### Part Sales: create
- **UI path:** Parts → Part Sales (`/parts/part-sales`) → create.
- **API:** `POST /api/part-sales` body `{company_id:<customer>}` → **200** (new part-sale, status Estimate). List `GET /api/part-sales`.
- **Preconditions:** `partSalesCreateAndEdit` (+ `invoicingPaymentsCreateAndEdit` to invoice it).
- **Gotcha/Unblock:** **The `/parts/part-sales` SPA route is flaky** — it repeatedly failed to finish loading in some sessions (blocked cases 26411/26412). If the UI won't load, hit `POST /api/part-sales` directly after confirming the FE gate is reachable.
- **Confidence:** High for the endpoint (executed 200); route itself flaky.

### Part Sales: Fees & Discounts VIU recipe (staging, proven 2026-07-22)
- **Part sales ARE work orders under the hood** — use the WO endpoints, NOT `/api/part-sales/{id}` (that 404s for detail/delete).
  - Detail route (SPA): `/parts/part-sale/{id}/part-requests`; Statistics section renders further down the same view.
  - Read: `GET /api/work-orders/view/{id}` (has `adjustments[]`, `adjustmentsSummary`, `editable`, `deletable`) and
    `GET /api/work-orders/lines/{id}` (`data.collection[0].part_requests[]`, each with `adjustments[]`).
- **Create:** `POST /api/part-sales {company_id}` → 200 `{data:[{id}]}` (harvest `company_id` from any `work-orders/view`).
- **Add parts (UI, reliable):** open detail → `[data-test-id="button_add_part"]` → `[data-test-id="select_part"]` type a
  catalogue name → click first `.q-menu .q-item` → set qty (`input_bin_quantity_*` for inventory, else
  `input_workorder_part_quantity`) → **"Save & Add Part"** (repeat) / **"Save & Close"** (last).
- **Add fees/discounts (API):** `POST /api/work-orders/adjustments/add` with
  `{workOrderId, kind:'fee'|'discount', name, calculationType, amount, maxCap:null, scope, targetId, taxable:true, templateId:null, description:null}`.
  - Part-line: `scope:'part_line'`, `targetId:<part_request id>`, calc `pct_parts` (or `flat`).
  - Whole parts-sale: `scope:'whole_wo'`, `targetId:null`. **Percent uses `pct_subtotal`** (⚠ `pct_total` → 400 "Invalid
    calculation type" on part sales); flat uses `flat`. (`pct_grand_total` is the company Processing-Fee template.)
- **Row/menu test-ids:** per-part ⋮ = `button_part_request_menu_{partId}` (ABSENT on non-editable sales → add blocked);
  top-right whole-sale ⋮ = `button_part_sale_nav_bar_menu` ("Delete / Add Parts Sale Fee / Discount / Set status");
  card adjustment kebabs = `button_parts_sale_adjustment_actions_{adjId}`.
- **Filled-cell breakdown viewer:** click the F&D cell text (e.g. `text=/Part Fee/`) → dialog "Fees & Discounts" with cols
  Name/Type/Calculation/Amount/Max Amount + "Net adjustment"; per-row `i:text-is("delete")` → confirm "Remove Fee /
  Discount" → "Remove".
- **Delete a part sale:** `POST /api/work-orders/delete` (201) — driven from top-right ⋮ → Delete → confirm. Re-GET
  `work-orders/view/{id}` then returns 400 (gone). (Direct `DELETE /api/part-sales/{id}` and `DELETE /api/work-orders/{id}` 404.)
- **Confirmed labels (SV-8479 build, staging):** F&D column has NO "+ Add"; per-part menu "Add Part Fee / Discount";
  per-part dialog title "New Part Fee / Discount" + subline "Applying To: Line N Part — Part — (pn) name"; whole-sale menu
  "Add Parts Sale Fee / Discount" + dialog "New Parts Sale Fee / Discount" + subline "Applying To: Entire Parts Sale";
  card "Parts Sale Fees & Discounts" plain text w/ bracket % (fee no sign, discount minus, flat name-only); Financial Info
  "Fees & Discounts (N)" directly above Subtotal; Statistics F&D section headings "% Amount" (flat = blank %); jurisdiction
  note below Taxable Yes/No dropdown in every dialog.
- **Confidence:** High (all executed live 2026-07-22, admin with Part Sales C&E + See Financial Data).

### Returns: create / list / delete
- **UI path (create from WO):** WO line → part context menu → **Return** → "Add new part return request" dialog (Return Reason, Quantity) → confirm.
- **UI path (create from WO, manual):** returns list / WO part actions.
- **UI path (delete):** Parts → Returns → row three-dots → **Delete Return** → "permanently delete" confirmation (No / Yes).
- **API (create):** `POST /api/work-orders/part/make-return-request` → **200** (returns a new return-request id) · alt `POST /api/part/manual-return-request/create` → **201** (creates part-return, status "returned").
- **API (delete):** `POST /api/work-orders/part/remove-return-request` body `{part_return_request_id}` (or `{partReturnRequestId}`) → **200** · also seen: `POST /api/work-orders/part/delete-return-request` → **200** (return-request count drops).
- **API (list):** `GET /api/work-orders/part/list-return-requests`.
- **Preconditions:** returning a part from a WO requires **no permission** (endpoint never 403s; falls through to business validation — e.g. 400 "Cannot return inventory part" / "part_id: Not found"). Deleting a return currently works even without `invoicingPaymentsDelete` (old Vendor&Order-Delete gating still applies — SV-7911 not enforced).
- **Gotcha/Unblock:** **A return cannot be deleted on a COMPLETED WO — uncomplete the WO first.** Also, to return a received part the WO must be uncompleted (line status Authorized).
- **Confidence:** High (create + delete both executed, 200/201).

### Cores (core OK / Not-OK)
- **UI path:** WO line → core inspection control (appears on the line).
- **Preconditions:** requires a **core-bearing part that has been RECEIVED and is awaiting core inspection** — the control does not appear on a normal line. Governed by **WO Lines Create & Edit** (covers core OK/Not-OK + line story/history).
- **Gotcha/Unblock:** the core data state could not be seeded in the harness (parts add+receive flow not drivable) — needs manual setup of a received core part.
- **Confidence:** Medium (precondition + gate documented; not driven).

---

## INVOICING / PAYMENTS

### Create an invoice
- **UI path:** WO detail → **Finance** tab → **Create Invoice** button. (After success the app auto-opens a "New Customer Payment" dialog.)
- **API:** `POST /api/invoices/create` → **201** (returns invoice_id; WO status → "Invoiced"). Invoice detail `GET /api/invoices/{id}/details`. Estimate PDF/HTML `POST /api/work-orders/invoices/estimate`.
- **Preconditions (ALL required):** every part **RECEIVED with a real PART NUMBER** (no "Requested", no `(-)`, no badge) **AND** the **Review** step completed **AND** `invoicingPaymentsCreateAndEdit` + `seeFinancialData` (SFD OFF → no Finance tab at all, even with V/E/D).
- **Gotcha/Unblock:** **OVER LIMIT badge blocks nothing** — if Create Invoice does nothing, it's a missing part number or an unclicked Review, not the credit badge. Use a **clean throwaway customer** + a fresh WO taken Approved → Reviewed → Complete.
- **Confidence:** High (created 201 across Foreman/SM/SA/SSA).

### Reverse an invoice
- **UI path:** WO detail → Finance tab → invoice **three-dot** menu → **Reverse** → Warning ("re-open and undo the invoice") → confirm Reverse. (Part-sales invoice: Part Sales → invoice → reverse.)
- **API:** `POST /api/invoices/reverse-invoice` body `{id}` → **200** (WO reverts "Invoiced" → "Complete", Create Invoice reappears).
- **Preconditions:** WO-invoice reverse is gated by **Work Orders: Delete** (SM has WO Delete → reverse allowed even though `invoicingPaymentsDelete`=OFF). Foreman/Parts Manager without it → menu shows only "Issue Credit" and the endpoint returns **403 "Access denied."**
- **Confidence:** High (executed 200 allowed and 403 blocked, both observed).

### Issue credit
- **UI path:** WO detail → Finance tab → invoice three-dot menu → **Issue Credit** (present even for roles that lack Reverse).
- **Confidence:** Medium (menu item confirmed; flow not fully driven).

### Create a payment
- **UI path:** WO Finance (after invoicing) → **New Payment** → method (e.g. Cash) → amount → **Make Payment**. Customer Payments also on Customers → customer → Payments tab.
- **API:** `POST /api/customer-account/create-customer-payment` → **201** (returns payment id).
- **Preconditions:** an unpaid invoice; `invoicingPaymentsCreateAndEdit` + SFD. **Add Deposit** action on Finance is gated by Invoicing Create&Edit (absent for view-only).
- **Gotcha/Unblock:** `create-customer-payment` returns **HTTP 500 in some sessions** — process via the UI when the API 500s.
- **Confidence:** High (created 201 as SSA); 500 quirk noted.

### Reverse a payment
- **UI path:** Customers → customer → Payments tab → row delete/trash icon → confirmation ("reverse the payment for all invoices … record preserved for audit") → **Reverse**.
- **API:** `POST /api/customer-account/reverse-customer-payment` → **201** (payment removed from invoice; record kept for audit).
- **Preconditions:** per-payment delete icon is gated by **`invoicingPaymentsDelete`** (NOT Customer Management Delete).
- **Confidence:** High (executed 201).

### Remove a customer transaction (delete payment / void)
- **API:** `POST /api/invoices/remove-customer-transaction` → **403 "Access denied."** without `invoicingPaymentsDelete` (observed for Service Manager).
- **Preconditions:** `invoicingPaymentsDelete`.
- **Confidence:** High (403 gating observed).

### Send to Terminal
- **UI path:** WO Finance → **Send to Terminal** (appears on an **unpaid invoice**; gated by Invoicing Create&Edit).
- **Confidence:** Medium (gate confirmed; needs an existing unpaid invoice to surface it).

---

## CUSTOMERS / VENDORS

### Create / edit / delete a customer
- **UI path:** Top nav → Customers (`/customers`) → **New Customer** (create) → save; open customer → pencil (**Edit Customer** modal) → Save; Edit modal → **Delete** → "Are you sure you want to delete the company?" → confirm.
- **API:** `POST /api/customers/create` → **201** · `POST /api/customers/change` → **200** · `POST /api/customers/delete` (redirects to list; id absent after). List/read `GET /api/customers`.
- **Preconditions:** `customersView` (+ Create&Edit / Delete). New WO dialog can create customers even without `customersCreateAndEdit` (non-gated Add — FE gap).
- **Gotcha/Unblock:** Sales Rep has no customer access — `GET /api/customers` → **403**, `POST /api/customers` → **405** (no write route). Deleting a customer does **NOT** delete its payments (needs Invoicing Delete).
- **Confidence:** High (CRUD executed as Office/Tech).

### Customer AP/AR tabs + sensitive fields gating
- **UI path:** Customers → customer → Edit Customer modal (sensitive fields) / Payments & AR tabs.
- **Gotcha/Unblock:** **`seeApArData` (AP/AR) ON reveals the 7 sensitive customer fields** — Credit Terms, Credit Limit, Default Labor Rate, Default Shop Supplies, Min & Max, Taxes, PO is required; OFF hides all 7 (basic fields remain). Vendor sensitive fields (credit_term, credit_limit, tax_id) are served unmasked to Office via `GET /api/parts-catalogue/vendor/{id}`.
- **Confidence:** High (7-field toggle confirmed).

### Create a vendor
- See **PARTS → Vendors** (`POST /api/parts-catalogue/add-vendor`). Also `POST /api/vendors` exists but returned 404/405 for roles without vendor access. Staff/user creation: `POST /api/iam/create` → **201** (returns user_id).

---

## NOTES

### Create / edit / delete a note
- **UI path:** WO (or Customer) detail → **Notes** tab → add note; existing note **more_horiz** menu → **Edit note** / **Delete note** / Attach files.
- **API:** `POST /api/note/create` body `{type:'work_order', reference_id:<WO>, content}` → **201** · `POST /api/note/update` → **200** · `POST /api/note/delete` → **200**. List `GET /api/notes`.
- **Who can edit/delete whose note (per updated spec):** **WO View = create/edit ANY note; WO Delete = delete ANY note.** Confirmed: Admin edited a Tech-authored note (`note/update` 200). JSA could create/edit/delete its **own** note (all 200/201); editing others' notes was tested against an admin-authored note.
- **Gotcha/Unblock:** the Quasar rich-text editor resists automation; note create/update still succeed via the endpoint. Story-history opens a panel (not a simple dialog).
- **Confidence:** High (create/update/delete executed).

### View History Logs (WO history + line story)
- **Scope:** **View History Logs governs work-order-level history (the WO Audit Log / History) AND line-level (line story/history) — for WORK ORDERS ONLY. There is NO history log for Part Sales or Purchase Orders. (Confirmed with product owner.)** Do not assert any part-sales or PO history behavior.
- **UI path:** WO detail → History / Audit Log section (WO-level); WO line → line story/history panel (line-level).

---

## ROLES / STAFF / ADMIN

### List roles / read a role
- **UI path:** Settings sidebar → **Roles & Permissions** (`/administration/roles-permissions`).
- **API:** `GET /api/organizations/{org}/roles` (authoritative list) · `GET /api/roles` · `GET /api/roles/{id}`. Org id in CLAUDE.md. Role fields include `default`, `editable`, `deletable`, `usersCount`, `template_id`.
- **Gotcha:** 11 system roles (Admin, Office, Time Clock, Service Manager, Service Advisor, Foreman, Technician, Parts Manager, Parts Tech, Senior Service Advisor, Sales Representative), all `default=true`. Office & Time Clock are non-editable (lock + eye-only → `/{id}/summary`); **Admin is `editable=true`** (pencil present) but all toggles disabled with a "Full administrative access" banner.
- **CONFIRMED (product owner):** Non-editable system roles: ONLY **Office** and **Time Clock** (lock + eye-only, View Permissions only). All other system roles, **INCLUDING Administrator**, are editable (pencil + three-dot Edit). No system role is deletable.
- **CONFIRMED (product owner):** Actions column: standalone **Eye (View Permissions)** icon shows ONLY for **Office** and **Time Clock**; all other roles (Administrator, all other system roles, and any custom roles) have **no eye icon** in Actions — View Permissions is inside the **3-dot menu** (3-dot menu > View Permissions).
- **Confidence:** High.

### Create / edit / delete a custom role
- **UI path (create):** Roles list → **Create custom role** → "Choose a template" modal → pick a template → **Apply** (`/new?template=...`, prefilled) or **Skip** (blank `/new`) → set Role name* + permissions → **Create** ("Role created successfully." toast).
- **UI path (edit):** Roles list → row **pencil** → `/{id}/edit` → change → **Save** → "Confirm Permission Updates" dialog (added/removed lists) → confirm.
- **UI path (delete):** Roles list → row **three-dot** menu → **Delete** (only appears when usersCount=0) → confirm ("Role deleted successfully.").
- **API:** `POST /api/roles` / `PUT /api/roles/{id}` (create/update) · `DELETE /api/roles/{id}` (delete). Similar-role check: `POST /api/check-existing-roles`.
- **Preconditions/Gotchas:** Create is disabled until a Role name + ≥1 permission ("At least one permission is required"). Duplicate name → "Role name already exists in the Organization." Duplicate permission set → "Similar role already exists" confirm dialog. **A role with ≥1 assigned user cannot be deleted** — Delete item is hidden and the editor's Delete button is disabled ("This role is assigned to N user(s). Reassign them…"); reassign users to 0 first. No "Duplicate" action exists. CRUD cascade: checking Delete auto-checks Create&Edit + View; unchecking View clears all (incl. WO Lines C&E/Delete). WO Lines card has **no View column** (inherits WO View); Timesheets card shows only View + Create&Edit (no Delete).
- **CONFIRMED (product owner):** Edit Role > Reset to Template: resets the custom role's permissions to its template defaults; the Save button enables ONLY if the role differed from the template (if it already matches, Save stays disabled). Path: Settings > Roles and Permissions > pencil (edit) > Reset to Template > Save. (Confirmed with product owner.)
- **Confidence:** High (create/edit/delete executed with toasts).

### Assign a role to a staff member
- **UI path:** Settings → Staff → open staff → **Edit Staff Member** modal → Role select (grouped SYSTEM / CUSTOM; eye icon = View Permissions preview) → save.
- **CONFIRMED (product owner):** Edit Staff Member modal (Administration > Staff > open a staff member): an eye icon next to the Role dropdown opens a read-only Permission Summary for the selected role. (Confirmed with product owner.)
- **API:** `POST /api/staff/{id}/change` → **201**. Body: `{first_name,last_name,email,workplace_id,role_id}`.
- **Preconditions/Gotchas:** **Use the EXACT Tech `/change` staff_id `6fb22c1b-...`.** The staff-**list** id **`a7fd0a88-...` 404s on `/change`** — never use it there. Never match by substring/email (a past near-miss changed the wrong user). An invalid `role_id` returns **500** and does **not** persist (Tech stays on prior role).
- **Confidence:** High (executed 201; id distinction proven).

### Create staff / search staff
- **API (create):** `POST /api/iam/create` → **201** (`{message:"created", user_id}`). **Staff search:** `GET /api/staff?search=` **(verify — not evidenced; base `GET /api/staff` list is evidenced)**. Clocked staff `GET /api/staff/clocked`.
- **UI path (search):** Staff page search field ("Search Role" analog on Roles list filters live).
- **Confidence:** High for `iam/create`; (verify) for the search query param.

### Role change forces re-auth (409)
- **Gotcha:** Changing a user's role **immediately invalidates the held session** — the very next request returns **HTTP 409 "Session has expired."** (at +0ms). The new role applies on a **fresh login**; re-login and poll `GET /api/auth/me/fe-permissions` until it reflects the new set. This 409 is **expected**, not an error.
- **Confidence:** High (reproduced 26525).

---

## REPORTS / SCHEDULE / TIMESHEETS / SETTINGS

### Reports + aging reports gating
- **UI path:** Top nav → Reports (`/reports`) → left nav (A/R Aging Summary/Detail/Collection, A/P Aging Summary/Detail/Unpaid Invoices, Sales Tax, Timesheet Activities).
- **API:** e.g. `GET /api/reporting/account-payable/unpaid-invoices-report`. Reports open with no 4xx when `reportsPageAccess` is on.
- **Gotcha:** Per the updated spec **aging reports follow the Reports permission (all-or-nothing), not Manage AP/AR** — but staging still had 26482 aging gated by AP/AR when last checked (spec not fully implemented). Office (with Reports) loaded both A/R and A/P aging with no block.
- **Confidence:** High (reports load confirmed); spec-vs-staging gap noted.

### Schedule / calendar
- **UI path:** Top nav → Schedule (`/schedule`) → full calendar (shows ALL users' appointments).
- **API:** `GET /api/calendar?date=...&end_date=...` (the schedule data endpoint).
- **Preconditions:** `scheduleView`; create/edit needs `scheduleCreateAndEdit`.
- **Gotcha/Unblock:** create/delete an appointment is a **click-to-create/drag interaction on the grid with no persistent button** — the harness could not reliably drive it; needs manual click on a day/resource cell.
- **Confidence:** Medium (view confirmed; create/delete not driven).

#### Schedule module (redesigned, technician-row grid) — SV-9519 / SV-9500 (proven 2026-08-27/28)
- **Grid:** `/schedule` → `schedule_page`; technician rows carry `data-staff-id`; time columns across the top (Day/Week/Month). Sidebar = `schedule_sidebar` with `input_sidebar_search` + `sidebar_work_order_card` (each card shows `<actual>h / <estimate>h Est.`).
- **Schedule an EXISTING WO:** drag a `sidebar_work_order_card` onto a technician's time cell → `POST /api/schedule/shifts` `{workOrderId, lineIds:[..], staffId, departmentId, startDate:"YYYY-MM-DD", startTime:"HH:MM", spreadMode:"single", totalMinutes, perDayMinutes}` → 201 `{data:{shifts:[{id,staffId,startsAt,endsAt,durationMinutes,...}]}}`. `totalMinutes` = **remaining estimate = line estimate − clocked actual** (computed client-side).
- **Create a WO FROM a slot (SV-9519):** click a tech's time cell → menu `menu_schedule_new_work_order` → dialog (`select_customer_select`, `select_company_vehicle_select`, `checkbox_is_vehicle_here`, `button_save_work_order`). The create payload carries the slot context — `POST /api/work-orders/create {..., scheduled_start, assigned_staff_id}` → the shift is created atomically and appears on that tech's row (verify via `GET /api/schedule/board?from=..&to=..` → `board.shifts[].staffId` == the row's `data-staff-id`).
- **Schedule board data:** `GET /api/schedule/board?from=<ISO>&to=<ISO>` → `{data:{board:{shifts,events,series,capacity,workingWindows}}}`; each shift has `staffId,startsAt,endsAt,durationMinutes,workOrder{number,...}`. (Older calendar `/api/calendar` is the legacy view.)

#### Schedule: events, business hours and the Day-view window (proven 2026-10-02, SV-8552)
- **Day-view window (business-hours build):** the day opens on the shop's saved hours for that date,
  stretched to fill the timeline. Exact, and it held on every day measured:
  `pxPerHour = floor((timelineWidth - 4) / windowHours)` and
  `scrollLeft = round(openHour * pxPerHour) - 4`. The 4 px is a deliberate lead-in; any remainder
  shows as a few minutes past closing at the right edge (<= 8 px). Minimum hour width is **52 px/h**;
  when the window will not fit at that width the view falls back to the old behaviour (and on **today**
  opens ~30 min before now). Closed days and locations with no saved hours use the same 52 px/h 24-hour grid.
- **Measure it reliably:** fit the hour labels' x against their hour value by least squares (residual
  ~0.4 px) rather than taking a median gap — a rounded integer px/hour drifts ~11 min over a 13-hour window.
- **Create an event:** click a technician cell -> `schedule_cell_menu` -> `menu_schedule_create_event` ->
  `dialog_schedule_event_form` (`input_event_title`, `checkbox_event_all_day`, `input_event_start_date`,
  `select_event_start_time`, `input_event_end_date`, `select_event_end_time`, `button_event_color`,
  `input_event_note`, `button_event_confirm`). API: `POST /api/schedule/events`
  `{title,staffId,departmentId,startsAt,endsAt,color,note}` -> 201. Move = `PATCH /api/schedule/events/{id}`
  `{startsAt,endsAt,reassign,changeNote}` -> 200. Delete = `DELETE /api/schedule/events/{id}` -> 204.
  An **all-day** event is simply 00:00 -> 23:59 local (the Edit dialog shows "All day" ticked).
- **A multi-day work order can be booked TWO WAYS, and they render differently — test BOTH (proven 2026-10-03, SV-8552):**
  `spreadMode:'single'` = **one continuous block** spanning the dates (one shift, `seriesId:null`); `spreadMode:'series'` =
  **day by day**, one shift per working day sharing a `seriesId` (e.g. `totalMinutes:1440, perDayMinutes:480` → 3 days of 8 h).
  Any other value → 400 *"The spread mode must be single or series."* On sv8552 (`v26.40.2-b57d7c7`) the pinned job name
  (`schedule-block--pinned-text`) is on continuous blocks in **Day** view but on day-by-day pieces in **Week** view.
  Check the **first, middle and last day** of each (navigate with `button_mini_calendar_day_YYYY-MM-DD`), and Week view at a
  **narrow (~700 px)** window, where the week scrolls sideways.
- **Waking a sleeping QA branch:** open `https://sleep.qa.shopview.com/?app=sv<ticket>&api=sv<ticket>`, click **Wake Up**,
  and poll `index.html` for the app-version — usually seconds, can take **up to 5 minutes**.
- **Multi-day work-order shift:** `POST /api/schedule/shifts` with `totalMinutes` > one day
  (e.g. 1800) and `spreadMode:'single'` -> one shift spanning two dates. An empty POST names the
  required fields (`line_ids`, `start_date`, `spread_mode`).
- **Dragging a sidebar work order onto a lane WORKS in-harness** — mouse down, 3-4 small moves to clear the
  drag threshold, then ~24 steps with 55 ms pauses, pause, mouse up. **A drop that writes nothing is usually
  the product refusing it**, not a failed drag: a WO with no estimated hours gives the dialog *"Estimate
  required - ... Shifts are sized from the estimate"*. Pick a sidebar card that shows `Est.` hours.
- **Blocks:** `[data-test-id="schedule_event_block"]`, class `schedule-block` + `--event` / `--shift` /
  `--continues-before` / `--continues-after` / `--pinned-text`. The name is `.schedule-block__text`
  (`position: sticky`, `left: 8px`) and stays at the timeline edge while the bar is cut off — but it can
  never leave its own bar, so on a narrow Week-view bar it scrolls away once the bar is thinner than the label.
- **Business hours:** Administration -> Locations -> row's `button_edit_workplace` -> `toggle_business_hours`
  + `select_business_hours_{from,to}_{day}_{n}`. **Option text is prefixed with the check icon** — match
  `innerText.replace(/^check\s*/,'')`, not the bare time. Save = the **Save & Close** button ->
  `POST /api/workplaces/change` (the whole workplace object). Read what the schedule actually uses from
  `GET /api/schedule/board?from=&to=` -> `board.workingWindows[]` where `staffId === null`:
  `hoursSource` is `business` when hours are saved and `default` (7:00-19:00) when they are not.
- **Switching location must go through the UI.** `POST /api/iam/change-location` moves the server session
  (the board API returns the new location) but the SPA keeps rendering the old one. Use the profile menu ->
  **Change Location** -> the current location row -> pick from the list that opens (two clicks, not one).
- **Other controls:** `schedule_filter_display_menu` holds `toggle_schedule_department_<id>` (focus + Space),
  `toggle_schedule_my_shifts`, `toggle_schedule_show_vin`; `button_schedule_{today,prev,next}`;
  `text_schedule_range`; `schedule_view_toggle` (Day/Week/Month, leaf text); mini calendar
  `button_mini_calendar_day_YYYY-MM-DD`; department collapse = `.fc-datagrid-expander`; the names/timeline
  divider = `.fc-resource-timeline-divider`.

#### Labor line: estimated vs ACTUAL hours + clocking (SV-9500, proven 2026-08-28)
- **Estimate** = line `time_estimate` (stored in **MINUTES**; 60 = 1.0h). **Actual** = the technician's **clocked** time (start/stop), surfaced as the line's real clocked hours (the Schedule + sidebar use this, NOT the raw `total_labour_time` field which can be inflated by a container-vs-server timezone gap on an open punch).
- **New Line dialog** (`dialog_line`; a 0-line WO auto-opens it): `select_line_canned_line` ("What are you doing" — pick a canned line to auto-fill labour type/rate), `input_line_description`, `select_line_roster_add_technician` (Add Technician to roster — must have a workplace tech), `input_time_estimate` (Estimated time, hours), `input_tech_time` (Tech time, hours), `button_save_close` / `button_save_add_line`. Create-from-canned = `POST /api/work-orders/{wo}/lines/create-from-canned-line` → 201.
- **Read line:** `GET /api/work-orders/lines/{wo}` → line objects with `line_id, time_estimate(min), tech_time, tech_times{}, total_labour_time, assigned_techs, labour_type_id, ...`.
- **Edit line / set estimate:** `POST /api/work-orders/lines/change` — send the line object with `time_estimate` (minutes) changed (+ `line_id, work_order_id, description, line_name, labour_type_id, assigned_techs, tech_assigned_id, is_diagnosis, is_warranty, is_authorized_to_repair, is_parts_required_are_authorized`). Also `PUT /api/work-orders/lines/{line_id}/technicians {staffIds:[..]}` assigns techs.
- **Clock ACTUAL time (start/stop):** line button `button_clock_toggle_task_{lineId}`. START → `POST /api/work-orders/tasks/create {staff_id,line_id,work_order_id}` (201, returns task) + `POST /api/technician-tasks/check-in {task_id,line_id,work_order_id,refresh_lines:true}` (201, returns check-in record id). STOP → opens the **"Stop working on …"** dialog (tech story prefilled, "Line Completed?" toggle, departments) → click **Clock Out** → `POST /api/technician-tasks/check-out {task_id:<check-in record id>, tech_story, complete_line:false, work_order_id}` (201). Open punch state: `GET /api/technician-tasks/my-current-task`.
- **Add ~1.5h actual without waiting:** clock a little real time, then LOWER the line estimate below the clocked actual via `lines/change` (deterministic). (Punch-time edit endpoints `technician-tasks/change` / `work-orders/tasks/change` exist but returned 500 on the payloads tried — not needed for the repro.)
- **THE SV-9500 BUG (unfixed):** when a line's clocked **actual ≥ estimate**, remaining ≤ 0, and dragging the WO onto the Schedule is **blocked client-side** (NO `POST /api/schedule/shifts`) with the toaster **"Nothing left to schedule — there's no estimated time left to book."** Reproduced live on production 2026-08-28 (WO with Actual 0.2h / Estimate 0.1h). Fix (SV-9497) should allow scheduling when remaining is 0/negative.

### Timesheets
- **Production Time Clock recipes (2026-10-26, SV-10942):** header `clock_in_button` → Clock In window (`section_departments`,
  rows `department_name`) → `POST /api/technician-tasks/department-clock-in {department_id}`; while clocked in the same button
  opens "Stop working on <dept>" (`input_tech_story`, `checkbox_select_task` to switch → `button_start_next_task` "Start",
  `button_clock_out`) → `department-clock-out {task_id, description}`; a WO-line clock stops via `POST /api/technician-tasks/check-out
  {task_id, tech_story, complete_line}`. Read a user's day: `GET /api/reporting/individual-punch-clock/today?range=today` (own) or
  `/api/reporting/punch-clock-activities/today?range=today&pagination[...]` (admin, **location-scoped** — switch location to read
  another location). Timesheet Activities **New** (`button_new_timesheet`): `select_timesheet_staff`, `select_timesheet_department`,
  inputs `input_timesheet_start_date`/`_end_date` take **"Oct 26, 2026 09:00 AM"**; overlapping entries open `card_dialog_overwrite_confirmation`
  ("N entries will be permanently deleted", `button_cancel_overwrite_confirmation`). Own active row = **Stop** (`button_stop_timesheet`),
  someone else's = **Clock Out** (`button_clock_out_timesheet`); both sit right of the 1440 viewport.
- **UI path:** Reports → **Timesheet Activities** (`/reports/punch-clock-activities`). Wage fields on Staff → Edit Staff Member (needs `settingsWages`). Department clock: `POST /api/technician-tasks/department-clock-in {department_id}` → 201 · `.../department-clock-out {task_id,description}` → 201.
- **Preconditions:** `timesheetsView` (+ reports) to see; Create&Edit to edit. Timesheets card has no Delete column.
- **Gotcha:** virtualized report rows resist automation — edit dialog could not be opened in-harness.
- **Confidence:** Medium (view + department-clock endpoints confirmed).

### Settings sub-toggles
- **UI path:** Roles editor → **Settings** toggle reveals exactly **6** sub-toggles (App Settings, Service, Parts, Finance, Data Import, View/Manage Wages) — **no 7th "Integrations"** sub-toggle. Turning the last enabled sub OFF auto-sets the Settings parent OFF; OFF→ON preserves prior sub selections.
- **Sidebar mapping:** App Settings → Settings + Staff + Roles & Permissions + Locations + Departments + Taxes · Service → Labor Rates + Canned Lines + Asset Types + Inspection Templates · Parts → Pricing + Bin Locations + Categories · Finance → Payment Methods (no QuickBooks) · Data Import → Contacts/Assets/Vendors/Inventory/Invoices · Wages → staff wage fields. Org settings write: `POST /api/organizations/settings/change`.
- **Confidence:** High (toggle counts + sidebar groups observed).

---

## HEADLESS-AUTOMATION TECHNIQUES

When the Quasar/Vue SPA resists normal clicks, escalate in this order (proven across runs):

1. **Selector click** (normal Playwright click).
2. **Fire the element's own click handler / `dispatchEvent`** (dispatch a synthetic `click`/`input`/`change` on the DOM node).
3. **Bounding-box coordinate click** (click the element's screen coordinates).
4. **JS set value + dispatch `input`/`change`** (for inputs the framework won't fill).
5. **Keyboard** entry.
6. **If truly undrivable, call the EXACT endpoint the button calls** — but **only after confirming the FE gate/dialog was reachable** — and disclose that you did so. **Never mark PASS on gate presence alone.**

**Known session quirks to expect and route around:**
- **`create-*` endpoints return HTTP 500 in some sessions:** `work-orders/create`, `work-orders/lines/create`, `customer-account/create-customer-payment`, `work-orders/approvals/create-approval-request`. Reuse existing records or create via the UI.
- **Existing-WO detail bounces to `/workorders`** on mount for all roles — create a fresh WO to land on detail.
- **`/parts/part-sales` route is flaky** (goto never reaches domcontentloaded; `page.evaluate` hangs) while admin/catalog/vendor routes load fine. Retry or hit `POST /api/part-sales` directly.
- Undrivable widgets seen: the Quasar rich-text editor, the inline parts grid, confirmation buttons, custom Customer/Asset dropdowns, virtualized report rows, calendar day/resource cells.
- **Enforcement reality:** the backend enforces only **resource-level View/Edit**. Granular perms (Delete, WO sub-perms, cross-toggles, view_mode) are **FE-only display gates** — expected-denial cases must be verified in the **UI** (endpoint often returns 400 validation, not 403); backend-enforcement cases hit the endpoint and check **403 vs 200/201**.

## FEES & DISCOUNTS (qb env, proven 2026-07-08)

### Env / navigation (qb.qa.shopview.com, API sv7387api.qa.shopview.com)
- **In-SPA navigation that works:** land on any working page, then `page.evaluate(() => { history.pushState({}, '', '/customers/{id}/default-adjustments'); dispatchEvent(new PopStateEvent('popstate')); })` — vue-router follows popstate. Customer detail route is **`/customers/{id}`** (NOT `/customers/view/{id}`); tabs append `/work-orders`, `/default-adjustments`, etc. `/workorders/{id}/lines` deep-links fine on qb (no bounce).
- **A 0-line WO auto-opens the persistent New Line dialog** — close it via its `i:text("close")` X icon (Escape does NOT close Quasar persistent dialogs; click Cancel/X) before touching tabs; or JS-click the tab: `document.querySelector('[data-test-id=link_finance_tab]').click()`.
- Admin templates page: Administration → **FINANCE → Fees & Discounts** → `/administration/adjustment-templates` (FE-gated `settingsFinance`). Customer defaults route FE-gated `customersCreateAndEdit`+`seeApArData`.

### Seed a testable WO end-to-end (proven)
1. `POST /api/customers/create {name}` → company_id (NOTE: API-created customers do NOT inherit auto-apply templates as defaults; UI-created do).
2. `POST /api/contacts/create {company_id, first_name}` → contact_id.
3. `POST /api/vehicles/create {company_id, customer_id:<contact_id>, unit}` (customer_id = CONTACT id).
4. WO via **UI** (raw `work-orders/create` 500s): customer page → Work Orders tab → wait `[data-test-id=button_new_work_order]` ENABLED (disabled while list loads / when customer has no asset) → asset q-select = 2nd `.q-select` in dialog → Save. Payload it sends: `{company_id, customer_id:<contact>, vehicle_id, type:'service', is_vehicle_here:true,…}`.
5. Labor line with KNOWN price: New Line → first `.q-select` → pick canned line **"(L) CVIP - Light Duty Truck - Wheels On"** (fixed **$265.00**) → Save & Close (`POST work-orders/{id}/lines/create-from-canned-line` 201). Shop supplies auto-adds 10.5% ($27.83 on $265).
6. Cleanup: `work-orders/delete {work_order_id}` → `vehicles/delete {vehicle_id, company_id}` → `contacts/delete {customer_id:<contactId>, company_id}` → `customers/delete {company_id}` (contacts+vehicles must go first: "Company with a customer cannot be deleted").

### Adjustments API (full contract, proven)
- Templates: `GET/POST /api/adjustment-templates`; `POST /api/adjustment-templates/{id}/change`; `DELETE .../{id}`; `GET .../{id}/delete-precondition` → `{affectedCustomerCount}`. Fields `{name,kind:fee|discount|processing_fee, calculationType:flat|pct_labor|pct_parts|pct_subtotal|pct_grand_total, defaultAmount, defaultMaxCap, autoApply, taxable, description}`.
- WO: `POST /api/work-orders/adjustments/add` `{workOrderId,kind,name,calculationType,amount,maxCap,scope:whole_wo|labor_line|part_line,targetId,taxable,templateId,description}`; `/change` accepts ONLY `{adjustmentId,name,amount,maxCap,taxable}` (kind/calc immutable); `/remove {adjustmentId}` → 204. Processing fee: manual add → 400 "cannot be added manually"; change → 409.
- Reads: whole-WO adjustments + `adjustmentsSummary{...,excessCreditAmount}` in `work-orders/view/{id}`; **line-level adjustments live under each line** in `work-orders/lines/{woId}` `collection[].adjustments` (NOT in the WO view).
- Customer defaults: `GET/POST /api/customers/{companyId}/default-adjustments` (POST `{templateIds:[…]}`, array OK). Mapping guard: `GET /api/bookkeeping/adjustment-item-mapping-status`.
- Line status enum for billability tests: `authorization_required | authorization_declined | authorized | complete` (`work-orders/lines/change-status {line_id,status,workOrderId}`); declined → adjustments resolve $0, authorize → restore.

### Quasar dialog driving (F&D dialogs)
- Selects: click `.q-dialog .q-select` by INDEX (labels wrap the whole dialog — never click `label:has-text()`); options in `.q-menu .q-item`. Inputs: `input.q-field__native` by index (name first, amount second); template `input[name=adjustment_template_name]` maxlength=100; WO dialog name `input[name=adjustment_name]`.
- Toasts: poll `.q-notification` innerTexts for ~3s.
- Line-row ⋮ menu: hover then **mouse-click ~50px right of `[data-test-id^=button_line_expand_]`** (the button has no test-id; retry loop — flaky), menu = Request part | Add line note | Add Fee/Discount | Save as canned line | Story history | Audit log | Add inspection | Edit labor. Card entries: `[data-test-id^=button_adjustment_actions_{adjustmentId}]` → Edit | Remove.
- Estimate document renders INLINE on the WO **Finance** tab (`link_finance_tab`) — full doc text incl. Adjustments block readable from body innerText.

### qb env cautions (working fixes)
- **Shared env with active concurrent users** — they toggled autoApply and deleted ZZAUTOTEST templates mid-run. Fix: re-read state via API before every assertion; keep test data self-contained; re-verify baselines right before use.
- Tech quick-login on qb is **FLAKY**: 403 in recon/pass B but **200 in the same-day pass A** (which used it to prove whole-WO adjustment add is FE-only enforced while templates admin is BE-403). Retest `{key:'tech'}` at the start of each run before assuming it's blocked.
- `New Work Order` button stays disabled until the customer has ≥1 asset AND the tab list finished loading — poll `isDisabled()`.

---

## Keeping this current

**Standing practice — record ONLY success-proven knowledge (append-only).** After
**every** run, append the approach that actually **WORKED** — the proven navigation
path, action recipe, API endpoint, payload field, and the **concrete unblock that led
to success** ("do X to succeed") — to **this file** (and update `CLAUDE.md` /
`build/TESTING-RUNBOOK.md` if a *durable fact* changed — an id, a rule, a scope, or a
spec change that got implemented). **Do NOT record failed attempts or dead-ends as
recipes.** A "gotcha" belongs here **only** when framed as the working fix (the thing
that unblocked success), never as a log of what didn't work. **Promote a `(verify)`
item to confirmed only after you have actually succeeded with it** — until then it
stays `(verify)`. The goal is that nothing proven is ever lost or re-researched: for
anything already captured here, **reuse the recipe**; only spend effort investigating
**genuinely new** actions, then record the working path. Keep everything
**non-secret** — endpoints, routes, and non-secret ids only; cookies/tokens/keys/ports
never go in the repo.

## CUSTOM ROLES — Phase 2b functional-flow recipes (staging, proven 2026-07-09)

- **Reach a WO detail in headless (bounce fix):** direct-mount `/workorders/{id}/lines` bounces/hangs.
  Land on `/workorders` (list), then in-SPA nav: `page.evaluate(()=>{history.pushState({},'',
  '/workorders/{id}/lines'); dispatchEvent(new PopStateEvent('popstate'))})` → detail loads (no bounce).
  Close the auto New-Line dialog via `.q-dialog i:text("close")`. Finance tab: `[data-test-id=link_finance_tab]`.
- **WO tax (Financial Info card):** `POST /api/work-orders/{id}/tax {id:<taxId>}` sets the WO tax
  (Total recalcs); `POST .../{id}/tax {}` (empty) = the X reset → reverts to default customer/location tax.
- **Taxes CRUD:** `GET /api/taxes` (collection; rates[]); `POST /api/taxes {name,isEnabledLabor,
  isEnabledParts,isEnabledShopSupplies,rates:[{name,percentage}]}` (201, multi-rate OK, sums rateTotal);
  update `POST /api/taxes/{id}` (same body); `DELETE /api/taxes/{id}` (204). **Toggling a tax's
  isEnabledParts / isEnabledShopSupplies directly controls parts / shop-supplies tax on the invoice**
  (proven on the estimate: parts on=$2.82/off=$0.00; shop-supplies on=GST$11.05/off=$10.00).
- **Estimate/invoice doc:** `POST /api/work-orders/invoices/estimate {work_order_id,type:'html',
  issue_date,due_date}` → HTML with tax breakdown. NOTE: it reflects the tax CONFIG + customer/location
  default; the per-WO `/tax` override shows in the Financial Info UI but the estimate used the default.
- **Split a WO:** `POST /api/work-orders/split {work_order_id, ids:[lineIds]}` → 201 `{data:{id:newWO}}`.
  Moves the picked lines to a new WO; history logs `work_order.split_to` (source) + `work_order.split_from`
  (new). WO history: `GET /api/work-orders/{id}/history` → `{data:[{eventType,eventName,...}]}`.
- **Part requests:** add `POST /api/work-orders/part/make-request {line,work_order,description,quantity,
  part_source_type:'inventory'|'vendor',part_number,sell_price,cost,part_category_id}` (201; category
  REQUIRED; categories `GET /api/inventory/categories` {value,label}). Edit `POST .../part/change-request
  {id, description|quantity|part_number|part_source_type}` (200; switching source vendor→inventory locks cost).
- **Edit a line / tech story:** `POST /api/work-orders/lines/change {line_id,work_order_id,tech_story,
  lineName,line_name,labour_type_id,total_labour_time,fixed_price}` (needs lineName). On an **invoiced WO
  the line has `editable=false`** (read-only). (This change endpoint 500s on some lines.)
- **Change customer on WO:** `POST /api/work-orders/change-customer {work_order_id,company_id,
  customer_id:<contactId>}` → the WO vehicle becomes associated with the new company (many-to-many; the
  vehicle must be unlinked `POST /api/vehicles/delete {vehicle_id,company_id}` before that company can be deleted).
- **Return validation:** `POST /api/work-orders/part/make-return-request {part_id,quantity,return_reason}`
  → negative/zero quantity rejected ("value should be >= 0.01").
- **PO item edit before receiving:** `POST /api/inventory/orders/change-item {order_id,item_id,
  part_number,quantity_ordered,price,category,description}` (200). Cost validation is FE-only (BE accepts negative).
- **Vendor CRUD:** `POST /api/parts-catalogue/add-vendor {name,email,tax_id,credit_term,credit_limit}`
  (201; tax_id + credit_term + credit_limit required); `POST .../remove-vendor {id}` (201). Vendor list caps
  at 100 — use `?search=` to find newly-added (Z-name) vendors.
- **Department clock (timesheet):** `POST /api/technician-tasks/department-clock-in {department_id}`
  → 201 `{technician_task_id}`; clock-out `POST .../department-clock-out {task_id,description}` → completes
  with no error (SV clock-out regression fixed). Departments: `GET /api/departments`.
- **IBS:** connect `POST /api/ibs/settings/credentials {clientId,clientSecret,baseUrl}` → isConfigured/
  isActive true (masked id); status `GET /api/ibs/settings`; disconnect `POST /api/ibs/settings/disconnect`.
  **IBS Multi-Tenancy (workplace IBS Location ID field + Remit-To card) requires a feature flag NOT enabled
  on staging** (org flag list: `GET /api/organization/feature-flags?organization_id={org}`).
- **Digital Inspections builder:** DigitalInspections flag ON. New Template makes **no API call on open**
  (deferred). Save Draft = `POST /api/inspection-templates` (create) + `PUT /api/inspection-templates/{id}/draft
  {name,description,isSignatureRequired,sections:[{id?,name,position,fields:[{type:'checkbox',label,position,
  isRequired,config:{labels:{na,fail,pass}}}]}]}`. Publish `POST .../{id}/publish` (blocks: "Template name is
  required" / "At least one section is required"). Delete only never-published (`DELETE`); published → `POST
  .../{id}/archive`. Reorder = re-PUT with new `position` values (persists). Editor reached via Settings sidebar
  → Inspection Templates → New Template (admin pages need sidebar nav, not direct URL).
- **Deposits (flag ON):** WO Finance → Add Deposit → "Create Deposit" modal (Deposit Date [defaults today],
  Payment Method [required], Deposit Amount, Reference Number, Memo; Submit Deposit / Cancel).
- **Issue Credit:** WO invoice ⋮ → Issue Credit → parts-only picker ("Parts to return"; labor not selectable;
  Outcome = Store Credit / Refund). **create-customer-payment 500s in some sessions** (blocks payment/credit submit).
- **Bin count link:** Settings → Bin Locations (`/administration/bins`) → click a row's Inventory-parts count
  → `/parts/inventory?binLocation={bin}` (filtered).
- **qb (SV-7387) env SLEEP/WAKE:** the env auto-sleeps (API + `/api/quick-login` 302 →
  `sleep.qa.shopview.com`). Wake it yourself: `POST https://fz4hhptxi8.execute-api.ca-central-1.amazonaws.com/default/toggleQaEnv`
  body `{"action":"wake","env":"sv7387"}` (lambda answers "sv7387 is waking up."), then poll the API ROOT `https://sv7387api.qa.shopview.com/`
  until 200 (~60s; it passes 503 while booting). Root `/` returning 200 `{"data":[]}` = awake.
- **qb "sustained 500 incident" ROOT CAUSE = poisoned shared PHPSESSID (batch-6 proven):** when every `/api/*`
  request 500s with a requestId but the API root is 200, the backend is fine — the SESSION is corrupt. Fix:
  re-run `POST /api/quick-login {key:'admin'}` **WITHOUT sending the old PHPSESSID** (keep sv_sso_session +
  cf_clearance) → 200 + fresh PHPSESSID → everything 200 again. Diagnostic ladder: no cookies → 401; sso+cf only
  → 409; poisoned PHPSESSID → 500 on everything. **Avoid `POST /api/iam/change-location`** (prime suspect
  trigger in batch-5 AND batch-6; admin default_workplace is already Lethbridge = the QB location).
- **Invoice a WO (qb):** WO must be status `complete` AND have ≥1 completed line. Walk statuses with
  `POST /api/work-orders/change-status {id:<woId>,status:'approved'|'in_progress'|'ready_for_review'|'complete'}`
  (key is `id`, NOT work_order_id), then `POST /api/invoices/create {work_order_id,issue_date,due_date}` → 201
  `{invoice_id,customer_account_id,remaining_balance,…}`; WO becomes `Invoiced`; QB export fires automatically
  (failures land in `GET /api/bookkeeping/unexported-items`; clear own junk with `POST …/unexported-items/{id}/mark-done`).
  Undo with `POST /api/invoices/reverse-invoice {invoice_id}`.
- **WO line creation is BROKEN on qb (2026-07-09/10):** `POST /api/work-orders/lines/create` AND
  `POST /api/work-orders/{id}/lines/create-from-canned-line` 500 on every WO/payload (labour_type/fixed_price
  variants too; `fixed_price:0` and valid payloads alike). Blocks building fresh invoiceable WOs — reuse existing
  complete WOs (e.g. S-15895/S-15894, 1 completed line each) with add→observe→restore deltas.
- **Over-discount floor observables (API):** `work_order.adjustmentsSummary.excessCreditAmount` carries the
  floored-off excess exactly (e.g. discount 1265 on sub 1214.81 → 50.19); `sub_total` floors to "0.00"; a
  NON-taxable over-discount leaves `tax.amountTotal` unchanged (customer still owes tax); a TAXABLE one zeroes it.
  The Add-dialog live preview shows the floor ("New work-order subtotal $0.00 / Tax is recalculated on save")
  but there is NO warn/confirm on save (FDBUG-15).
- **WO Add Fee/Discount dialog (UI automation):** toolbar `button:has(i:text("more_vert"))` → menu item
  "Add Fee/Discount". Dialog selects order: [0]=Apply From Template (readonly combobox — don't fill), [1]=Type
  (Fee/Discount), [2]=Calculation Type. Name = first `input:not([readonly]):not([type=number])`; Amount =
  `input[type=number]`. Submit label = "Add Fee"/"Add Discount".

## FEES & DISCOUNTS — fresh full-VIU pass learnings (qb env, proven 2026-07-10)

- **`POST /api/work-orders/create` now works via raw API on qb (201)** — the old "create-* 500" quirk
  cleared for WO create; **`lines/create` + `create-from-canned-line` still 500 on every payload**
  (a bare invalid payload 400s first at validation — a 400 does NOT mean the bug is fixed; test with
  a VALID `fixed_price` payload). Existing Complete WOs stay the fallback (add→observe→remove→restore).
- **Complete WOs are terminal:** `work-orders/delete` → 400 "Completed work order cannot be deleted"
  AND `change-status` → 400 "Complete work order cannot change its status again" — there is NO
  uncomplete path on qb. Never walk a throwaway WO to Complete; leave it in estimate so it stays deletable.
  Part requests are also locked ("Part requests can`t be modified on completed line") and a line with
  staged parts refuses status changes ("Can`t change status while there are staged parts").
- **`reverse-invoice` payload key is `{id:<invoiceId>}`** (`{invoice_id}` → 400 missing-parameter).
- **Read a WO's customer credit:** `invoices/create` response carries `customer_account_id`; then
  `GET /api/customer-account/list-unpaid-transaction?account_id={customer_account_id}` (param IS
  `account_id`) → `response.unpaid_transactions_count` + `groupByDueDateData.current`. An invoiced
  over-discount shows up as count+2 (invoice + credit) and the credit amount lands negative in
  `current` (proven: excess 117.24 → current −11.63→−119.73 with a 9.14 invoice).
- **QB mapping read/restore:** `GET /api/bookkeeping/integration` returns every settings option with
  its `selected` value (snapshot this BEFORE any settings write; Fee item = key `feeItemId`, Discount
  = `discountItemId`). Writes go `PUT /api/bookkeeping/settings {settings:{...}}` (flat body → 400
  "settings missing"). **Unmapping is NOT possible via API** — `{settings:{feeItemId:null}}` → 500 and
  the mapping stays untouched; the FD-QB-004..008 guard cycle needs a dev/QB-side unmap.
- **Estimate HTML full-text:** the shared `api()` helper truncates non-JSON bodies to 500 chars — for
  `POST /api/work-orders/invoices/estimate` use a direct `fetch` and read `res.text()` (strip tags for
  assertions). The doc's bottom block reads `Subtotal $X / GST (5%) $Y / Total $Z` and 2026-07-10
  matched the API view exactly (adjustments INCLUDED — FDBUG-1 not reproduced, 3rd clean pass).
- **WO shop supplies:** `POST /api/work-orders/change-shop-supplies-charge {work_order_id,
  shop_supplies_charge}` (201) — computes on LABOR, so a parts-only WO stays $0 (can't surface the
  Shop Supplies doc section there).
- **Contacts have NO list endpoint** (`GET /api/contacts*` 404s; the SPA contacts tab makes no list
  call) — `contacts/create` returns `{data:{contact_id}}`: **SAVE that id at creation** or the company
  becomes undeletable ("Company with a customer cannot be deleted").
- **Part sales:** `POST /api/part-sales {company_id}` → 200 `{data:[{id}]}` (ARRAY). Story-11 check
  2026-07-10: the part-sale page still has NO Fees & Discounts column; `adjustments/add` against a
  part-sale id → 400 needs-target (no part-sale adjustment surface). Delete route: `DELETE
  /api/part-sales/{id}` answered 404 yet the sale vanished from the list right after (verify).
- **Template builder (fresh 2026-07-10):** dialog title is now "New Fee / Discount" (matches spec);
  Type options still only Fee|Discount (Story 8 UI missing); 4 calc methods (no legacy % Labor+Parts).
- **Role drift on shared envs is real:** the qb Technician role gained `workOrdersCreateAndEdit` +
  `workOrdersDelete` between 2026-07-09 and -10 (8 perms vs the matrix's 6) — re-read
  `GET /api/auth/me/fe-permissions` at run start and re-derive any per-role matrix before reuse.
- **NEW FDBUG-16 (probe carefully):** `adjustments/add` with an EMPTY name now 201s at the API (was
  400); the UI dialog still blocks with an inline Name-required error — FE-only guard.

## PROVEN: UI-driven WO seeding for reference states (staging, 2026-07-15)
Confirmed end-to-end via boot2+Chromium bridge as Admin (create endpoints are NOT simple REST —
this is the working UI recipe):
1. **Create WO:** navigate `/workorders` → click **New** → in "New Work Order" dialog pick a Customer
   (q-select, first `.q-menu .q-item`) → pick an Asset → click **Save** → a **Confirmation** dialog
   ("customer over credit limit") appears → click **Create** (red). WO id then in URL `/workorders/<id>/lines`.
2. **Add an UNAPPROVED line + part requests:** click **New Line** → in "New Line" modal open the
   "What Are You Doing?" q-select (catalog lookup — NO free text; pick an existing service, e.g.
   "Replace - Brake pot" which carries 2 parts) → LEAVE **"Line Approved" UNCHECKED** → **Save & Close**.
   Result: WO has linesCount=1, statusRequested=2 (2 part-request rows) → **Approve/Decline** shows on
   the WO detail; the **Parts tab** shows editable **Vendor dropdown (Assign Vendor)**, **Part Number
   field (Fix Part #)**, **Core Charge column**. ("Save & Add Part" instead adds a specific part request.)
3. **Delete WO (cleanup):** WO Delete is UI-only (DELETE/POST API 404). On the WO detail open the top
   "⋮" menu → **Delete Work Order** → confirm. Verified removes the WO.
Still needs deeper seeding (build on the above): pick cored part P550848 onto a line (Core OK/Not-OK);
create a PO + delivery via `/parts` (Order Parts/Pick/Receive/Bulk Receive); an invoice in void state
(Invoicing reverse). Tag throwaway data ZZAUTOTEST; clean up after.

## N. REPORT SUITE QA BRANCH sv8582 — reporting API + report-UI recipes (proven 2026-08-03)

> Two sections used the name §N. The other one is now **§N-2** (Report Suite QA branch `sv8582`: the ONE-LOGIN session recipe (proven 2026-08-04)). An older note saying "§N" may mean either.
First live Report Suite environment. Everything below was observed working; reuse it, do not
re-discover (Rule 27). Secrets stay in `/tmp` — helpers read them at runtime.

### Env + auth
- App `https://sv8582.qa.shopview.com` · API **`https://sv8582api.qa.shopview.com`** (no dot before
  "api", same convention as `sv7301api`). Org = the shared **`d55bc308-e61a-438d-b5f1-c7a73c89d49f`**.
- `POST /api/quick-login {"key":"admin"}` → **200** + a fresh `PHPSESSID`; cookies
  (`sv_sso_session` 64-hex, `PHPSESSID` 32-hex, `cf_clearance`) on `.qa.shopview.com`, `Max-Age=86400`.
- **Run node with `NODE_USE_ENV_PROXY=1`** or plain `fetch` bypasses the egress proxy.
- Helpers: `build/report-suite/viu-2026-08-03/tools/qa8582.mjs` (`login()`/`api()`) and
  `boot8582.mjs` (`boot()` = the boot2 hydration pattern retargeted; also logs every `/api` call the
  SPA makes, which is how these endpoints were found).
- **Build marker:** `curl -s https://sv8582.qa.shopview.com/ | grep app-version` →
  `<meta name="app-version" content="v3.4.1-0ed4433">`. Use it for Rule-49 re-check queues.

### Report routes (all six, live)
`/reports` **redirects to** `/reports/punch-clock-activities` — there is no neutral reports index.
`/reports/sales-by-customer` · `/reports/sales-by-representative` · `/reports/parts-velocity` ·
`/reports/technician-utilization` · `/reports/work-in-progress` · `/reports/inventory-value`.
Nav group headings: LABOR · PERFORMANCE (WIP, TU, SBR) · PARTS (PV, IV) · **SALES (SBC)** ·
FINANCE · ACCOUNTS RECEIVABLE · ACCOUNTS PAYABLE · ACCOUNTING · COMMUNICATIONS.

### Report DATA endpoints
`GET /api/reporting/reports/<slug>?<filters>&pagination[page]=&pagination[rowsPerPage]=&pagination[sortBy]=&pagination[descending]=`
- SBC/SBR/PV/IV are **paginated**; **TU and WIP are NOT**.
- Date scope: most take `range=custom&start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`;
  **WIP takes `from`/`to` as ISO datetimes** (`from=2026-01-01T00:00:00.000Z&to=…`). A span beyond the
  server limit returns **400**.
- Multi-location scope: `&locations=<uuid>,<uuid>` (comma-separated, URL-encoded).
- Extra per report: SBC `productType=all`; SBR `productType`+`invoiceStatus=all`; PV `type=both`.
- Payload: `{data:{collection:[…], pagination:{…}, totals:{…}}}` — **PV returns NO `totals`**;
  IV also returns `as_of_date`.

### Report EXPORT endpoints (this is the part worth never re-deriving)
`GET /api/reporting/reports/<slug>/export?format=csv|pdf&<the same filters>` plus:
- `&variant=summary|expanded` — **required** for SBC, SBR, TU (else `400 "Invalid export variant.
  Allowed values: summary, expanded."`).
- `&tab=ApprovedNotStarted|ApprovedPartiallyCompleted|Completed|Estimates` — **required for WIP**
  (else `400 "Invalid tab \"\"."`).
- `&columns=<comma-separated keys>` — **required for WIP** (else `400 "At least one column is
  required."`); optional elsewhere, and **omitting it exports every column**.
  **Valid WIP keys:** `wo_number, status, customer, asset, vin, location, advisor, days_open,
  last_activity, labor_earned, labor_remaining, parts_earned, parts_remaining, earned, remaining,
  total`. **`invoiced_hours` is NOT accepted** even though the UI offers an Inv. Hrs column.
- Bad `format` → `400 "Invalid export format. Allowed values: csv, pdf."`
- **Over-size guard:** `400 "This report is too large to export. Narrow the date range or filters,
  then try again."` — narrow with `&search=<term>` or a single location to get a file.
- CSV shape: line 1 `"Locations: <name>"` (or `"Locations: All locations"`); IV puts
  `"As of: YYYY-MM-DD"` **above** it. Then the header row, the data rows, and a final `Totals,…` row.
- **The per-row `Location` column appears only when scope spans >1 location**, in the screen's slot —
  except TU, which puts it FIRST in the export and second on screen.
- **WIP export headers rename two columns:** screen `Asset`/`Location` → file **`Unit`/`Branch`**.

### Report UI recipes (Quasar)
- The **export menu** is the `more_horiz` icon button (`aria-label="Export report"`); the **column
  selector** is the `width_normal` icon button next to it (tooltip + aria `Column Selection`).
- The **date-range control** is **`span.date-range-label`** (NOT a `.q-btn` — a `.q-btn` text search
  fails). Click it by coordinate; the popup holds an inline calendar plus presets
  **Last 12 Months · This Year · Last Year · This Quarter · Last Quarter · This Month · Last Month ·
  This Week · Last Week**, a `Range: N days` readout and an **Apply** button. There is **no "Custom"
  or "Today"/"Yesterday"** preset.
- Filter dropdowns are `.q-select` in toolbar order; the **Location** filter is always last and offers
  `All locations` + `Clear all` + one row per accessible workplace.
- **The report grids are VIRTUALISED** — `tbody tr` returns a spacer, so per-cell reads fail. The
  `thead` and the `Totals` row read fine. To read data cells, scroll-and-read or use the data API.
- **Empty export:** the FE short-circuits and shows a toast `Empty export` /
  `Export didn't yield any results` / `Close`, and calls no endpoint.

### Report permission testing (the ONE-permission model, proven both ways)
- The **entire** FE-permission catalogue (`GET /api/fe-permissions`) holds exactly **one** report
  atom: **`reportsPageAccess`**. No per-report atom exists.
- Roles holding it on this org: Admin, Service Manager, Office User, **Sales Representative** (only 8
  atoms — the ideal minimal positive subject), Parts Manager. Without it: Parts Technician, Senior
  Service Advisor, Time Clock User, Technician, Service Advisor, **Foreman** (good negative subject).
- **Impersonate:** `POST /api/switch-user {user_id}` where `user_id` is the staff record's **`id`**
  (not `staff_id`). **`GET /api/staff?limit=300` returns `role_label`, `role_id`, `staff_id`, `id`,
  `is_active`.** **switch-user 403s on inactive users** — filter `is_active === true` **and**
  `confirmed_invitation_on`. Confirm who you are with `GET /api/auth/me/fe-permissions` →
  `template_slug`; `administrator` means the switch did not take.
- **Seed a minimal-permission subject** (Rule 14): `POST /api/staff/{staff_id}/change
  {first_name,last_name,email,role_id,workplace_id,job_title,salary_type,salary,billable,clockable}`
  → **201**. Note `POST /api/organizations/{org}/roles` is **GET-only (405)** on this build, so
  **reassign an existing minimal role instead of creating one**. Always restore and verify.
- **Seed a single-location user** (for the Location-filter question): assign one `workplace_id`; then
  `GET /api/staff/my-workplaces` as them returns exactly one. **Caution:** re-hydrating the same
  browser profile keeps the previous user's persisted **column selection** in localStorage, which can
  fake a Location column — use a fresh profile, and note that `localStorage.clear()` alone breaks SPA
  hydration (the SPA needs the full `user` payload, not just `fe_permissions_wrapper`).

### §N addendum — WIP + Inventory Value recipes (proven 2026-08-04, build v3.4.1-0ed4433)
Everything here was observed working. Reuse it; do not re-derive it (Rule 27).

**READ A PDF EXPORT'S CONTENTS.** `pdftotext -layout <file>.pdf -` works — **poppler-utils 24.02.0 is
already installed** at `/usr/bin/pdftotext`. Use `-layout` so the column order survives. Page count:
`pdfinfo <file>.pdf | grep ^Pages`. (`import pypdf` fails on this container with a
`pyo3_runtime.PanicException` out of `cryptography`; `pdfplumber` is not installed. Do not waste time
on either — `pdftotext` is the route.)

**TOGGLE A COLUMN IN THE Column Selection PANEL (the recipe that actually works).** Click
`[data-testid="button_column_selection"]` by coordinate, then click the **`.q-toggle` INSIDE** the
`.q-item` whose exact `innerText` is the column name — clicking the `.q-item` centre does NOT toggle
it (that is why an earlier pass reported "no change"). Then `Escape` and **re-read `table thead th`**
to confirm: the rendered header row is the only reliable state, because the toggles' `aria-checked`
reads `false` on every item regardless of state. Working script:
`build/report-suite/viu-2026-08-03/batch-wip-iv/tools/probe_colselector.mjs <slug> <ColumnLabel>`.

**DATE-RANGE PRESET, applied.** Click `span.date-range-label`, click the leaf element whose text is
the preset (e.g. `Last 12 Months`), then click the popup's **`Apply`** button, then wait ~9 s. Without
the Apply click the range does not take. The default range leaves 3 of the 4 WIP tabs empty, so widen
first or you will observe an empty report.

**WIP data payload.** `GET /api/reporting/reports/work-in-progress?from=<ISO>&to=<ISO>&locations=…`
→ `{data:{collection:[…]}}` — a FLAT list, **no `totals` and no `summary`**, each row carrying
`tab` (`ApprovedPartiallyCompleted|ApprovedNotStarted|Completed|Estimates`). Row keys: `work_order_id,
number, status, customer, unit_number, vin, location, advisor, start_date, last_activity,
labor_earned, labor_remaining, parts_earned, parts_remaining, earned, remaining, total, quoted_hours,
worked_hours, tab`. **Money is INTEGER CENTS** (`15000` = $150.00). There is **no `days_open`** (the
browser derives it from `start_date`) and **no `invoiced_hours`** (Inv. Hrs = `quoted_hours −
worked_hours`, computed in the browser) — which is exactly why the export rejects
`columns=…,invoiced_hours` with `400 Invalid column`. **Span cap = 367 days**: 367 → 200, 368 → `400
{"error":"Date range cannot be over one year."}`. An unrecognised or omitted `locations` falls back to
the active workplace only.

**Inventory Value data payload.** `GET /api/reporting/reports/inventory-value?range=custom&
start_date=&end_date=&locations=…&search=&categories=<uuid>&pagination[…]` →
`{data:{collection:[…], pagination:{rowsNumber}, totals:{qty,total_cost,total_sell,margin,margin_pct},
as_of_date}}`. Row keys: `key, workplace_id, location, part_number, description, category, vendor,
qty, unit_cost, unit_sell, total_cost, total_sell, margin, margin_pct`. **Money is INTEGER CENTS**;
`margin_pct` carries **2 decimals** (the screen renders 1 dp truncating, the exports render 1 dp
rounding — the same row can read `56.0%` on screen and `56.1%` in the file). `totals` is computed
server-side over the FULL filtered set from UNROUNDED values, so a hand sum of displayed cents can
differ by a few cents (6 cents over 5,657 rows) — that is correct.
- **Category filter param is `categories=<uuid>`** (comma-separated for several). The option list is
  `GET /api/inventory/categories?limit=500` → `{data:{collection:[{value,label}]}}` — **`value` is the
  id, not `id`**. Passing a category NAME returns 400; `category` / `category_ids` / `categoryIds` are
  silently ignored. `GET /api/vendors` is **404** on this build — the vendor param was not established;
  drive the Vendor filter through the UI dropdown.
- **The IV export IGNORES `columns=` entirely** — it always emits every column, and a nonsense column
  name is silently accepted. It DOES honour `pagination[sortBy]`/`[descending]`.
- **The IV PDF export TIMES OUT at ~30 s.** `format=pdf` 500s (`"…please try again a bit later
  later."`) on any scope big enough to take >~31 s to render — 200 at 1–578 rows, 500 at 538–9,275
  rows, **non-deterministic at the boundary** (578 rows passed at 25.4 s and failed at 32.2 s). The
  CSV of the identical scope returns in 0.8–2.2 s. Narrow with `&search=<term>` or one location to get
  a PDF. Bisector: `batch-wip-iv/tools/iv_pdf_boundary.mjs`.

**EXPORT FILE NAMES** come back in `Content-Disposition`: `wip-2-report.csv|pdf` and
`inventory-value-report.csv|pdf`. **CSV metadata lines:** WIP line 1 = `"Locations: …"`; IV line 1 =
`"As of: YYYY-MM-DD"` then line 2 = `"Locations: …"`. `"Locations: All locations"` when every
accessible location is selected. **WIP export renames two headers:** screen `Asset`/`Location` → file
`Unit`/`Branch` (confirmed in the extracted PDF text as well as the CSV).

**WORK-ORDER STATUS ENUM.** `GET /api/work-orders/statuses` → `{data:{collection:[{value,label}]}}` =
`estimate/Estimate · approved/Approved · in_progress/`**`In progress`**` · ready_for_review/Review ·
complete/Complete · invoiced/Invoiced · paid/Paid`. **There is no `declined` status.** Note the
lower-case "p" in the In-progress label.

**CREATE / DELETE a work order — the gotcha that leaves strays.**
`POST /api/work-orders/create {company_id, vehicle_id, workplace_id, start_date, is_vehicle_here:true}`
→ **201 `{data:{work_order_id:"…"}}`** — the id is `work_order_id`, **NOT `id`**. Reading `.id` returns
`undefined` and the cleanup `POST /api/work-orders/delete {work_order_id}` is silently skipped, leaving
a stray WO in the report. Always read `data.work_order_id ?? data.id`, then delete (201) and re-read
the report to confirm it is gone. On this build `GET /api/canned-lines` is **404**, so the
canned-line line-create recipe is unavailable; and driving a WO to In progress via
`POST /api/work-orders/change` was not achieved (`{id}` → `400 "Work Order ID is missing."`,
`{work_order_id}` → 500) — status transitions go through the UI wizard.

**CREATE an inventory part.** `POST /api/inventory/parts/create` requires
`catalog_part_id, category_id, quantity, cost, tags, bins` (learned by posting `{}` and reading the
validation errors). **`category_id` is mandatory, so a part with NO category cannot exist** — which is
why 0 of 5,657 Inventory Value rows show a "—" Category. `POST /api/inventory/parts` is 405 (GET only).
Check whether a part is a core charge with `GET /api/inventory/parts?search=<pn>` → `is_core` /
`core_charge` (a part merely NAMED "…-CORE" in a "CORE / FEE" category is **not** a core charge).

**SEED A MINIMAL *POSITIVE* PERMISSION SUBJECT (better than creating a fresh staff member).**
`switch-user` 403s on inactive/unconfirmed users, and on this org only Admin, Technician and Foreman
have an active+confirmed holder. So: take an existing active+confirmed holder, **temporarily reassign
their role** to the smallest role that holds the atom you need, impersonate, observe, then **restore
the original `role_id` and verify it**. `GET /api/organizations/{org}/roles` + `GET /api/roles/{id}`
gives each role's permission count; on this org the roles holding `reportsPageAccess` are Service
Manager (36), Office User (25), **Sales Representative (8 — the ideal minimal subject)**, Parts
Manager (31), Admin (42). Executor: `batch-wip-iv/tools/seed2_wo_and_minimal_role.mjs`.

**PRE-COMMIT SECRET GUARD.** `bash build/report-suite/viu-2026-08-03/batch-wip-iv/tools/secret_scan.sh
[paths]` reads the live secret VALUES from `/tmp` at run time and greps the staged folder for each
one; exit 1 = leak. Scope it to genuine secret KEYS only (`sv_sso_session`, `PHPSESSID`,
`cf_clearance`, `token`, `password`, `email`, `user`) — including the `host`/`api` values from
`cookies.json` produces false positives, because the host names are deliberately documented.

---

### §N addendum — PARTS VELOCITY + TECHNICIAN UTILIZATION recipes (proven 2026-08-04, build v3.4.1-0ed4433)

**READ THE PDF. IT IS NOT AN EXTERNAL DEPENDENCY.** `apt-get update -qq && apt-get install -y
poppler-utils` (the first attempt 404s until `apt-get update` runs) then `pdftotext -layout f.pdf
f.txt` reads every report PDF, `pdfinfo f.pdf` gives **Title / Pages / Page size**, and
`pdfimages -list f.pdf` proves whether a logo is embedded. `pip install pypdf` installs but its
import panics on this image's broken system `cryptography` — use poppler.

**EXPORT SIZE BOUNDARIES (three distinct behaviours — do not conflate them).**
- **Over ~10,000 rows → HTTP 400** `"This report is too large to export. Narrow the date range or
  filters, then try again."` Proven exactly: Parts Velocity This Year across **both** locations is
  **10,064** rows and every format is refused; **one** location is 6,219 rows and exports.
- **Under the cap but a big PDF → HTTP 500** while the CSV of the identical scope succeeds.
  Reproduced twice each way: **344 rows / 31 pages succeeds** (byte-identical 308,830 bytes at 37.9 s
  and 55.4 s), **449 rows fails** (35.1 s and 36.0 s). A 55 s success next to a 36 s failure proves it
  is **size-driven, not a wall-clock timeout**. Renderer is `WeasyPrint 69.0`. Same class on the TU
  **Expanded** PDF at This-Year scope (500 after 32.8 s) while its Summary PDF returns in 1.95 s.
- **Empty result → no request at all**: the front end short-circuits with a toast reading
  `Empty export` / `Export didn't yield any results`. Same for an export with zero columns enabled.

**PV export/data facts.** `Content-Disposition` says `velocity-report.csv/.pdf` but the **browser
filename is `parts-velocity-report.csv/.pdf`** — the front end renames it, so assert the browser name.
Omitting `columns=` exports all 20; passing an empty `columns=` also exports all 20. The per-row
`Location` column is auto-inserted whenever scope spans >1 location and sits **after Vendor** (6th) on
screen *and* in both files. CSV line 1 is `"Locations: …"`. PV has **no Totals row and no `totals`
object** — that is correct, not a gap. Export sort: `pagination[sortBy]`/`[descending]` are honoured
in the file, with **nulls first ascending, last descending**.

**TU export facts.** `variant=summary|expanded` is required. Menu ships **FOUR** items
(`Summary (PDF)`, `Summary (CSV)`, `Expanded (PDF)`, `Expanded (CSV)`). Files are
`technician-utilization-summary/-expanded.pdf/.csv`. **Location is FIRST in every export but SECOND on
screen.** Neither CSV nor the Summary PDF contains the Summary row. Rows come out in raw server order,
not A→Z. Money with commas is correctly quoted (`"$7,248.85"`).

**SEED CLOCKED TIME (this is how you make Technician Utilization non-empty).** Impersonate a holder
with `POST /api/switch-user {user_id}` (the staff record's `id`), optionally
`POST /api/iam/change-location {workplace_id, workplace_timezone}` first, then:
- `POST /api/technician-tasks/department-clock-in {department_id}` → **201** `{technician_task_id}`.
  **⚠️ SNAKE_CASE.** `{departmentId}` returns `400 "Department ID is missing."` even though the error
  names the camelCase key. Departments: `GET /api/departments` → use one with `enable_time_clock`.
- `POST /api/technician-tasks/department-clock-out {task_id, description}` → **201**.
- `GET /api/technician-tasks/my-current-task` shows the open record (with a live `seconds`).
- **`DELETE /api/technician-tasks/{id}` → 204** — full clean-up, so seeding costs nothing.
Clock the SAME technician at BOTH workplaces to produce the per-row Location value **`Multiple`**, and
leave one clock OPEN to exercise the load-instant snapshot (Total Hours read 0.06 → 0.13 → 0.76 across
successive loads). Day grouping uses the **active workplace's** time zone: a record created
`2026-08-04 01:24 UTC` lands on the `2026-08-03` day row and shows as `07:25 PM` in Timesheet
Activities. `POST /api/technician-tasks/create` needs `staff_id`+`start_date` (snake_case) but then
500s — use the clock-in/out pair instead.

**TU per-day endpoint (fires ONLY on expand).**
`GET /api/reporting/reports/technician-utilization/{staff_id}/daily?range=custom&start_date=&end_date=&locations=`

**TU deep link.** Total Hours is an anchor to
`/reports/punch-clock-activities?range=custom&startDate=&endDate=&technicianId=` — same tab, technician
and range only, **no location**. A day row narrows `startDate`=`endDate`. The landed page's Totals row
is what you reconcile against.

**REPORT UI HANDLES (`data-test-id` — stop guessing selectors).** `input_report_search`
(placeholder **"Search parts"** — the report's OWN search; `select_global_search` is the Ctrl+K bar and
is the wrong element), `btn_dropdown_pv_export` / `btn_dropdown_tu_export` (aria `Export report`),
`button_column_selection` (aria + tooltip `Column Selection`), `date-range-selector_tu_trigger`,
`clear_report_location_filter`, `clear_tu_technician_filter`, `button_tu_expand_all`
(aria `Expand all technicians`), `button_tu_expand_<staff_id>`
(aria `Expand <name>'s daily breakdown` ⇄ `Collapse …`), `header_tu_{technician,total_hours,wo_hours,
internal_hours,utilization,est_lost_labor}`, `icon_tu_est_lost_labor_info`,
`option_pv_type_{both,inventory,special_order}`. Filter `.q-select` inputs carry
`aria-label="Type|Category|Vendor|Bin|Location|Technician"` — open one by clicking
`input[aria-label="X"]`.

**QUASAR GOTCHAS THAT COST REAL TIME.**
- **Column-selector toggles: click the `.q-toggle` KNOB, not the row label.** Clicking the `.q-item`
  text does nothing, which reads exactly like a broken feature — I nearly logged a false defect.
  With a 20-entry menu also `scrollIntoView({block:'center'})` first, or `boundingBox()` returns a
  clipped/negative box and the click misses.
- **Select options are `[role=option]` with `aria-selected`**, so single-vs-multi select is provable
  from the DOM. **Date-range presets are NOT `.q-item` and NOT `<button>`** — a text match over either
  silently fails (that is why a "Last 12 Months" click appeared to do nothing).
- **Toasts are `.q-notification`; POLL them** every ~250 ms for 10–20 s. A single read at +2 s misses
  them and makes a correct error toast look absent.
- Report grids are virtualised: `tbody tr` includes spacer rows — filter on
  `tr.querySelectorAll('td').length > 5`.
- **Hydration:** set `fe_permissions_wrapper` only. Calling `localStorage.clear()` first breaks
  hydration and every report renders empty.

**SAVED VIEW.** `localStorage['report_view:<slug>']` =
`{version, view:{dateRange, locationIds, sortBy, descending, columns}, extra:{…}}` — PV's extra holds
`type/categoryIds/vendorIds/binIds`, TU's holds `deselectedTechnicianIds` (the **deselected** set, so a
newly appearing technician is selected by default). Delete just the `report_view:` keys to test
first-visit defaults without breaking hydration.

**LABOUR RATES / EST. LOST LABOR.** `GET /api/labour-types` (scoped to your **active** workplace) →
`{id, name, labour_rate, is_default, workplaceId}`. The Est. Lost Labor rate **is** the workplace's
default Labour Type — Heavy Duty's `CP RAIL FLEET RATE` at `145` matches the reported dollars exactly.
There is **no labor-rate field on the Location edit dialog**; the page is `/administration/labour-types`
(nav label "Labor Rates"). **⚠️ The default cannot be cleared:** `POST /api/labour-types/change` accepts
`is_default:false`, returns **201, and does not persist it**; `POST /api/labour-types/set-default`
requires a real `labour_type_id` and rejects null/empty/bogus. And `POST /api/workplaces/delete`
**returns 500 for every id**, so do NOT create a throwaway workplace on a shared org — it cannot be
removed. Consequence: a location with **no** default labor rate is not producible, so the em-dash
Est. Lost Labor family is environment-blocked, not seed-blocked.

**CORE PARTS.** `is_core` is not settable on create. Create the parent, then
`POST /api/inventory/parts/change {…full field set…, core:true, core_charge:25}` → 201, which mints a
**separate linked core-part record** (`core_part_id`). That core record appears in neither
`GET /api/inventory/parts` nor Parts Velocity, while the parent (which merely *carries* a core charge)
does — that is the core exclusion, and `core_charge > 0` is **not** the same thing as "is a core".
`bins` on create/change take `{id, quantity, isDefault}` — `{binLocationId,…}` is rejected.

**PV DATE-RANGE CAP, exactly.** A **366-day difference** is accepted; **367 is refused** with
`400 "Date range cannot exceed 366 days."`; reversed dates give
`400 "Invalid start date provided. Must be less than end date."`

**TURNS/YR USES THE EXCLUSIVE DAY COUNT.** For Jan 1 – Aug 4 the build divides by **215**, not the
spec's inclusive 216: `512/215*365/618 = 1.40648754422` matches the payload exactly (216 would give
1.39998). Reproduced on a second row. Useful as a worked example of settling a calculation dispute
from the payload alone.

### N.2 SBC / SBR report internals + the seeding chain (proven 2026-08-04, build v3.4.1-0ed4433)

**Report UI selectors (Quasar) — do not re-derive.**
- Date range trigger is **`span.date-range-label`** (NOT a `.q-btn`). Presets inside the popup are
  **`div.preset-option`** in **`div.preset-sidebar`** (active one also carries `.active`); the readout
  is **`span.range-indicator`** ("Range: N days"); then an **Apply** `.q-btn`.
  **Exactly NINE presets, and NO "Custom"/"Today"/"Yesterday":** Last 12 Months · This Year · Last Year ·
  This Quarter · Last Quarter · This Month · Last Month · This Week · Last Week. Default is **This Month**,
  which on this org is EMPTY — always widen to Last 12 Months before observing anything.
- Export menu = **`[aria-label="Export report"]`** (`btn_dropdown_<sbc|sbr>_export`), exactly four items:
  `Download Summary (PDF)` · `Download Expanded View (PDF)` · `Download Summary (CSV)` · `Download Expanded View (CSV)`.
  **No Print control exists on any report page.**
- Column selector = **`[aria-label="Column Selection"]`** (`button_column_selection`). **The menu ROW is
  NOT clickable** — the control is the **`q-toggle` `role="switch"` `data-test-id="toggle_column_<key>"`**
  beside the label. Clicking the row centre does nothing and reads as "the selector is broken"; clicking
  the toggle removes the column correctly. (Cost an hour once — don't repeat it.)
- Grand totals row = **`tbody tr.report-totals-row`**, label `Totals`. Row classes: `sbc-row--customer`
  / `sbc-row--asset` / `sbc-row--invoice`, `sbr-row--rep` / `sbr-row--invoice`.
- Expand-all is a header `.q-btn` with aria-label **"Expand all customers"** / **"Expand all representatives"**.
- Entity-filter menus have a real search input (`placeholder="Search customers"`) — you must **click the
  input inside the `.q-menu`** before typing, or the keystrokes go nowhere and it looks like search is broken.
- Filter state persists in **`localStorage['report_view:<slug>']`**; the **URL carries no filter state**.

**Report data + drill-down endpoints.**
- `GET /api/reporting/reports/sales-by-customer/{customerId}/assets?<filters>` then
  `.../assets/vehicle%3A{vehicleId}/invoices?<filters>` — SBC is a 3-level tree, loaded on demand.
- `GET /api/reporting/reports/sales-by-representative/{repKey}/invoices?<filters>`; the **Unassigned
  bucket's key is `00000000-0000-0000-0000-000000000000`**.
- **`showUnassigned=1`** is the Show Unassigned parameter (`show_unassigned`/`showUnassigned=true` also work;
  `includeUnassigned`/`unassigned` do NOT). It is the cheapest way to get a big SBR dataset without seeding.
- `productType=all|parts|service`; `invoiceStatus=all|paid|partially_paid|unpaid`; `customers=<uuid>`.
- A **span beyond ~2 years returns 400** — use `start_date` within 12 months for real data.
- Money is integer **CENTS** in every payload.

**Sales reps.**
- `GET /api/sales-reps` → `[{id (= the staff_id), name}]` — this is what the **work-order** selector uses.
- A staff member becomes selectable by setting **`is_sales_rep`** via
  `POST /api/staff/{staff_id}/change` (echo the whole record; **`workplace_id` must be non-null** or it
  400s "Missing required parameter").
- Assign on a WO: `POST /api/work-orders/change-sales-rep {work_order_id, sales_rep_id}` → 201.
  **⚠️ Returns 201 but SILENTLY NO-OPS for a work order in another workplace** — switch first with
  `POST /api/iam/change-location {workplace_id, workplace_timezone}`.
- The **customer's** rep is a different mechanism: `POST /api/customers/change` stores
  **`sales_rep_first_name` / `sales_rep_last_name` as STRINGS** (no `sales_rep_id`; sending one → 500), and
  its picker offers **all staff including inactive**, unlike the WO selector.
- **The report reads a SNAPSHOT taken at invoice creation** (SBR S19-R6/S19-N2): changing a WO's rep after
  invoicing does NOT move the invoice. So **a new invoice is the only way to create a new rep row.**

**The invoiced-work-order chain (each step's exact gotcha).**
1. `POST /api/work-orders/create {company_id, vehicle_id, workplace_id, start_date, is_vehicle_here:true}`
   → 201; the response key is **`work_order_id`**, NOT `id` (getting this wrong silently strands work orders).
2. `POST /api/work-orders/{woId}/lines/create-from-canned-line {canned_line_id, status:'authorized'}` → 201
   `{line_id}`. Canned lines: `GET /api/work-orders/canned-lines` (filter to `fixed_price` set + your
   `workplace_id`). **The generic `POST /api/work-orders/lines/create` returns 500** once validation passes.
3. `POST /api/work-orders/change-mileage {work_order_id, mileage:'123456'}` → 201.
   **`mileage` MUST be a STRING** — a number returns 500. Without it, line-complete 400s
   "Line can not be completed without a Work Order mileage".
4. `POST /api/work-orders/lines/change-story {line_id, tech_story, work_order_id}` → 201. Required before
   completing a line ("Line can not be completed without a tech story"). **`/lines/change` returns 500.**
5. `POST /api/work-orders/lines/change-status {line_id, status:'complete'}` → 200.
6. `POST /api/work-orders/change-status {id, status:'complete'}` → 201. **The field is `id`, not `work_order_id`.**
7. `POST /api/invoices/create {work_order_id}` → **201** — **but ONLY if the work order carries a
   CONTACT PERSON.** Without one it returns **500**. See the next block: this is the single most
   expensive thing this chain got wrong.

**⚠️ THE CONTACT IS MANDATORY FOR INVOICING — the correction that cost us SV-8821 (proven 2026-08-04,
build `v3.4.1-0ed4433`).** The earlier version of this recipe said `invoices/create` "returns 500 on
this branch" and that the UI's Create Invoice failed too. **Both statements were wrong**, and they were
wrong because the chain above never set a contact.

- **`POST /api/work-orders/create` does NOT set a contact unless you pass one.** Add
  **`customer_id: <contactId>`** to the create payload — on this build **`company_id` is the business
  and `customer_id` is the CONTACT PERSON**, which is easy to misread as the same thing.
- **Get a contact id from `GET /api/customers/view/{companyId}` → `data.company.contacts[]`.**
  (`/api/customers/{id}/contacts` is **404**; not every company has one — pick a company where
  `contacts_count > 0`.)
- **On an existing work order:** `POST /api/work-orders/change-contact
  {work_order_id, vehicle_id, contact_id, update_vehicle:true}` → **200**. This is what the UI sends;
  `update_vehicle:true` writes the contact onto the **asset** permanently (the UI asks *"Would you like
  to change to the new contact for this asset permanently?"* → **YES**).
- **With a contact: `invoices/create` → 201** (work order status → **Invoiced**) and
  `POST /api/work-orders/invoices/estimate` → **200**. **Without: both → 500** with the generic
  `"An error occurred…"` body. Proven with everything else held constant (same customer, same asset,
  same canned line, identical `sub_total 386.75` / `total_cost 406.09`).
- **The bare `{work_order_id}` body is fine** — the UI sends a much larger body, but the minimal one
  returns 201 once a contact exists, so **do not chase the payload shape.**
- **UI-side gate (useful for any invoicing test):** with no contact the work order's **Finance tab is
  disabled** (`aria-disabled="true"`, tooltip **"Please select a contact for the asset"**) and **no
  Create Invoice button exists in the DOM**. The **Create Work Order** dialog has only *Customer ·
  Asset · Asset Here?* — **no Contact field** — so every freshly created work order starts in that
  state. The **New Asset** dialog makes **`Contact *`** required, which is why the tooltip says
  "for the asset".

**⚠️ Canned lines that bring PARTS cannot reach Complete without receiving them first.**
`GET /api/work-orders/canned-lines` on this branch returns **79** lines (all at Heavy Duty): **11**
with `fixed_price` (Fixed labour), **3** with `fixed_line_total`, **65** hourly via `labour_rate`;
**37 pull catalogue parts**. For a parts-bearing line,
`POST /api/work-orders/lines/change-status {status:'complete'}` → **400 ``"Line can`t be completed with
unfulfilled part requests."``**, so the work order never completes and `invoices/create` correctly
answers **400 `"Work order is not complete."`**. **Pick a `total_parts === 0` canned line** for any
seed that only needs a completed, priced line — filtering on `fixed_price` (as the original script did)
narrows you to 11 lines for no reason and hides the parts distinction that actually matters.
Enumerator: `build/report-suite/defect-pack-2026-08-04/repro-sv8821/tools/enumerate_canned.mjs`.

**Deleting seeded work orders.** A Complete/Invoiced WO cannot be deleted — first
`POST /api/work-orders/change-status {id, status:'estimate'}`, then
`POST /api/work-orders/delete {work_order_id}`. **⚠️ A missing work order answers
`400 {"workOrderId":"Not found"}`, NOT 404** — a cleanup verifier checking for 404 will wrongly report
everything still present.

**Reading PDF exports (the "PDF is an external dependency" excuse is wrong).**
`pip install pypdf` — and if it fails to import with `ModuleNotFoundError: _cffi_backend`, `pip install cffi`
repairs the broken system `cryptography` module. `apt-get install poppler-utils` 404s on this image, and is
unnecessary. Extractor: `build/report-suite/viu-2026-08-03/batch-sbc-sbr/tools/extract_pdf.py`.

---

## §N-2 — Report Suite QA branch `sv8582`: the ONE-LOGIN session recipe (proven 2026-08-04)

**The trap this exists to stop.** `POST /api/quick-login` is **stateful on the shared `PHPSESSID` and
rotates it on every call.** So calling it a second time **invalidates the session the first call gave
you**, and a worker that "re-logs-in to be safe" locks itself out. A previous worker burned its session
exactly this way. Symptom: `HTTP 409 {"errors":[{"error":"Session has expired."}]}` on every read.

**Also true and worth knowing:** a **raw-cookie** read (the cookies as supplied, before any
quick-login) returns **409 `Session has expired.`** — that is **normal, not a dead session.** The
cookies gate quick-login; they are not themselves an API session. **Do not conclude the session is dead
from a 409 on a raw-cookie read — try quick-login once.**

**The recipe: capture EVERYTHING you will need in ONE login.**

```python
# ONE call. Persist BOTH the rotated cookie AND the SPA user payload.
r = POST https://sv8582api.qa.shopview.com/api/quick-login  {"key":"admin"}
    headers: Cookie: sv_sso_session=…; PHPSESSID=…; cf_clearance=…
             Origin/Referer: https://sv8582.qa.shopview.com
new_phpsessid = the PHPSESSID in the response's Set-Cookie      # REPLACE the old one
userobj       = {"data": <the whole response .data payload>}     # token + role + details
# write both to /tmp; never call quick-login again this run
```

**For Chromium/Playwright hydration the `user` object shape matters exactly:** `localStorage.user` must
be `{"data": <the quick-login data payload>}` — **the whole payload**, not a hand-built
`{token, ...profile}`. Getting it wrong renders the **login page** with no error. Also set
`fe_permissions_wrapper` (from `GET /api/auth/me/fe-permissions` → `.data`) and
`token` (`.data.token`).

**In-SPA route changes: use a FULL `page.goto()`, not `pushState`.** `history.pushState` +
`popstate` leaves the app on `/reports/punch-clock-activities` (its default) — every report then renders
the punch-clock table and you get six identical, wrong captures. `page.goto(APP + '/reports/<slug>')`
plus a ~11 s settle works. Reusable: `build/report-suite/recheck-2026-08-04/tools/boot.mjs`.

### Report endpoints (all `GET`)

| Purpose | Path |
|---|---|
| Report data | `/api/reporting/reports/<slug>?<params>` |
| Export | `/api/reporting/reports/<slug>/export?format=csv\|pdf&<params>` |

Slugs: `sales-by-customer` · `sales-by-representative` · `parts-velocity` ·
`technician-utilization` · `work-in-progress` · `inventory-value`.

**Per-report parameter shapes — they are NOT uniform:**
- most: `range=this_year|last_year|this_month|last_month|this_quarter|last_quarter|this_week`
  **or** `range=custom&start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`. **`range=last_12_months` → HTTP 400.**
- **Work In Progress is different** — it takes `from=<ISO>&to=<ISO>&tab=<Tab>` and **requires**
  `columns=` on export (`At least one column is required.`). Tabs:
  `ApprovedNotStarted` · `ApprovedPartiallyCompleted` · `Completed` · `Estimates`.
- SBC/SBR/TU exports take `variant=summary|expanded`; SBC/SBR also `productType`, SBR `invoiceStatus`.
- Location scope: `&locations=<uuid>[,<uuid>]`.
- Paging: `pagination[page]=1&pagination[rowsPerPage]=500`.

**Field-name traps that cost real time:**
- Work In Progress uses **`number`** (not `wo_number`) and **`labor_earned` / `parts_earned` /
  `labor_remaining` / `parts_remaining`** (not `earned_labor` …). Wrong names silently yield
  "mismatches" that are your own.
- **Money is integer cents** in the API. The CSV writes negatives as **`-$33.73`** — minus **outside**
  the `$`. Formatting them as `$-33.73` produces phantom mismatches.

**Export file shape (as of `v3.4.1-3d03023`):** a UTF-8 BOM, then metadata lines, then the header row.
`Date Range:` is line 1 on **all six**; Inventory Value adds `As of:` so its header row is **line 4**,
everyone else's is line 3. **Do not hard-code the header's line number — find it.**

**Validation messages (all HTTP 400, verbatim):** `Invalid export format. Allowed values: csv, pdf.` ·
`Invalid export variant. Allowed values: summary, expanded.` · `Invalid tab "zzz".` ·
`At least one column is required.` · `Invalid column "invoiced_hours".` ·
`Selected date range is invalid.`

**`format=pdf` 500s at whole-list scope** (SV-8818) after 30–45 s and succeeds when narrowed — budget
for the timeout, and give PDF probes ≥ 60 s.

**Transport:** the egress proxy occasionally resets the connection mid-run
(`ConnectionResetError [Errno 104]`). **Retry with a short backoff** rather than treating it as a dead
session — 4 tries with a 3 s pause cleared every occurrence.

## §N.1 — `gen_import.py` blanks the id-map C-ids (Report Suite too)

Running `build/report-suite/gen_import.py` **blanked all 469 C-ids** in
`build/report-suite/testrail-id-map.csv`. Same gotcha already recorded for Filters and Schedule.
**Fix: `git checkout -- build/report-suite/testrail-id-map.csv` after any regeneration, then verify
`0 blanks`.** The import file itself is fine.


---

## §O — FILTERS QA BRANCH `sv8785`: the filter-bar recipes (proven 2026-08-04)

**Hosts.** App `https://sv8785.qa.shopview.com` · API **`https://sv8785api.qa.shopview.com`** —
**VERIFIED live** (this closes the §B note that called it inferred; the `sv<epic>api` pattern is now
proven on two of three branches). Cookies `/tmp/filters-viu/cookies.json`. **Build marker:**
`curl -s https://sv8785.qa.shopview.com/ | grep app-version` → `v3.4.2-4f8211c` (2026-08-04),
**`v3.4.2-d00239b`** (2026-08-05 — **the branch redeploys overnight; read the marker EVERY session
before trusting any prior verdict**, Rule 49). Read it with headers in one shot:
`curl -sS -D- -o /tmp/idx.html https://sv8785.qa.shopview.com/index.html | grep -iE 'last-modified|etag'`
— `last-modified` + `etag` corroborate the version string and are what prove a deploy happened.

**The same session survives a redeploy.** `/tmp/filters-viu/cookies.json` + the stored `PHPSESSID`
still authenticated the day after the deploy — `POST /api/quick-login {"key":"admin"}` → **HTTP 200**
on the first try. So a deploy invalidates *verdicts*, not necessarily *credentials*.

**Navigation gotcha — never use `waitUntil:'networkidle'` on this SPA.** It never goes idle and the
`goto` times out at 90 s. Use the established pattern from `tools/h.mjs`:
`goto(..., {waitUntil:'domcontentloaded', timeout:90000})` then `waitForTimeout(12000)`.

**Session.** The §N one-login rule applies unchanged: **call `POST /api/quick-login {"key":"admin"}`
exactly ONCE**, keep the rotated `PHPSESSID`, and never call it again in the run. A raw-cookie read
returning `409 Session has expired.` before that is normal, not a dead session. Boot helper:
`build/filters/viu-2026-08-04/tools/boot.mjs` (Chromium straight through `$HTTPS_PROXY` with
`--ignore-certificate-errors` — **no MITM bridge is needed**).

### THE FILTER-BAR TEST-ID MAP — never re-derive these by reading the DOM again

Every control in this feature carries a `data-test-id`. Selectors, not guesses:

| Control | `data-test-id` |
|---|---|
| collapse / expand toggle (`filter_list` icon) | `toggle_filter_bar` |
| the five chips | `filter_chip_status` · `filter_chip_company_id` · `filter_chip_tech_assigned_id` · `filter_chip_service_advisor_id` · `filter_chip_vehicleHere` |
| mobile combined chip | `filter_chip_all_filters` |
| a Status option | `filter_option_status_<value>` — **note `Review` is `ready_for_review`** |
| a person / customer option | `filter_option_<field>_<uuid>` |
| Asset on Site options | `filter_option_vehicleHere_1` (Yes) · `filter_option_vehicleHere_0` (No) |
| in-dropdown search box | `filter_search_<field>` |
| Clear Selection | `filter_clear_selection_<field>` |
| a selected-customer tag | `filter_tag_company_id_<uuid>` |
| toolbar Clear Filters | `clear_filters` |
| Clear Filters inside the empty state | `empty_state_clear_filters` |
| page search (collapsed / expanded / clear) | `page_search_toggle` · `page_search_input` · `page_search_clear` |
| mobile search icon (top header, NOT the action row) | `button_open_mobile_search` |
| mobile All Filters footer button | `apply_filters` |
| Back To My Saved Filters | `back_to_saved_filters` |
| column selector · primary CTA | `button_column_selection` · `button_new_work_order` |

**Only TWO dropdown components exist app-wide** — worth knowing before writing any selector:
`.filter-option-list-panel` (checkbox list; options are `[role=checkbox][aria-label][aria-checked]`)
and `.filter-search-list-panel` (search box + `[role=listitem]` rows + a `.filter-search-list-panel__tags`
strip of removable `.q-chip`s). Mobile reuses both inside `.mobile-filter-sheet__body`;
the combined sheet adds `.mobile-all-filters-sheet__footer`.

### The three contracts

- **List request:** `GET /api/work-orders?pagination[rowsPerPage]=..&pagination[page]=..&pagination[sortBy]=..&pagination[descending]=..&filters[N][field]=<status|company_id|tech_assigned_id|service_advisor_id|vehicleHere>&filters[N][value]=<v>&search=<q>&showMyWorkOrders=<0|1>`.
  Repeat `filters[N]` with the **same field** for OR; **different fields AND together**.
  A bad `field` → **400**; a bad `value` → **200 with 0 rows**; a bad `vehicleHere` value → **200 UNFILTERED**.
- **Saved state:** `GET`/`PUT /api/users/me/preferences/work-orders-list`, value =
  `{tab, search, sortBy, descending, columns{...}, filters{<field>:[values]}, collapsed}`.
  **⚠️ BUILD-DEPENDENT: `search` is GONE from this payload as of `v3.4.2-d00239b` (2026-08-05).**
  On `v3.4.2-4f8211c` typing in the page search wrote `"search":"<term>"` here and it came back on a
  later visit (that was defect SV-8844); on `d00239b` **no `search` key is written at all** — before
  typing, after typing, or after clearing — so the page search is now session-only. Verified live:
  `build/filters/ruling-2026-08-05/evidence/recheck3.json`. **This is the cleanest probe for that
  behaviour — read the preference rather than trying to infer it from the screen.**
  A never-saved key returns **200 with `value: null`**; a path-traversal key returns a clean **404**.
  **`PUT` this to reset a branch to a known state** — far faster and more reliable than clicking
  Clear Filters, and it is how to stop filter state leaking between runs.
- **URL:** `?status=<v>` (repeatable) `&company_id=<uuid>` (repeatable) `&tech_assigned_id=` `&service_advisor_id=` `&vehicleHere=<1|0>` `&search=<q>` `&tab=<all|complete|my>`. **There is NO `tab` param on the Estimates tab** — a shared Estimates link does not carry its tab.

### Three traps that cost real time

1. **Filter state PERSISTS SERVER-SIDE across browser contexts**, so a fresh Chromium does **not**
   give you a clean page. **`PUT` the preferences payload before each run** or your results carry
   over from the last one. (This is also how the persistence requirement was verified.)
2. **A dropdown closes the moment you tick one option** (SV-8824), so a `click option, click option`
   sequence times out on the second. Re-open the chip between ticks — the helper
   `tick(page, testid, chipName)` in `viu-2026-08-04/tools/h.mjs` does it automatically.
3. **On a phone the list renders as CARDS, not `<tbody><tr>`** — row-counting selectors silently
   return 0 (or double-count nested card elements). Count distinct work-order numbers from
   `document.body.innerText` instead.

### On-screen labels — the build differs from the spec in eight places

Build wins for test wording (Rule 9): **`Asset on Site`** (not "on site") · **`Clear Selection`**
and **`Clear Filters`** (capital second word) · in-dropdown placeholder is plain **`Search`** (not
"Search customer"/"Search technician") · statuses read **`In progress`** (lowercase p) ·
**`Create Work Order`** (the spec says "New Work Order") · **`Back To My Saved Filters`** (the spec
says "Back to my view") · page-search placeholder **`Type to search`** · empty state
**`No work orders match your filters`**.

---

## §P — Verify a FRONTEND fix from the DEPLOYED BUNDLE, with NO login (proven 2026-08-05, SV-7324)

**Use this when** you must confirm a frontend fix is genuinely deployed on a QA branch but the estate
is `401 sso_required` (no cookies), **or** the app repo is outside the session's GitHub scope so the PR
diff cannot be read. The deployed bundle is **better evidence than the PR anyway** — it is what is
actually running (Rule 12), and static assets are served **without auth** even when the API is walled.

**Why it matters:** it turns "I couldn't check anything without cookies" into a real, exhaustive,
byte-level verification of the shipped code — and it reads the *server-driven* parts of a fix, which is
where silent failures hide.

### The recipe

```bash
# 1. Build marker (Rule 49) — ALWAYS capture this first
curl -sS -D - -o idx.html https://<env>.qa.shopview.com/ | grep -Ei 'last-modified|etag'
grep -oE '<meta name="app-version"[^>]*>' idx.html && sha256sum idx.html

# 2. Seed chunk list from the entry bundle named in index.html
grep -oE '(src|href)="[^"]*\.js"' idx.html          # -> /js/index.<hash>.js
curl -sS -o index.js https://<env>.qa.shopview.com/js/index.<hash>.js
grep -oE '[A-Za-z0-9_-]+\.[A-Za-z0-9_-]{8}\.js' index.js | sort -u > chunks.txt

# 3. TRANSITIVE CLOSURE — chunks reference further chunks; one pass is NOT enough
#    (SV-7324: 120 -> 506 -> 541. Stopping at pass 1 would have missed the fix entirely.)
while :; do
  cat *.js | grep -oE '[A-Za-z0-9_-]+\.[A-Za-z0-9_-]{8}\.js' | sort -u > want.txt
  ls -1 *.js | sort -u > have.txt; comm -23 want.txt have.txt > todo.txt
  [ ! -s todo.txt ] && break
  xargs -P 16 -I{} curl -sS --max-time 25 -o {} "https://<env>.qa.shopview.com/js/{}" < todo.txt
done

# 4. Now grep ALL of them (Rule 50 — exhaustive, no sampling)
grep -l -i 'heic\|heif' *.js          # absence across ALL chunks is itself strong evidence
grep -l 'some_data_test_id' *.js      # finds the component chunk by its data-test-id
```

**GOTCHAS, all hit for real:**
- **`xargs -P 16` is required.** Serial download of ~500 chunks times out at 2 min. Parallel = seconds.
- **Chunk names are content-hashed**, so they are also a precise build fingerprint — record them.
- **Vite chunks are named after the component** (`GenericNotes.<hash>.js`), so the fastest way to the
  right file is `grep -l` for a **`data-test-id`** or a user-facing string, not for the filename.
- A `.map` sourcemap URL is often present at the tail of each chunk — check for it, it can make the
  minified code trivially readable.

### What this proves, and what it does NOT

**PROVES:** the fix's files are deployed; hardcoded constants and limits; exact on-screen labels and
`data-test-id`s (Rule 9 wording, straight from the build with no login); that *removed* code really is
gone (`grep -l` returning nothing across every chunk).
**DOES NOT PROVE:** anything the **server** supplies at runtime, and anything the **device/browser**
does. Both must be labelled NOT VERIFIED (Rule 12).

### The high-value move: trace the SERVER-DRIVEN inputs

Read the fix's data flow to find where a runtime value can **override** a safe hardcoded default. On
SV-7324 the file-picker `accept` list was `(serverList.length > 0 ? serverList : HARDCODED_15)` —
so a server allow-list containing `image/heic` would silently defeat the whole fix while **every unit
test still passed** (they assert the hardcoded list). That risk is invisible in the PR description and
was only findable by reading the deployed code. **Always ask: which part of this fix is not in the
bundle?**

### Honest limit

A physical-device behaviour (here: iOS transcoding HEIC→JPEG *inside* the photo picker, before the
browser receives a file) is **not** reachable this way — nor by emulation, mobile viewport or UA
spoofing. That is Rule 14's genuine-blocker exception; it needs a human with the device, and a
`PENDING-LIVE-CHECK.md` queue (Rule 49). Canonical example:
`build/sv7324-heic-2026-08-05/`.

---

## §Q — QA-branch auth: **NEVER call `quick-login`** — the supplied cookies already work (learned the hard way 2026-08-05, sv8781)

**THE GOTCHA, stated first because it cost five cookie sets:** on a per-ticket QA branch
(`sv<ticket>.qa.shopview.com`), **`POST /api/quick-login` ROTATES the `PHPSESSID` and INVALIDATES the
session you were given.** It returns **200**, which looks like success — and then **every subsequent
authenticated call returns `409 {"errors":[{"error":"Session has expired."}]}`**. The cookies the QA
lead sent are now dead and only a fresh set can recover it.

**PROVEN SEQUENCE (2026-08-05, sv8781, one browser context):**
```
1) GET /api/auth/me/fe-permissions   -> 200 OK          <-- the supplied cookies ALREADY WORK
2) POST /api/quick-login             -> 200 OK          <-- looks fine, but PHPSESSID rotates
   cookies: PHPSESSID=2c605fbd03..  ->  PHPSESSID=d39bfc5702..
3) GET /api/auth/me/fe-permissions   -> 409 Session has expired.   <-- session destroyed
```

**SO: DO NOT CALL `quick-login` ON A QA BRANCH.** Set the supplied cookies and use the session as-is.
This **supersedes**, for per-ticket QA branches, the older CLAUDE.md guidance *"prefer quick-login SSO
over raw-cookie API"* — that was learned on the shared `staging`/`qb` estates, where quick-login is the
login mechanism. On a QA branch the cookies are already an authenticated SSO session and quick-login
**destroys** it.

**SECOND GOTCHA — curl gets 401 where the browser gets 200, with the SAME cookie values.** Do not read
a curl `401 sso_required` as "the cookies are dead". On page load the browser acquires a **second,
host-scoped `PHPSESSID`** for `sv<ticket>.qa.shopview.com` alongside the `.qa.shopview.com` one, and
sends the app's `Origin`/`Referer`; a bare curl call has neither. **Verify a session from inside the
page** (`page.evaluate` + `fetch(..., {credentials:'include'})`) before concluding anything:
```js
await page.goto(APP + '/login');            // establishes the host-scoped cookie
const r = await page.evaluate(async API => {
  const x = await fetch(API + '/api/auth/me/fe-permissions', { credentials: 'include' });
  return { s: x.status, b: await x.text() };
}, API);                                     // 200 here = the session is FINE
```

**THIRD GOTCHA — the SSO is Google OAuth, so a dead session cannot be revived from the container.**
Following the API's `sso_redirect_url` lands on `accounts.google.com/o/oauth2/v2/auth`
(`hd=shopview.com`, `redirect_uri=https://auth.qa.shopview.com/callback`). `sv_sso_session` is minted
only by a real Google sign-in — there is **no programmatic recovery**. One careless `quick-login`
therefore costs a human round-trip. **`sv_sso_session` appears to be shared across QA branches and
long-lived; the `PHPSESSID` is the per-session part that dies.**

**FOURTH GOTCHA — the MITM bridge dies when the agent proxy port rotates.** `$HTTPS_PROXY` changed
`36459` → `38595` mid-session; the running bridge kept its stale upstream and every request through it
returned **HTTP 000**. **Re-read `$HTTPS_PROXY` and rebuild the bridge whenever Chromium starts
failing**, and verify it before launching:
```bash
curl -sS -x "http://127.0.0.1:$PORT" -o /dev/null -w "%{http_code}\n" https://<env>.qa.shopview.com/
```
Also: start the bridge as a **background task**, not inside a compound command — a Bash-tool timeout
kills the whole pipeline and can truncate a heredoc written later in the same call.

**Cost of not knowing this: five cookie sets and roughly an hour.** Session cookies last ~24 h
(`Max-Age=86400`), so **one live `PHPSESSID` is enough to work for a whole session** — provided
nothing calls `quick-login`.

## §R — PRODUCTION: seed a work order all the way to an INVOICE (proven 2026-08-10, SV-8769 / SV-8814)

**Read this before doing anything WO→invoice on `app.shopview.com`.** Every line below was proven
live on org `72b2cc90…` ("Bilal-Trucks"), workplace **Trucks Hill 2**
`b617914c-16e9-4485-8e8b-193cd86aa416`, on 2026-08-10. It exists so the endpoint-guessing done that
day never has to be repeated. **§K stays valid** — this extends it with the invoice path and
corrects two of its notes.

### R.0 The one-login rule (unchanged from §K, restated because it bites)
`POST /api/login {username,password}` → 200 + a fresh `PHPSESSID`. **A second login kills the
first**, so log in ONCE and reuse the cookie for API + browser + cleanup. The QA lead editing
settings in his own browser ALSO kills our session — expect a re-login after any settings change he
makes, and just re-run the login step.

Reusable curl helper (secrets stay in `/tmp`, never committed):
```bash
# /tmp/<run>/api.sh  →  ./api.sh GET /api/taxes   |   ./api.sh POST /api/path '{"k":"v"}'
curl -s -X "$M" "https://api.shopview.com$P" -x "$HTTPS_PROXY" \
  -H 'Content-Type: application/json' -H 'Origin: https://app.shopview.com' \
  -H "Cookie: $(cat sess.txt)" -d "$B" -w "\n__HTTP:%{http_code}"
```

### R.1 ⚠️ CORRECTION to §K — the browser needs the MITM BRIDGE on prod
§K says Playwright can point straight at `$HTTPS_PROXY` on prod with no bridge. **On 2026-08-10 that
gave `net::ERR_CONNECTION_RESET` on every navigation.** The fix is the same bridge used for staging
(`staging-bridge.mjs`), plus `--ssl-version-max=tls1.2`. Try direct first; **fall back to the bridge
rather than concluding prod is unreachable.**

### R.2 ⚠️ The SPA localStorage seed — get `fe_permissions_wrapper` RIGHT or the app renders BLANK
A **name array** (`['workOrdersView', …]`) makes the SPA die on boot with
`TypeError: Cannot read properties of undefined (reading 'length')` and a **completely white page**
— easy to misread as a proxy or auth failure. It is neither.
Seed all three, and make the wrapper the **real payload**:
```js
localStorage.user                    = JSON.stringify({data: <login response .data>})
localStorage.fe_permissions_wrapper  = JSON.stringify(<GET /api/auth/me/fe-permissions → .data>)   // the OBJECT
localStorage.token                   = <login response .data.token>
```
`GET /api/auth/me/fe-permissions` → `.data` = `{fe_permissions[], view_mode, cross_toggles,
template_id, template_slug, system_role}`. Fetch it; never reconstruct it.

### R.3 Reference data endpoints
| What | Call | Notes |
|---|---|---|
| Workplaces | `GET /api/staff/my-workplaces` | id + name + timezone |
| Switch workplace | `POST /api/iam/change-location {workplace_id, workplace_timezone}` | → 200 |
| Tax models | `GET /api/taxes` | `isDefault`, `rateTotal`, **`isEnabledLabor`** |
| Labor rates | `GET /api/labour-types` | `name`, `labour_rate`, `id` |
| Customers | `GET /api/customers?limit=N` | ⚠️ `GET /api/customers/{id}` → **404** |
| Vehicles | `GET /api/vehicles?company_id={id}` | ⚠️ the `company_id` filter looks **IGNORED**; `GET /api/vehicles/{id}` → **404** |
| Canned lines | `GET /api/work-orders/canned-lines` | carries `labour_type_id` / `labour_type_name` / `labour_rate` / `time_estimate` / `fixed_price` |
| WO lines | `GET /api/work-orders/lines/{woId}` | the reliable per-WO read |

**⚠️ THERE IS NO WORKING WO-DETAIL ENDPOINT.** `GET /api/work-orders/{id}`,
`/api/work-orders/detail/{id}`, `/{id}/detail`, `/{id}/financial-info` are **all 404**. The WO list
`GET /api/work-orders` returns `{data:{pagination, work_orders:[…]}}` but **its `ids[]` filter is
IGNORED** and it pages at 100 — so you cannot look up one WO by id through it. **Read WO financials
from the UI** (see R.6).

### R.4 Tax comes from the CUSTOMER, not the org default
The org default can be a 0% model while a specific customer carries a real one. **Pick the customer
whose default tax is the rate you need** — that is the whole reason a test asks you to use one named
customer. Confirm it landed by reading the Financial Info panel: the tax row is **labelled with the
tax model's name** (e.g. `15 percent`), not the word "Tax".
**A tax model needs `isEnabledLabor: true`** — a big percentage with labor off yields zero labor tax.

### R.5 Seed sequence that works (each step's exact payload)
```
1. POST /api/work-orders/create
     {company_id, vehicle_id, workplace_id, start_date, is_vehicle_here:true}      → 201 {work_order_id}
2. POST /api/work-orders/{woId}/lines/create-from-canned-line
     {canned_line_id, status:"authorized"}                                          → 201 {line_id}
3. POST /api/work-orders/lines/change            ← ALSO the invoice-rebuild trigger
     {line_id, work_order_id, tech_story, line_name, time_estimate, tech_time, labour_type_id}  → 201
4. (UI) set WO mileage — see R.6
5. POST /api/work-orders/lines/change-status {line_id, work_order_id, status:"complete"}   → 200
6. POST /api/work-orders/change-status       {id,      status:"complete"}                  → 201
```
**Field-name traps that cost real time:**
- line status uses **`line_id`**; WO status uses **`id`** (not `work_order_id`) — each returns
  *"Missing required parameter"* / *"Work Order ID is missing."* for the other spelling.
- `POST /api/work-orders/lines/create` **500s on prod** (§K already says use the canned-line route).
  Its validator order is discoverable though: `work_order_id` → *"Labor or fixed prices must be
  set."* → satisfied by `time_estimate` + `labour_type_id` → then *"Line name is missing."* →
  the field is **`line_name`** (not `name`/`lineName`/`title`). It still 500s after that.
- `POST /api/work-orders/change` (WO update, e.g. mileage) **500s** even with the full create-shaped
  payload. Use the UI.

**Completion preconditions, in the order the API enforces them** (each is a plain error string):
1. *"Line can not be completed without a tech story"* → set `tech_story` via `lines/change`.
2. *"Line can not be completed without a Work Order mileage"* → set mileage (R.6).
3. *"Cannot complete work order with incomplete lines."* → complete every line first.
4. `requireVehicleIdentifier: "vin"` → the vehicle needs a **17-character VIN** or the WO shows
   **"Valid VIN Required"**. **Don't fight it — pick a vehicle that already has one**
   (`[v for v in vehicles if len(v['vin'])==17]`); vehicle-edit endpoints 404.

**Status vocabulary:** `complete` is valid. `completed` / `review` / `reviewed` / `pending_review`
→ *"Wrong status name"*. `invoiced` → *"Work order status cannot be changed manually to invoiced."*
(invoicing is its own action). After Complete: *"Complete work order cannot change its status
again."* — so **get everything right BEFORE completing.**

### R.5a ⭐ ADD A LABOR-ONLY LINE VIA THE "NEW LINE" DIALOG — the reliable way, no canned line, no junk parts (proven prod 2026-08-27)
**Preferred over `create-from-canned-line`**: canned lines on prod carry pre-attached junk part
requests (`"Line can't be completed with unfulfilled part requests."`) that have **no delete option
in the part kebab** (only Move / Add Fee), and a QA-test workplace can have **zero** canned lines
(the picker shows *"No results"*). Build the line by hand instead. **QA-lead rule: never leave any
field empty** — fill all five.
1. `/workorders/{id}/lines` → `button_new_line` (a freshly-created WO may auto-open this dialog).
2. **"What Are You Doing?"** = `select_line_canned_line` — this data-test-id **IS the `<input>`**
   (a q-select with new-value-mode), not a wrapper. Click it, **type a custom name** (e.g.
   `ZZAUTOTEST Labor`), press **Enter** to accept it as a new value, then **Escape** to close the
   menu. It accepts the typed value **even when the dropdown shows "No results"** (0 canned lines);
   the field's own `.value` reads back empty afterwards but the line is created with that **name**.
3. **"Why Are You Doing It?"** = `input_line_description` — fill (free text).
4. **"Labor Rate"** = `select_labour_type` — click, pick the first `.q-menu .q-item` (e.g.
   `General Labor $135`).
5. `input_time_estimate` + `input_tech_time` — fill (`1`/`1`); the technician (`Admin ShopView`)
   is pre-added.
6. `button_save_close`. → a **labor-only line, 0 part_requests**, `status:"authorized"` —
   completable without any receiving step. Then set tech story + mileage + complete per R.5.
Escape any open q-menu before clicking the next field (the menu backdrop swallows clicks — §14d).

### R.6 Reading and writing what the API won't
Boot the browser (R.1/R.2) and go to `/workorders/{id}/lines`.
- **Financial Info** (the numbers that matter) — read the label/value pairs:
  ```js
  document.querySelectorAll('[data-test-id^="item_label_"]')  // key
  document.querySelector(`[data-test-id="item_value_${k}"]`)  // value
  ```
  yields `Parts · Labor · Shop Supplies · Subtotal · <tax model name> · Total · Balance`.
- **Mileage** — `[data-test-id="input_vehicle_mileage"]`: click → `fill('')` → `type()` → **Tab**
  (the Tab is what saves it). Siblings: `input_vehicle_engine_hours`, `input_vehicle_license_plate`.

### R.7 Invoicing
**The Create Invoice button lives on the FINANCE tab: `/workorders/{id}/finance` →
`[data-test-id="button_create_invoice"]`.** It is **not** on Lines, and **not** in the WO `⋮` menu
(that menu is only: Audit Log · Timesheets · Add Work Order Fee / Discount · Delete Work Order).
Other finance-tab controls: `button_download_invoice`, `button_send_email`, `button_print_invoice`,
`button_invoice_settings`, `button_send_to_portal`.
- **`/workorders/{id}/invoices` and `/financial` are 404 routes** — only `/finance` exists.
- `POST /api/invoices/create` exists and takes **`work_order_id`**, but **500s**; use the button.
- **The button is DISABLED with NO tooltip when the org requires review** (`requireReview: true` in
  `GET /api/organizations/settings`). There is no API review transition — `review`/`reviewed` are
  rejected status names and `/api/work-orders/review` is 404. **Ask for `requireReview` to be turned
  off, or find the review action in the UI; do not burn time guessing endpoints.**
- Harmless noise: the finance tab logs several **500s in the browser console** while still
  rendering — not a symptom of your session.

### R.7a ⚠️ THE INVOICE BLOCKER THAT LOOKS LIKE A BROKEN BUTTON: a MISSING CUSTOMER CONTACT
**A work order created through `POST /api/work-orders/create` has NO customer contact** — the create
endpoint **silently ignores a `customer_id` you pass it** — and without a contact the whole invoice
path dies:
- `POST /api/work-orders/invoices/estimate` → **500**
- `GET /api/invoices/{woId}/details?includeDeclined=0` → **500**
- **`Create Invoice` renders DISABLED with NO tooltip** — it looks like a permission or status
  problem and is neither.

**How to prove it in one call rather than guessing for an hour:** run the estimate against a work
order **you did not create**. Ours all returned 500 while every existing WO returned 200 — that
contrast is the whole diagnosis. Then diff `GET /api/work-orders/view/{id}` between the two: the
telling field is **`customer_id`** (the CONTACT, a person — not `company_id`), `None` on ours and set
on theirs.

**The fix:** set the contact in the UI — `[data-test-id="select_customer_contact"]` → pick any
option. Contacts are **not** on a contacts endpoint (all 404); they arrive inside
**`GET /api/customers/view/{companyId}?`** → `data.company.contacts[]`.

**This is the SECOND time this trap has cost us time** — the same missing-contact condition is
recorded in `CLAUDE.md` from SV-8821 (2026-08-04), where a defect was un-reproducible for the QA lead
for the same reason. **Set a contact as a matter of course when seeding any WO you intend to invoice.**

**Gotcha while setting it:** a freshly created WO **auto-opens the "create line" dialog**, whose
backdrop swallows clicks — close it (`button_close_dialog` + `Escape`) before touching the contact
dropdown, and click the dropdown by **coordinate** (`page.mouse.click`) per the Quasar rule in §14d.

### R.7a-bis SET THE CONTACT VIA THE API — and set it BEFORE completing
The UI dropdown fires **`POST /api/work-orders/change-contact`**:
```json
{"work_order_id":"…","vehicle_id":"…","contact_id":"…","update_vehicle":false}
```
Use that directly and skip the UI entirely. Two traps if you do use the UI:
- **Selecting a contact pops a Confirmation dialog** — *"Would you like to change to the new contact
  for this asset permanently?"* with **NO / YES**. Until you answer, **nothing is saved and no
  request is sent** — the field silently reverts and it looks like the click missed. **NO** applies
  it to this work order only (`update_vehicle:false`); YES also changes the asset's default.
- **The contact field is LOCKED once the work order is Complete.** Set it while the WO is still
  editable, or you will be reseeding.

### R.7b Creating the invoice, and NOT paying it
Clicking **Create Invoice** creates the invoice **and immediately opens a "New Customer Payment"
dialog** listing the new invoice with its balance. **Close it** (`button_close_payment_dialog`) —
do **not** press `button_make_payment` / `button_charge_account` — or the invoice stops being
**pending** and every `UpdateTotalWhenWO*` listener stops firing (they all filter on
`Status::PENDING`), which silently invalidates any rebuild test.
Verify afterwards: WO status badge reads **Invoiced**, and the invoice keeps a non-zero Balance.

### R.7c Reading the invoice document itself
`GET /api/invoices/{woId}/details?includeDeclined=0` → `data.collection` with `sub_total_display`,
`tax.amountTotal`, `total_balance`, `work_order.total_labor_price`.
**⚠️ It does NOT always agree with the rendered invoice** — during a pending-invoice rebuild this
endpoint returned the *live* subtotal while the **rendered invoice document still showed the old
one**. **The rendered document is what the customer sees; screenshot THAT**, and treat the endpoint
as a second opinion rather than the truth.

### R.8 Org settings (snapshot before touching)
`GET /api/organizations/settings` → `{requireMileage, requireHours, requireTechStories,
requireVehicleIdentifier, vehicleIdentifier, autoPickInventoryParts, autoApproveLines,
requireVendorInvoiceNumber, requireReview}`. Write with `POST /api/organizations/settings/change`
(full object). **Snapshot it to a file first and restore byte-for-byte** — these are org-wide and
other testers share the org.

---

## §S — STAGING: the same seed, plus feature flags, reversal, and the controls that hide (proven 2026-08-10, SV-8768 plan)

Staging is `app.staging.shopview.com` / `api.staging.shopview.com`. **You cannot re-login from the
container** — staging redirects to Google SSO, so when the session dies you must ask for fresh
`PHPSESSID` / `sv_sso_session` / `cf_clearance`. Budget your run around one session.

### S.1 ⚠️ CORRECTION to §R.7b — the payment dialog must be LEFT OPEN, full stop

§R.7b said dismissing the payment dialog with **Escape** rolls back invoice creation but the close
**button** was fine. **It is not.** On staging, clicking `button_close_payment_dialog` in the same
page session **also** rolls it back: `POST /api/invoices/create` returns **201**, and the work order
stays at **Complete** with no invoice in the list. The only sequence that persists is:

```js
await p.mouse.click(cx, cy);        // button_create_invoice, by coordinate
await p.waitForTimeout(9000);       // let the create call land
await s.browser.close();            // dialog still OPEN — do not touch it
```

Verify afterwards with `GET /api/work-orders/view/{id}` — status must read **Invoiced**.

### S.2 Feature flags — read, and set (the whole set, not a delta)

```
GET  /api/feature-flags                                   # every flag in the system: id + name
GET  /api/organization/feature-flags?organization_id=…     # what THIS org has
POST /api/organization/feature-flags
     {organization_id, feature_flag_ids:[<global feature ids>]}   → 200
```

**Two traps.** (a) The per-org GET returns **join-row ids**, *not* feature ids — you cannot feed them
back. Always resolve names against `/api/feature-flags` and send **those** ids. (b) The POST
**replaces** the set, so include the flags the org already has or you will strip them. Snapshot first.

Worth knowing: a staging org can be missing flags production has. On 2026-08-10 staging carried only
`BillingPortal` + `Deposits` while production had 13 — so a "the panel is gone" check was passing for
the wrong reason. **Read the flags before concluding a UI element is absent because of a code change.**

### S.3 Workplace settings (shop supplies %) — `tax` must be an OBJECT

```
GET  /api/workplaces                       # full records, incl. shop_supplies_charge
POST /api/workplaces/change
     {id, workplace_id, name, address_1, address_2, city, state_or_province, postal_code,
      country_code, telephone, timezone, color, shop_id, remit_to, remit_to_type,
      shop_supplies_charge: 10, min_shop_supplies_charge, max_shop_supplies_charge,
      shopSupplyPercentageEnabled, tax:{id,name}, another:false}     → 201
```

**`tax` as a bare id string returns HTTP 500.** It must be the `{id, name}` object. The UI path is
Administration → Locations → the edit icon at the **far right of the row** (off-screen at 1600px —
scroll or read the payload from the network, which is how this was captured).

### S.4 Line status, including DECLINE

`POST /api/work-orders/lines/change-status {line_id, work_order_id, status}` accepts `complete` but
rejects every spelling of declined. The real call is the bulk one:

```
POST /api/work-orders/lines/change-lines
     {workOrderId, lines:[<line_id>…], field:"status", value:"authorization_declined"}   → 201
```

Valid values seen in the UI submenu: `Authorization required`, **`Declined`** (`authorization_declined`),
`Authorized`, `Complete`. UI path: tick the line's checkbox → `button_line_bulk_action` → **click**
(not hover) "Set line status" → pick the status. Completing a line auto-completes the work order when
it is the last one.

### S.5 Parts on a work order

```
GET /api/work-orders/{id}/parts/list-requests-by-line?search=
```
returns `collection[].part_requests[]` with each request's `id`, `status`, `sell_price`, `quantity`.
`POST /api/work-orders/parts/delete {part_id, work_order_id}` rejects a **part request** id with
`{"part_id":"Not found"}` — the delete for a request is on the row's Action kebab
(`button_part_request_action`), which sits **off-screen to the right** at 1600px.

**Guard worth knowing:** `Line can't be completed with unfulfilled part requests.` A canned line that
carries a part therefore blocks completion — and so blocks invoicing — until the part is received or
the request removed.

### S.6 Audit Log and the history snapshot

The **Audit Log** is *not* a tab. It is under the **⋮** on the Lines tab
(`button_work_order_nav_bar_menu`) → "Audit Log", and it opens a **Work Order Log** dialog listing
Invoice created / Reviewed / Fee added / Line completed with amounts. `link_history_tab` exists in the
DOM but is inside the overflow and clicking it does nothing.

Rows for status events carry a **clock icon**; clicking it navigates to
`…/workorders/{id}/finance?historyId=<uuid>` — the work order **as it was at that moment**. That is
what the SV-8768 plan means by "open that history entry".

The API twin is `GET /api/work-orders/{id}/history` (adjustment/audit rows, paginated).

### S.7 Reversing an invoice

Finance tab → `button_wo_invoice_menu` → menu is `["Reverse","Issue Credit"]` → click **Reverse** →
confirm dialog `["close","Reverse","Cancel"]`. The work order returns to **Complete** and the
processing fee drops back to its pre-invoice value. No API route for this was found
(`/api/invoices/reverse|void|cancel` all 404).

### S.8 Creating a line when the API refuses

`POST /api/work-orders/lines/create` returns `{"error":"Labor or fixed prices must be set."}` for a
bare canned-line id and **HTTP 500** when labour fields are added. Drive the dialog instead: it
auto-opens on a zero-line work order, otherwise `button_new_line`. Fill
`select_line_canned_line` by **typing a name and pressing Enter** (a free-text name is accepted —
"No results" in the dropdown is fine), then the Labor Rate select, then `input_time_estimate` /
`input_tech_time` (**hours**, not minutes). Save with **Save & Close** clicked by coordinate.

⚠️ **Production's dialog differs**: it has no `input_line_description`, and `input_time_estimate` /
`input_tech_time` carry **no data-test-id** — target them via `.q-field:has-text("Estimated Time") input`.
Production's Enter-select fires `POST /api/work-orders/{id}/lines/create-from-canned-line`, which
copies the canned line's **parts** too; fix the rate/time afterwards with `lines/change`.

### S.9 Quasar clicks — the standing rule, restated because it cost time again

`locator.click()` times out against Quasar menus and dialogs ("subtree intercepts pointer events").
**Always** take `boundingBox()` and use `page.mouse.click(x + w/2, y + h/2)`. Submenus open on
**click**, not hover.

### S.10 The Customer Invoice CSV export — Reports → Export Reports

**This is the "Customer Invoice CSV" the Fees & Discounts / invoicing plans keep referring to.**

UI: `Reports` → **Export Reports**, at the **bottom of the ACCOUNTING group** in the left sidebar,
below *IBS Batches* and *QB Unexported*. It opens an **Export Report** dialog with two selects:

* `select_report_name` — Customer Contact · **Customer Invoice** · Customer Payment · Customer Credit
  Memo · Vendor Contact · Vendor Bill · Vendor Bill Payment · Vendor Credit Memo · Payroll Timesheet ·
  Journal Entry
* `select_date_range` — Custom · Today · Yesterday · This Week · Last Week · This Month · Last Month

⚠️ Option text comes back as `"check Customer Invoice"` — the Quasar tick icon renders as the word
`check` inside `innerText`. **Strip a leading `check` before matching**, or every match fails silently.

⚠️ The route `/reports/export-reports` **404s**. It is a dialog on whatever reports page you are on —
click the sidebar item, don't navigate.

API (same thing, no browser needed):

```
GET /api/reporting/export/customer_invoice?report=customer_invoice&range=today
```

`range` takes `today|yesterday|this_week|last_week|this_month|last_month|custom`. **The UI download
gives raw CSV; the direct API call returns it JSON-wrapped as `{"data":["<csv text>"]}`** — unwrap
`data[0]` before parsing.

Columns: `InvoiceNo, Customer, InvoiceDate, DueDate, Terms, Location, Memo, Item(Product/Service),
ItemDescription, ItemQuantity, ItemRate, ItemAmount, ItemTaxCode, ItemTaxAmount, "ShopView Products
and Services"`. One row per invoice line; `Item(Product/Service)` is `Labour` / `Supplies` /
`Inventory` / `Fee`. A non-taxable processing fee carries `ItemTaxCode = Exempt` and `0` tax. Declined
lines do not appear at all.

⚠️ **Date range is in the ORG's timezone.** On an Asia/Dubai org, invoices created in our afternoon
land on the *next* calendar date, so they show under **Today** while ones from a few hours earlier
show under **Yesterday**. Pull both before concluding a record is missing.

### S.11 ⚠️ THE LESSON THAT COST THE MOST TODAY: never conclude "it does not exist" from a truncated read

The Export Reports item above was declared **not found** for hours. The cause: a page-text dump was
sliced to the first N characters and the slice ended at *IBS Batches* — two entries above it. Four
follow-up probes then "confirmed" the absence, each of them looking somewhere it was never going to be.

**The rule: an absence is a claim, and a claim needs the same rigour as a finding (Standing Rules
12/17/50).** Before writing "there is no X":

1. Print the **whole** container's text, never a slice — or grep the slice for what you expect and say
   so if it is truncated.
2. Enumerate the **full** nav/menu/DOM list (`[...document.querySelectorAll("[data-test-id]")]`,
   or every `a`/`.q-item`), don't eyeball a screenshot that may be cut off at the viewport edge.
3. Check the **feature flags** — a control can be absent because the org lacks the flag, not because
   the build lacks the code (this bit us twice today: ShopCoach in §S.2, and here).
4. Say **"not found"** with the exact places looked, never **"does not exist"**.

Same failure mode, same day, different surface: the part-row Action kebab and the Locations edit icon
were both "missing" because they sit **off-screen to the right at a 1600px viewport**. Scroll the
container or read the network payload instead of trusting what rendered.

---

## §T — PER-TICKET QA BRANCHES: the fast seed, and the four traps that eat a night (proven 2026-08-19, SV-8815)

Branch `sv8815.qa.shopview.com` / `sv8815api.qa.shopview.com`, build `v3.8-1f5fb3c`. Everything below
was executed, not inferred.

### T.1 ⚠️ TRAP 1 — `POST /api/work-orders/create` IGNORES the `workplace_id` you send

It uses **the session's active location**. Get this wrong and three things fail *silently and
confusingly at once*: the work order picks up a different location's tax, the canned-line dropdown
shows **"No results"** (canned lines are location-scoped), and **Save & Close no-ops with no error**,
so you sit there watching lines fail to appear.

**Always pin the active location first, through the profile menu** (`POST /api/iam/change-location`
alone is not enough — the SPA keeps its own):

```js
profile_menu_button  ->  read "Change Location: <name>" out of the .q-menu innerText
                     ->  select_location (click the RIGHT edge, x + width - 30)  ->  pick the option
```
Reusable helper: `ensureHD()` in the SV-8815 harness. **Cheap sanity check:** create a throwaway WO
and read `workplace_id` off `GET /api/work-orders/view/{id}` before trusting a whole run.

### T.2 The FAST line builder — 3 lines in 3 seconds instead of 90

The UI's **Save & Close** on the New Line dialog fires exactly this, so skip the browser:

```
POST /api/work-orders/{WO}/lines/create-from-canned-line
     {another:false, canned_line_id, work_order_id, status:'authorized'}     -> 201 {line_id}
POST /api/work-orders/lines/change
     {line_id, work_order_id, line_name, tech_story, time_estimate, tech_time, labour_type_id} -> 200
```
- **`POST /api/work-orders/lines/create` 500s** ("Labor or fixed prices must be set" first if you send
  nothing), and a bare `POST .../lines/` **404s**. Use `create-from-canned-line`.
- **`tech_story` must be ≥ 2 characters** — a 1-char story returns
  `400 {"techStoryAtLeastTwoCharactersLong": ...}`.
- **Labour types are per workplace.** A type created at one location answers
  `400 "Labor type not found for this workplace"` at another. Create one per location you use.

**Dialling a line to an exact dollar amount** (essential for any rounding/tax work): create a labour
type at **`labour_rate: 1`** — the field is in **DOLLARS**, not cents — then
`time_estimate = amount × 60` minutes. Labour hours are rounded to 2 dp, so any 2-dp dollar amount is
reachable exactly. `GET /api/work-orders/canned-lines` returns `total_parts` per line; **filter
`Number(total_parts) === 0`** (42 of 79 on this branch) so nothing blocks completion.

### T.3 Complete + invoice, entirely by API — the chain that works

```
POST /api/work-orders/change-mileage      {work_order_id, mileage:'123456'}   -> 201  (STRING)
POST /api/work-orders/lines/change-story  {line_id, tech_story, work_order_id} -> 201
POST /api/work-orders/lines/change-status {line_id, work_order_id, status:'complete'} -> 200
POST /api/work-orders/change-status       {id, status:'complete'}             -> 201  (field is `id`)
POST /api/invoices/create                 {work_order_id}                     -> 201
```
**CORRECTION to §R.7: `POST /api/invoices/create` does NOT 500 on this branch — it returns 201** and
the work order goes to **Invoiced**, with no browser and no payment dialog to nurse. The contact is
still mandatory (§R.7a): `POST /api/work-orders/change-contact {work_order_id, vehicle_id, contact_id,
update_vehicle:false}`, contact ids from `GET /api/customers/view/{companyId}` → `company.contacts[]`.

### T.4 ⚠️ TRAP 2 — the two invoice endpoints are NOT the same thing

- **`GET /api/invoices/{invoiceId}/view` = THE ISSUED INVOICE.** It carries the invoice's own **frozen
  tax snapshot** (its own rate ids, distinct from the live tax model's), `rates[].amount` at 4 dp plus
  a rounded `amountTotal`, `shop_supplies_cost`, `paid_balance`, `total_balance`, and the real
  `created_on`.
- **`GET /api/invoices/{workOrderId}/details` = A LIVE RE-PRICE of the work order.** Same-shaped
  payload, so it looks authoritative — but for a February-2025 invoice it returned **today's** date,
  **today's** location tax model and a different subtotal.

**Anyone asking "did this invoice move?" against `details` will report a false alarm.** Use `/view`.
List every invoice with **`GET /api/invoices/list?pagination[rowsPerPage]=3000`** (`/api/invoices`
404s); amounts there are **integer cents** (`subtotal`, `subtotal_with_tax`) beside display strings.

### T.5 Payments by API — read the balance off the screen, not the invoice doc

```
GET  /api/customer-account/payment-methods           -> {data:{data:[{id,name,code,type}]}}   (/api/payment-methods 404s)
GET  /api/customer-account/list-unpaid-transaction?accountId=…&pagination[rowsPerPage]=1000
        -> data.response.collection[]   <-- note the EXTRA `response` level
POST /api/customer-account/create-customer-payment
        {account_id, payment_date (ISO), payment_method:'CASH', reference_number:null, description:null,
         transactions:[<the whole collection row, plus transaction_payment_amount and index:0>],
         primary_id:null, new_credit:0, new_deposit:0, applied_credits:[], applied_deposits:[],
         ibs_batch_id:null, payment_amount}                                    -> 201
```
`account_id` comes back in the `invoices/create` response as `customer_account_id`. **Send the whole
transaction row back, not a trimmed object** — an empty-body probe just 500s, so don't try to guess
the shape from errors.

**Where to read a balance:** the work order's **Financial Info** panel
(`/workorders/{id}/finance`, `[data-test-id^="item_label_"]` + `item_value_<k>`) gives
`Parts · Labor · Shop Supplies · Subtotal · <tax model name> · Total · Payments · Balance` — the
tester-facing truth. The invoice document's `total_balance` is the invoice **amount** and does not
move when a payment lands.

### T.6 Taxes and locations by API

```
POST /api/taxes  {name, isEnabledLabor, isEnabledParts, isEnabledShopSupplies, isDefault,
                  rates:[{name, percentage}]}                                  -> 200
```
**`POST /api/taxes/create` 400s with `{"tax":"Invalid UUID"}`** however you shape it — the real route
is the bare **`POST /api/taxes`**, and it must NOT carry `id`/`tax` fields. Multi-rate is just several
entries in `rates[]`. Location settings: `POST /api/workplaces/change` per §S.3 — and **`tax` must be
the `{id,name}` OBJECT**. `bookkeeping_enabled` is **not** writable through it (silently ignored).

### T.7 ⚠️ TRAP 3 — fees and discounts: the gate is a QuickBooks ITEM MAPPING, and it is enforced on BOTH sides

**Where the control actually is** (this is the bit worth never re-deriving):

```
WO -> /workorders/{id}/lines  ->  [data-test-id="button_work_order_nav_bar_menu"]   <-- the WO kebab
                              ->  menu: Audit Log | Timesheets | Add Work Order Fee / Discount | Delete Work Order
                              ->  [data-test-id="menu_item_add_adjustment"]
dialog "New Work Order Fee / Discount":
   select_adjustment_template (Apply From Template) · input_adjustment_name · select_adjustment_type
   select_adjustment_calc_type · input_adjustment_amount · select_adjustment_taxable
   adjustment_preview · button_add_adjustment · banner_adjustment_mapping_guard · link_qb_settings
line level: [data-test-id="button_add_labor_adjustment_<lineId>"] on each line row
```
The dialog **opens fine**, the template applies, and `adjustment_preview` computes live
(*"Work-order subtotal $27.81 | Fee +$5.00 | New work-order subtotal $32.81 | Tax is recalculated on
save."*) — but **`button_add_adjustment` is `disabled` + `aria-disabled="true"`** and the API answers
**409 `"Connect a QuickBooks item for fees before adding a fee."`** (same for discounts). FE and BE
enforce the same guard, so this is **not** a Rule-24 FE-only gate.

**THE EXACT GATE — don't guess at it again:**

```
GET /api/bookkeeping/adjustment-item-mapping-status
  -> {"data":{"quickBooksConnected":true,"feeItemMapped":false,"discountItemMapped":false}}
```
The banner component (`AdjustmentMappingGuardBanner.vue`) defaults both flags to **true** and only
blocks when the fetch returns false: `isKindBlocked = kind==='discount' ? !discountItemMapped :
!feeItemMapped`. **So one mapped Fee item and one mapped Discount item is the whole unblock.**

**BOTH ENTRY POINTS EXIST AND BOTH HIT THE SAME GATE** (confirmed 2026-08-20 after the QA lead pointed
out the second one):

```
(a) WO kebab      button_work_order_nav_bar_menu -> menu_item_add_adjustment
(b) PART ROW kebab button_requested_part_context_menu_<partRequestId>_line_<lineId>
                  -> menu: Move | Add Part Fee / Discount
                  -> menu_item_add_adjustment_part_<partRequestId>
```
Both open `dialog_adjustment` (`select_adjustment_template`, `input_adjustment_name`,
`select_adjustment_type`, `select_adjustment_calc_type`, `input_adjustment_percent`,
`input_adjustment_max_cap`, `select_adjustment_taxable`, `text_adjustment_taxable_note`,
`adjustment_preview`), and both leave `button_add_adjustment` **disabled** behind
`banner_adjustment_mapping_guard`. ⚠️ **The part row must actually be EXPANDED first, and the expand
click does not always take on the first attempt** — click `button_line_expand_<lineId>`, then **PROVE
the part row rendered** by finding the part's own description in `document.body.innerText`, and retry
if it did not. Assuming the expand worked is what made this path look absent.

⚠️ **`quickBooksConnected: true` FROM THAT ENDPOINT IS NOT TRUSTWORTHY — read all three signals.**
An earlier version of this section said to trust the status endpoint over the page. **That was wrong,
and it made me tell the QA lead QuickBooks was connected when it is not.** On sv8815 the three signals
disagree, and the endpoint is the odd one out:

| signal | says |
|---|---|
| `GET /api/bookkeeping/adjustment-item-mapping-status` | `quickBooksConnected: **true**` |
| `GET /api/bookkeeping/products-and-services` | **400 `"Bookkeeping is not configured"`** |
| `GET /api/bookkeeping/integration` | **200 with an Intuit OAuth `authUrl`** — i.e. still waiting to be connected |
| the admin page | only `button_quickbooks_connect`, no mapping fields |

Three of the four say not connected. **So the org genuinely has no QuickBooks company attached, the
`true` flag is misleading, and the item mapping CANNOT be created from inside ShopView** — the mapping
UI (`QuickBooks.HlYHSkpv.js` — `settings_group_account`, product-and-service options) has nothing to
populate itself from. That makes this a **genuine external dependency** (an Intuit account we do not
have), which is the one permitted non-seedable blocker under Standing Rule 14. **The lesson: a single
boolean is not "reading the state" — correcting an inference with another inference is how you get it
wrong twice.**

**What does NOT get you past it** (all tried, all refused): an adjustment **template**
(`POST /api/adjustment-templates {kind,name,calculationType,defaultAmount,defaultScope,defaultMaxCap,
autoApply,taxable}` → **201**, no guard on template creation — but applying it still leaves Add
disabled and the API still 409s); passing `templateId` to `adjustments/add`; the line-level labour
adjustment button; turning `bookkeeping_enabled` off via `workplaces/change` (silently ignored);
`PUT /api/bookkeeping/settings {settings:{feeItemMapped:true,…}}` (**500**). The admin
**New Fee / Discount** template dialog has **no QuickBooks-item field**, so the mapping is not set
from there.

**The one-step unblock for a tester:** map a Fee item and a Discount item under
**Settings → QuickBooks** on an org whose bookkeeping is configured, then re-read
`adjustment-item-mapping-status` and both flags flip to true.

**Related endpoints worth having:** `GET /api/bookkeeping/integration` (auth URL + `toggles` incl.
`advancedModeEnabled`, `allocateShopSuppliesByClass`, `fallbacks{…fallbackProductId…}`, and a `syncs`
map of 11 sync switches) · `PUT bookkeeping/settings` = `saveQuickBooksData` ·
`POST /api/product-and-service/create {name, category}` (category is an enum — `fee`, `discount`,
`adjustment` are all rejected with *"Selected category is invalid."*; the valid set is in the
QuickBooks page UI) · `POST /api/product-and-service/{id}/update|delete` ·
`GET /api/adjustment-templates?pagination[rowsPerPage]=50` → `{data:{templates:[…]}}`.

### T.8 ⚠️ TRAP 4 — THERE ARE TWO RECEIVE SURFACES AND ONE OF THEM IS DEAD (corrected 2026-08-20)

**Receiving a part WORKS.** An earlier version of this section said it returned HTTP 500 and listed six
ruled-out causes. **That was wrong, and the ruled-out table was worse than useless — it told the next
reader to stop looking.** The 500 was real but it came from a screen the product does not drive a
work-order part request through any more. **This is the same mistake as SV-8779** (see the pre-action
check in §U.0): both times I reached for `/accept-delivery` and the live path was the part row.

| | ✅ THE LIVE ONE — use this | ❌ THE DEAD ONE — do not use |
|---|---|---|
| how you get there | work order → **Lines** tab → the part row's blue **Receive** button, `button_part_request_action` | **Parts → Deliveries**, or `/accept-delivery/{orderId}` |
| first call | `POST /api/inventory/orders/receive-view` `{workOrderId, vendorIds:[…]}` → **200** | — |
| lands on | `/order/{poId}?receive=1&returnTo=WorkOrder&returnId=…&returnLineId=…&vendorIds=…` | `/accept-delivery/{orderId}` |
| fields | `input_invoice_{poId}`, `input_qty_{itemId}` | `input_invoice_number`, `date_input_`, `input_delivered_quantity_0`, `input_base`, `input_delivery_note`, `badge_vendor_missing` |
| save | **`POST /api/orders/receive-requested-parts`** → **200**, part → `received` | `button_receive_delivery` → `POST /api/inventory/orders/accept` → **500** |

**The working recipe, proven twice** (S-15999 and S-16001, build `v3.8-1f5fb3c`):

```
1. active location == the work order's own location            (T.1)
2. POST /api/work-orders/part/make-request  {work_order, line, description, part_number,
       quantity, part_source_type:'vendor', is_authorized:false, part_category_id,
       cost, sell_price, vendor_id}                                            -> 201
3. POST /api/work-orders/part/perform-request-status-action
       {part_request_id, action:'order'}                                       -> 201   (part = Awaiting)
4. click  [data-test-id="button_part_request_action"]   ("Receive" on the part row)
5. type into  input_invoice_{poId}   and   input_qty_{itemId}
6. click  button_receive_po_{poId}   ->  POST /api/orders/receive-requested-parts -> 200
```
⚠️ **Keep the vendor invoice number short — there is a 21-character limit** (a longer one is rejected
and reads like a receive failure; cost time on SV-8781).

**Two things that are NOT the variable** — I tested both against the dead screen and they changed
nothing, because the *screen* was the variable: ticking **Line Approved** on the New Line dialog, and
choosing the **vendor inside the New Part Request modal**.

**RETURNING a received part** — `POST /api/work-orders/part/make-return-request`
`{part_id, work_order_id, quantity, return_reason}` → 200. Two traps in one call:
**`part_id` is the PART OBJECT's id** from `GET /api/work-orders/lines/{WO}` →
`collection[].parts[].id` (match on `part_request_id`) — *not* the part-request id; and
**`return_reason` is required** (e.g. `Incorrect`). Get either wrong and it is a 400 reading
`{part_id:"Not found", return_reason:"Missing required parameter"}`. The request comes back with
`status: "returned"` immediately — there is no approve step.

**What a return does and does not do** (measured in both rounding modes, 2026-08-20):
the **issued invoice does not move** (correct), but on the **invoiced** work order the Financial Info
panel shows a subtotal reduced by the returned part **with the tax line still at the invoiced figure**
— so its Total is neither the invoiced total nor a clean recompute, while **Balance** correctly still
holds the invoiced amount. Identical on both modes, so it is not a rounding-setting effect.

**A credit memo is NOT a part return.** `POST /api/credit-memos` takes **`customer_account_id` and
`amount` only** — no tax, no rate, no lines (`{creditMemoId, creditNumber:"CM-100", totalAmount,
openBalance, status:"open", refundPaymentId}`). Siblings: `credit-memos/{id}/void`,
`credit-memos/{id}/cash-out`, `credit-memos/{id}/pdf`. So there is **no tax in a credit memo to
pro-rate** — worth knowing before anyone spends a night trying to test tax on one.

**For the record, the dead screen's payload** (kept only so nobody re-captures it):
`POST /api/inventory/orders/accept` `{"id","invoiceNumber","invoiceDate","note","items":"<JSON
STRING of whole order-item records + quantity_received + total>","total","orderStatus":"fulfilled","tax"}`
— `items` is a JSON *string*, and a partial body 400s in **snake_case** while the working body is
camelCase, so don't reverse-engineer the shape from those errors.

**Getting a part onto a line — the payload that WORKS** (lifted from `ShopCoachVehicleLineBuilder`, not
guessed):

```
POST /api/work-orders/part/make-request
     {work_order, line, description, quantity, part_source_type:'vendor',
      is_authorized:false, part_category_id}                                  -> 201
```
**The field names are `work_order` and `line`, NOT `work_order_id`/`line_id`** — that mismatch is what
made this look impossible. `part_category_id` can be the *Uncategorized* category id. For an
**inventory** part the shape is `{description, part_number, part_category_id, vendor_id:null, cost,
sell_price, inventory_part_id, part_source_type:'inventory', core_charge}`; for a **catalogue** part
`{catalogue_part_id, inventory_part_id:null, part_source_type:'vendor', cost:null, sell_price:null}`.
Then `POST /api/work-orders/part/change-request {id, sell_price, cost, quantity}` → 200 to price it, and
`perform-request-status-action {part_request_id, action:'order'|'pick'}` → 201 to move it along.

**⚠️ RETURN and the part-row actions are on a RIGHT-CLICK CONTEXT MENU, not a kebab.** From
`WorkOrderLineParts.Cb2440fQ.js`: the part row renders a Quasar `context-menu` holding **Move** /
**Return** (staged parts) and **Move** / **Add Part Fee / Discount**
(`menu_item_add_adjustment_part_context_<partId>`, requested parts). Gating worth knowing:
**Return is hidden when `inventory_part_id` is set** (inventory parts are deleted, not returned) and
**disabled when `part_source_type === 'found'`** with the tooltip *"Found parts cannot be returned.
Please delete."* Requested-part actions need `workOrderLinesCreateAndEdit`.

**The WO Parts tab is `/workorders/{id}/part-requests`** — `/workorders/{id}/parts` renders an error
page ("The technician says this page is totaled"). Ids there: `table_part_requests`,
`button_expand_collapse_all`, and the row Actions column.

### T.8b Getting the CREDIT for a returned part — Parts → Returns → Receive Credit (proven 2026-08-20)

**This is the flow that actually credits a returned part, and it is a VENDOR credit — not a customer
credit and not `POST /api/credit-memos`.** Recorded because I first went looking in the wrong place
entirely and told the QA lead a credit had no tax in it.

```
Parts → Returns  (/parts/returns, tabs: tab_returns | tab_credits)
  tick  return_request_checkbox_<returnRequestId>
  ->    button_receive_credit  appears top-right
  ->    /parts/confirm-return?ids=<returnRequestId>&isManualReturn=0   ("Process Return")
  fields: select_vendor · input_packaging_slip · input_credit_memo_number · date_input_ (Credit Date)
          input_received_quantity_0 (Accepted Quantity) · input_return_note
  ->    button_post_credit   ->   POST /api/inventory/returns/create   -> 200
```
After posting, the row leaves the Returns tab. `button_manual_return_actions_<id>` is the per-row kebab;
`button_create_return` makes a manual one.

⚠️ **TWO DIFFERENT FIELDS SHARE `data-test-id="input_base"` on this screen** — the per-row
**Restocking Fee** and the **Tax** in the totals block. `page.locator(...).first()` picks the
restocking fee, so a script aiming at Tax silently edits the fee instead (it did, to me). **Disambiguate
by context, not by id** — read every `input` with its surrounding label text and match on that. This is
an automation hazard worth a ticket in its own right.

**What the numbers mean** (measured, both rounding modes, identical):
- **Subtotal = the part's COST**, not its sell price ($10.00, not $80.00).
- **Tax is pre-filled and editable**, computed as **cost × the workplace tax rate** — the payload
  carries **`workplace_tax: 5`**, giving $0.50 on $10.00 — **which is NOT the location's sales-tax
  model** (that was `ZZ8815 9.75pct`). So a vendor credit's tax has nothing to do with the sales-tax
  rounding setting, and reads the same under both modes.
- Entering a restocking fee **reduces the subtotal** and the tax recomputes on the reduced base
  (0.98 fee → subtotal 9.02, tax 0.45, total 9.47).
- **Posting the credit does NOT move the customer's issued invoice** — verified byte for byte.

### T.8c The CUSTOMER credit — "Issue Credit" on the customer's Invoices tab (proven 2026-08-20)

**This is the OTHER credit, and it is the one the sales-tax rounding setting engages.** T.8b is the
**vendor** credit (purchase tax on the part's *cost*). This one credits **the customer** for a part
on **their invoice**, pro-rated from the **frozen invoice tax**. They are easy to confuse — the
developer's own test plan mixed them up, which sent a whole QA pass to the wrong screen.

```
Customer → Invoices tab      (/customers/{companyId}/invoices)
  tick the checkbox on EXACTLY ONE invoice row
  ->  button_issue_credit_customer      ("Issue Credit", page header, top right)
  ->  IssueCreditMemoDialog
      checkbox_credit_memo_type_parts   ("Parts are being returned")  - ON by default
      radio_credit_memo_outcome_hold ("Issue Store Credit", default) | ..._refund ("Issue Refund")
      input_credit_memo_reason          - REQUIRED, submit stays disabled until it has text
      date_input_credit_memo_date · select_credit_memo_payment_method
      table_parts_return, per part row:
        checkbox_select_parts_{workOrderPartId}      <-- see the trap below
        input_parts_return_quantity_{id}             ("Qty To Credit")
        input_parts_return_restocking_fee_{id}
        currency_text_parts_return_total_{id}
      totals: currency_text_parts_return_{subtotal|tax|total}
  ->  button_confirm_dialog             ("Issue Credit" INSIDE the dialog)
        -> POST /api/credit-memos -> 201 {creditMemoId, creditNumber "CM-####", totalAmount (CENTS)}
```

⚠️ **EVERY PART ROW STARTS TICKED.** The dialog opens with the whole invoice selected, so
**clicking a row's checkbox DESELECTS it**. To credit one part you untick the others — ticking the
one you want does the opposite of what it looks like, and the totals quietly follow.

⚠️ **The page header and the dialog both have a button reading exactly "Issue Credit".** Matching on
the visible text hits the header one, which just reopens the dialog and posts nothing. Use
**`button_confirm_dialog`**.

**Preconditions the dialog enforces, with its own wording:** the customer must have a customer
account (button disabled otherwise) · *"Credits can only be issued for one invoice at a time."* ·
*"Switch to this invoice's location to issue a credit."*

**Where the tax comes from** — server-side, on every quantity change (debounced):
`POST /api/work-orders/parts/calculate-tax` `{items:[{workOrderPartId, quantity}]}` →
`{totalTaxAmount, items:[{workOrderPartId, taxAmount}]}`. **`taxAmount` is in CENTS**; the UI
divides by 100. `totalTaxAmount` is in dollars. Reading these two as the same unit is an easy
off-by-100.

**What the numbers do** (measured both ways, 2 × $5.10 parts at GST 5%, build `v3.8-0cb5771`):
- **Invoice total**: invoice tax **0.51** → credit splits **0.26 + 0.25 = 0.51**, rows $5.36/$5.35
- **Line by line**: invoice tax **0.52** → credit splits **0.26 + 0.26 = 0.52**, rows $5.36/$5.36
- crediting the whole invoice in **separate** credit memos still sums to the invoice **to the cent**
  (CM-3574 $5.35 + CM-3575 $5.36 = $10.71) — the residual cent is allocated, never dropped or doubled
- **`GET /api/part-sales/{INVOICE_id}/list-credit-available-parts`** feeds the table — note it takes
  the **invoice id**, not the part-sale/work-order id, and returns `[]` for parts that were never
  received. **It returns HTTP 500 for a part with NO catalogue entry** (i.e. source **"found"**), and
  the dialog renders that failure as the plausible-but-wrong *"No parts on this invoice are available
  for credit."* Use **vendor-sourced** or inventory parts and it answers 200.

### T.8d Seeding a clean parts-only invoice (proven 2026-08-20) — the four things that bite

A **part sale** is the cleanest billable-parts shape: no labour, no shop supplies, one `Default`
line. `POST /api/part-sales {company_id}` → the id **is** a work-order id (`/work-orders/view/{id}`,
number `P-####`, rendered in grids as **`P9-####`** with the shop-id prefix — match on the digits).

1. **The company needs a CONTACT** or `POST /api/part-sales` answers *"Customer not found"*.
   `POST /api/contacts/create {company_id, first_name, last_name}`. Same trap as SV-8821.
2. **The org auto-applies its default fees/discounts to every new part sale** — here **+$50.52 net**
   on a $10.20 invoice, which makes any tax arithmetic unrecognisable. Strip them:
   read `work_order.adjustments`, then `POST /api/work-orders/adjustments/remove {adjustmentId,
   workOrderId}` → 204 each. **They come back when you edit parts, so strip them again immediately
   before invoicing.**
3. **The line starts `authorization_required`** and part actions refuse with *"This action can only
   be performed on the authorized lines."* → `POST /api/work-orders/lines/change-status {line_id,
   work_order_id, status:'authorized'}`.
4. **`part_source_type` is one of `inventory | vendor | found`** (`GET /api/work-orders/part/request-sources-list`).
   Use **`vendor`** — `found` needs no catalogue part and therefore breaks the credit screen (T.8c),
   and `inventory` needs a real bin allocation at the active location. Recipe:
   `make-request {line, work_order, description, quantity, part_source_type:'vendor', part_category_id}`
   → `change-request {id, …, vendor_id, part_number, cost, sell_price}`
   → `perform-request-status-action {part_request_id, action:'order'}` (creates + links the PO;
   a hand-built `POST /api/inventory/orders/create` leaves `part_request_id: null` and is useless)
   → **receive on the screen** (T.8) → `POST /api/invoices/create {work_order_id}`.

⚠️ **A vendor invoice number must be UNIQUE as well as ≤21 chars.** Reusing one returns
*"There is already invoice with number: …"*, which reads exactly like a receive failure.

⚠️ **Do not hand-build the `receive-requested-parts` body.** The screen sends ~25 fields per item;
a 5-field version returns **500**. Drive the screen (T.8) — it worked first time — or capture the
payload from it once and replay that.

### T.9 The Customer Invoice export carries PER-LINE TAX — this is where you reconcile

`GET /api/reporting/export/customer_invoice?report=customer_invoice&range=today` (§S.10) returns a
per-line row with **`ItemTaxCode`** and **`ItemTaxAmount`**. Summing `ItemTaxAmount` per `InvoiceNo`
is the cheapest exact reconciliation available anywhere in the app — it caught the invoice-total
tax split allocating its residual cent to individual lines (302.81 → 302.78 by shedding a cent from
three of thirteen lines). **The rendered invoice document does NOT print a per-line tax column**, so
the export is the only per-line tax surface. Header:

```
InvoiceNo,Customer,InvoiceDate,DueDate,Terms,Location,Memo,Item(Product/Service),ItemDescription,
ItemQuantity,ItemRate,ItemAmount,ItemTaxCode,ItemTaxAmount,"ShopView Products and Services"
```
⚠️ Amounts over 999 are **comma-formatted inside the CSV** (`2,081.59`) — strip commas before
`float()`, or a reconciliation script dies on the one row that matters.

### T.10 The tax arithmetic, as observed (both modes, all confirmed live)

Per **tax rate**, over the taxable base (labour + parts + taxable adjustments + shop supplies when the
tax model has shop supplies enabled):

- **line by line** — round each line's tax to the cent, then add up.
- **invoice total** — add the taxable lines first, round the tax once.
- **each rate is rounded on its own base**; the rate rows always sum to the invoice tax, in both modes.
- rounding is **half away from zero**.

Wire value for the setting is **`total_rounded`** — `invoice_total` and `total` both return
`400 "Invalid sales tax rounding method."` while the UI calls the option "Invoice total".
`GET /api/workplaces` reports it back as **`salesTaxRoundingMode`**.

---


### T.11 Labor rates (labour-types): seed at scale + count PAST a capped list (proven 2026-08-27, SV-9194)

**Endpoints** (API host `sv####api.qa.shopview.com`, org/workplace taken from the session):
- **List:** `GET /api/labour-types` → `{data:{collection[], pagination:{page,rowsPerPage:100,...}}}`. ⚠️ **HARD-CAPPED at 100 and IGNORES every pagination param** — `page`, `offset`, `limit`, `perPage`, `rowsPerPage` all return the same first 100. (This cap *is* the SV-9194 bug surface — the WO Labor Rate dropdown reads this endpoint.)
- **Create:** `POST /api/labour-types/create {name, labour_rate, is_default}` → **201**. Auto-assigns product/service **"Labor"** (`1e6f9231-…` on the shared org) and the session's workplace/org — no other fields needed. Empty-body probe names the 3 required fields.
- **Search:** `GET /api/labour-types?search=<term>` — **PRECISE substring match on name**, but ALSO caps at 100. No `/count` endpoint (404).

**Counting a list that caps at N and ignores paging (general trick, not just labor):** if `search` is precise, count with **prefix buckets whose maximum possible size ≤ N**. For rates named `ZZAUTOTEST WO Rate 034..300`: search `"...Rate 0"` (034-099, ≤66), `"...Rate 1"` (100-199, ≤100), `"...Rate 2"` (200-299, ≤100), `"...Rate 30"` (300+, small). Each bucket's max = the cap, so a returned count is unambiguous; sum them. This gave an exact 292→300 total when the list endpoint could only ever show 100.

**Seeding to an EXACT total (the reliable pattern):** get a trustworthy baseline while it is still under the cap (here 32) → create in a loop, but **trust only HTTP 201 as "created"** (curl code `0` = transient timeout, may or may not have written — verify, don't assume) → **re-count with the bucket trick, not the counter** → top up the shortfall with **fresh unique names** (continue the numbering, e.g. 301+) so you never collide, retrying transient `0`s up to 3× → re-count to confirm. Reached exactly 300 this way. Names tagged `ZZAUTOTEST` per the disposable-data rule.


### T.12 Vendor invoices, receive, split — reproduce a "one invoice across two POs" (proven 2026-08-27, SV-8910)

> Two sections used the name §T.12. The other one is now **§T.12-2** (Sign-in + QuickBooks scripts: where they live and how to fetch them (added 2026-12-09)). An older note saying "§T.12" may mean either.

**Where duplicate/vendor invoices are SEEN:** Parts → Vendors → click the vendor → **Unpaid Invoices** tab = route `/parts/vendor/{vendorId}/unpaid-invoices`. Columns: Date · Type · **No.** (invoice number) · Memo · **Total** · Balance · Status. Tick row checkboxes → a **"Totals selected"** footer sums them (this is how the doubling shows: a $300 invoice's two PO rows each reading $300 → footer $600). The `/parts/deliveries` route is the same data table (label "Vendor Invoices" in the Parts nav points at `/parts/deliveries`); the per-vendor Unpaid Invoices page is the cleaner evidence surface.

**Getting two POs under ONE vendor invoice (the reproduction):** same-vendor parts on the SAME work order **merge into one PO** — so two parts alone will NOT give two POs. You need the first PO **closed to new additions**: order part 1 (qty 2), **partially receive it (1 of 2)**, then **Split work order** the line → new WO; add part 2 (same vendor) on the new WO and order it → now a NEW PO. The new WO's receive screen groups both POs under the vendor into one block → receiving there is one submission spanning two POs. (`receive-view` returns `vendors[].purchaseOrders[].items[]` where each item's own `orderNumber` reveals the real PO.)

**Key endpoints:**
- Line create: `POST /api/work-orders/lines/create` — needs `{work_order_id, canned_line_id, status:'authorized', line_name, labour_type_id, labour_rate, tech_time, time_estimate}`; a bare `{work_order_id,canned_line_id,status}` **400s** with "Labor or fixed prices must be set." **The UI New Line dialog is more reliable** (`button_new_line` → `select_line_canned_line` type+pick → `checkbox_line_approved` → `button_save_add_line`/`button_save_close`).
- Authorize a line: `POST /api/work-orders/lines/change-status {work_order_id, line_ids:[...], status:'authorized'}` → 200. (A part order 400s "can only be performed on the authorized lines" until then.)
- Add part: `POST /api/work-orders/part/make-request {line, work_order, description, quantity, part_source_type:'vendor', part_number, price, part_category_id, vendor_id}` → 201.
- Order the part (create PO): `POST /api/work-orders/part/perform-request-status-action {part_request_id}` → 201, returns `data.orderId`.
- **Split work order (UI only):** on `/workorders/{WO}/lines`, hover `line_number_{L}`, click `line_checkbox_{L}`, click `button_line_bulk_action`, then click the **"Split work order" menu item TWICE** (the item itself arms red on the 1st click and the **menu stays open** — click the SAME item again to confirm; do NOT reopen the menu). URL redirects to the new WO.
- Receive screen: `/order/{PO}?receive=1&workOrderId={WO}` — controls `input_invoice_{PO}`, `input_cost_{itemId}`, `input_qty_{itemId}`, `input_tax_{PO}` (per-PO/block tax), `checkbox_item_{itemId}`, `button_receive_po_{PO}`. **Cost is entered at receive time** (order-item cost defaults to 0; button stays disabled until cost is set). An already-received item shows a locked `currency_text_cost_{itemId}` instead of an input. Submit calls `POST /api/orders/receive-requested-parts` with `{vendor_id, invoice_number, invoice_date, total, tax, items:[...]}`.

**Seed a CORE CHARGE for a receive:** `POST /api/work-orders/part/make-request` accepts `core_charge` + `is_core` on a **vendor**-source part → the receive screen then shows a separate "Core for <part>" line and the delivery total includes it (part $100 + core $25 = $125, recorded $125). An **inventory**-source cored part is drawn from stock and is NOT vendor-ordered (order returns no PO), so use the vendor path for a receivable core.

**Verify per-PO recording:** `GET /api/inventory/orders/{PO}` → `data.order.deliveries[]`, each with `invoice_number`, `total_price` (= its own part share **+ its own tax share**), and nested `items[]` (`total_cost`). Fixed = each delivery's `total_price` is its own share; the two sum to the true invoice. Broken (SV-8910) = both = the whole submission total. Tax per row = `total_price − sum(items.total_cost)`; the two tax shares sum exactly to the entered tax, larger PO carrying the larger share.

### T.13 Complete a WO to the invoice stage — the fast API/UI chain + the status enums (proven 2026-08-27, SV-9087)

When the WO completion settings are permissive (Work Orders settings tab: Require Approval / Require Mileage / Require Tech Story / Require Review / Require Receiving Parts all OFF), a WO drives to `Complete` in a few calls:
1. `POST /api/iam/change-location {workplace_id, workplace_timezone}` — scope to the workplace, or `/api/work-orders?limit=…` returns 0.
2. `POST /api/work-orders/create {company_id, vehicle_id, workplace_id, start_date, is_vehicle_here:true}` → `data.work_order_id`.
3. **Add a labor line via the UI New Line dialog** (`button_new_line` → `select_line_canned_line` type name → pick first `.q-menu .q-item` → `checkbox_line_approved` → `button_save_close`). Direct `POST /api/work-orders/lines/create` is unreliable: bare canned 400s "Labor or fixed prices must be set"; canned+`labour_type_id`+`labour_rate`+`line_name` 500s. Labour types (for rate): `GET /api/labour-types?limit=…` → `{id, name, rate}`.
4. **Complete the line:** `POST /api/work-orders/lines/change-status {line_id, work_order_id, status:'complete'}` → 200. **Valid line status = `complete`** (`completed`/`done`/`closed` → "Invalid parameter value").
5. **The WO auto-completes to `Complete` when its last line completes** — no separate WO call needed; `POST /api/work-orders/change-status {id, status:'complete'}` then 400s "Complete work order cannot change its status again." (Valid WO statuses probed: `complete`, `invoiced`, `in_progress`; `completed`/`review`/`done`/`closed` are rejected. WO change-status key is **`id`**, not `work_order_id`.)
6. Canned-lines list = `GET /api/work-orders/canned-lines?limit=…` (returns ids only; detail endpoints 404 — pick by adding via the UI dialog). Invoice-create = `POST /api/invoices/create {work_order_id, …}`.

**Invoice preview / draft = `GET /api/invoices/{wo}/details?includeDeclined=0` + `POST /api/work-orders/invoices/estimate`** (also `GET /api/invoices/{wo}/settings/view`). The Finance tab's `date_input_invoice_date` field is present even pre-create; **Create Invoice stays disabled until the draft preview renders** — if `/details` 500s, the preview area is blank behind red toasts ("Error fetching draft invoice details", "Error get invoice HTML") and Create Invoice never enables. When diagnosing a 500 there, prove whether it depends on `credit_term` by seeding canonical / mis-spelled / garbage terms (`POST /api/customers/change` with the full record + `credit_term`) and comparing — if all 500 identically it is a preview-infra issue, not the term. **The `/details` 500 was also traced to a missing customer CONTACT** — set one on the WO (or on the customer) and the preview renders.

**Reverse → re-invoice → change date (the SV-9087 reported flow, and how to drive it):** invoice menu `button_wo_invoice_menu` → `menu_item_reverse` → confirm; after reversal the WO returns to `Complete` and the finance draft's invoice-date field **defaults to today**. `Create Invoice` opens the **New Customer Payment** dialog directly (no "confirm create" dialog) and the invoice is created at that moment — close it with `button_close_payment_dialog`. To backdate: change `date_input_invoice_date` **before** clicking Create Invoice; the due date recomputes live from the credit term. A page reload resets the draft date to today, so set the date and create **without** reloading in between.

**⚠️ Test the customer's REAL data path, not just an API-seeded state (SV-9087, ties Standing Rule 66).** When a fix needs "bad" data (here a mis-spelled `credit_term` like `NET 30`), find HOW the customer actually produced it — the dev's root-cause note usually says. Here it is the **Contacts CSV import** (`Imports → Contacts`); the credit-term **dropdown only writes canonical values**, so a customer cannot type a bad term through the customer form. `POST /api/customers/change` reproduces the same stored state as a shortcut, but the airtight, question-answering reproduction is the **Contacts import** itself.

### Session resilience — recover after a container reprovision (budget-friendly)
`/tmp` is ephemeral: the MITM bridge, cookies, `state.json`, and every `/tmp/<slug>/` harness script are **gone** after a reprovision, and the local git checkout may be sitting on **another session's commit**. Recover cheaply: (1) `git fetch origin <branch>` then `git reset --hard origin/<branch>` — restores committed evidence + any committed scripts (git is the only durable store; commit evidence as you go so this works). (2) Restart the bridge (`node build/testing-tools/staging-bridge.mjs`), read its `BRIDGE_LISTENING` port into `bridgeport.txt`. (3) Rebuild `api.mjs` / `lib.mjs` from this playbook (they carry no secrets). (4) **Re-request fresh cookies from the user** — secrets are never committed and ~24h-lived. To recover a **deleted/edited Jira comment id**, re-fetch `getJiraIssue fields=["comment"]` before updating — an `addCommentToJiraIssue` update to a stale id returns `Can not find a comment for the id`.


### T.12-2 Sign-in + QuickBooks scripts: where they live and how to fetch them (added 2026-12-09)

These were made by another session on branch **`claude/test-execution-defects-cdrjsq`** and committed on 9 Dec 2026 (commit `7c5df9e4b`). On the QA lead's go-ahead they were **copied onto this branch the same day**:

- `build/testing-tools/signin_check.mjs`
- `build/testing-tools/qb_link_map.mjs`
- `build/testing-tools/qa-branch-boot.mjs`
- `build/testing-tools/ensure_bridge.sh`
- `build/bill-to/b05_qb_pick.mjs`
- `build/bill-to/b14_qb_host_invoices.mjs`
- `build/credit-terms/run66/qblib.mjs` (the two QuickBooks scripts import it)

They are **tools only**:
- The copies carry a one-line header saying where they came from.
- Their references to the other session's rule numbers were reworded into plain words.
- **Nothing in this session's rule book changed.**
- `ensure_bridge.sh` uses `build/atlassian-login/bridge.mjs`, which is already here and is identical on both branches.

**To get a newer version from that branch** (the fetch is slow; let it run in the background):

```
git fetch origin claude/test-execution-defects-cdrjsq
git show origin/claude/test-execution-defects-cdrjsq:build/testing-tools/signin_check.mjs > build/testing-tools/signin_check.mjs
# same pattern for the other six paths above; then re-add the header line and reword any "Rule NN" mentions
```

How to use them: **§BH** (the sign-in quick guide and the QuickBooks company map).
## §U — HOW TO UNBLOCK YOURSELF: the ladder, in order (the standing skill, not one project's trick)

### U.00 💰 THE COST CHECK — pick the harness before you build it (Standing Rule 63)

**Ask these three before any test run. They are free, and they decide the whole cost of the pass.**

1. **Is this an API-surface defect or a screen behaviour?** A wrong status code, an org-scoped
   not-found, a payload contract → **no browser at all**: no Chromium, no bridge, no screenshots.
   A dialog's arithmetic, a label, a control's presence → the browser is genuinely required.
   **Choosing the browser for an API defect is the single largest avoidable cost.**
2. **What is the cheapest check that could END this task?** *Is the fix deployed? Does a QA branch
   exist? Is the source current?* One HTTP call often ends it.
3. **How will each probe report?** **One verdict line, body truncated (~130 chars), `| head -N` on
   every command.** Never `cat` a file, never dump a JSON response, never bulk-download to grep.
   Ask the server for the shape instead — an empty POST returns the required-field list.

**Cheap never means less verified** — Rule 50 (exhaustive and exact) still binds. This saves
redundant *reads*, never a check, a case, a field or a row. Worked example of a whole ticket done
this way: `build/sv7760-reverse-payment-2026-08-26/FINDINGS.md` (~10 API calls, no browser).

### U.0 ⛔ THE PRE-ACTION CHECK — run this BEFORE the action, not after the mistake

**QA lead, 2026-08-20, verbatim:** *"SO keep on making your skills/rules/recipe/Playbook so that you go
through them for each action before performing that action so that you do not make similar mistakes."*
He said it because I **repeated an SV-8779 mistake on SV-8815 even though it was already written down**
— written down is worthless if it is only read afterwards. This checklist is the fix: **five questions,
about thirty seconds, before any app action.**

1. **Have I done this before?** `grep -in "<the action>" build/APP-ACTIONS-PLAYBOOK.md` — §R staging
   seed · §S staging specifics · §T per-ticket QA branches · §J TestRail · §K production · §M Figma.
   If there is a recipe, **use it verbatim**; do not re-derive it.
2. **⚠️ IS THERE MORE THAN ONE SURFACE FOR THIS ACTION, AND AM I ON THE ONE THE PRODUCT USES?**
   *This is the named trap. It has now cost two tickets.* Before driving a screen, confirm the product
   actually routes this object through it — start from the **object's own row/page** (the part row, the
   work-order line, the invoice) and follow the button the user would press. A stale route can still
   render, still enable its button, and still answer — with a 500.
   **Known instances: receiving a part** (part row's Receive → `receive-requested-parts` ✅ · the
   Deliveries / `/accept-delivery` screen ❌ — SV-8779 *and* SV-8815, see T.8) — **and the same class
   of thing on reads: `GET /api/invoices/{id}/view` is the issued invoice while
   `GET /api/invoices/{woId}/details` is a live re-price** (T.4).
3. **Whose state am I about to change, and is it disposable?** Per-ticket `sv####.qa` branch → no
   cleanup needed. Shared `app.staging` / `qb` / **production** → snapshot first, restore after.
   **TestRail and Jira are real** — nothing written without the QA lead's explicit go-ahead.
4. **What will I claim from this, and will I have the evidence?** If the outcome is a verdict, plan the
   **before AND after** capture now (§V) — a frozen record, real geometry, annotated. A replication
   without a screenshot taken *at the moment it reproduced* is an assertion, not evidence.
5. **Does what I have been asked to set up match what the ticket/spec actually requires?** If not, say
   so in one sentence and ask, before building it (Standing Rule 61).

**And the closing half of the same discipline:** the moment an action succeeds in a new way, the recipe
goes into this file **in the same session** — and when a recipe here turns out to be **wrong**, it is
**corrected, not appended to**. T.8 spent a day telling readers that receiving was broken with a
six-row "already ruled out" table; a confidently wrong recipe is worse than none, because it stops the
next person looking.

### U.0b THE HARNESS TRAPS — six that cost real time, each with its one-line fix

These are not product behaviour; they are ways the *tooling* wastes an hour. All hit on 2026-08-19/20.

| Trap | What you see | The fix |
|---|---|---|
| **`pkill -f <script>` kills YOUR OWN SHELL** | the command dies mid-way with exit **144**, and a heredoc that was supposed to write a file never wrote it — so the next run fails with `MODULE_NOT_FOUND` on a file you "just created" | the shell's own command line contains the script name, so `-f` matches it. Use a narrower pattern (`pkill -f "node fee_partrow"`), or better, **write files with the Write tool** instead of heredocs in a compound command |
| **…and its SECOND FORM: the pattern inside the HEREDOC THAT WRITES THE KILL SCRIPT** (found 2026-08-20, after the fix above was already written down) | exit **144** again, from a command whose only job was to *create* a `restart_bridge.sh` — because the pattern sat in the heredoc body, which is part of the caller's argv | `pgrep`/`pkill` match the **whole command line**, heredoc contents included. **Write the script with the Write tool** and assemble the pattern from pieces (`P1='staging-brid'; P2='ge.mjs'`) so it never appears literally in any argv |
| **`page.mouse.click` uses VIEWPORT coordinates, so a control below the fold is clicked at nothing** | the click "succeeds", **no request is sent at all**, and the stored value never changes — it looks exactly like the product failing to save. The dialog's **Save & Close** sat at y≈**1691** in a 1300-tall viewport | `scrollIntoView({block:'center'})` → **wait** → **RE-MEASURE** → click the new box; and assert `r.y>=0 && r.bottom<=innerHeight` first. Helper: `clickTestId()` in `build/sv8815-customer-credit-2026-08-20/tools/lib.mjs`, which throws rather than clicking blind. This nearly became a false report that the rounding setting does not persist |
| **A click that "worked" but changed nothing** | the next step reports the control is missing — on SV-8815 the part row's kebab "did not exist" because the line row had never actually expanded | **click, then PROVE the state changed** (find the part's own description in `document.body.innerText`), **and retry up to ~4 times.** It took 2 attempts every single run. Never let the next step assume the click landed |
| **Container restart kills the MITM bridge** | every `page.evaluate` fetch dies with `TypeError: Failed to fetch` | relaunch `staging-bridge.mjs`, read the **new** port from its `BRIDGE_LISTENING` line, and **rewrite `bridgeport.txt`** — the port rotates every restart. `/tmp` itself survives, cookies included |
| **A foreground browser run exceeds the 2-minute Bash default** | the command is killed at 2 min with nothing to show | pass an explicit `timeout` (up to 600000 ms) for foreground runs, or launch with `(… &)` and poll with an `until ! pgrep -f "node <script>"` loop. **`sleep N` chained after another command is blocked** — use the until-loop form |

---

**Standing rule already in CLAUDE.md: never stop at "a human must do this" or "this needs data
seeding".** §U is the *method* behind that rule, written down so it is executed the same way every
time instead of being reinvented. It was proven on 2026-08-19/20, where it turned two "impossible"
items into precisely-diagnosed ones in about an hour — after an earlier pass had wrongly reported one
of them as *"QuickBooks is not connected"*, which was **false**.

**Work the rungs in order. Do not skip to guessing payloads — that is rung 5, and it is the worst one.**

1. **READ WHAT THE SCREEN IS TELLING YOU.** The on-screen message, the tooltip, the validation text,
   the banner. *"Map a Fee item in Settings → QuickBooks"* named the entire gate, and its
   `data-test-id` (`banner_adjustment_mapping_guard`) was the string that unlocked everything else.
2. **ASK THE DOM WHAT EXISTS — never conclude "there is no button" from a screenshot.**
   `[...new Set([...document.querySelectorAll('[data-test-id]')].map(e=>e.getAttribute('data-test-id')))]`
   then filter by keyword. This is what found `button_work_order_nav_bar_menu`,
   `menu_item_add_adjustment` and `button_add_labor_adjustment_<lineId>` after a screenshot had
   suggested there was no fee control at all. **Controls also hide off-screen right, and inside
   right-click context menus** (see T.8 — Return is a context menu, and no amount of screenshotting
   finds it).
3. **CHECK WHETHER THE CONTROL IS DISABLED, AND WHY.** `{disabled, aria-disabled}` off the element
   distinguishes *"my click missed"* from *"the product is refusing"* — completely different problems.
   A disabled button with a banner above it is a **gate**, and a gate has a **condition**.
4. **READ THE DEPLOYED BUNDLE. This is the highest-yield rung and the most under-used.**
   Collect the chunk URLs the app actually loads (`page.on('response')` filtered to `.js`), fetch each
   with `credentials:'include'`, and grep for the message, the `data-test-id`, or the field name. It is
   *first-party source*: it gives the **exact endpoint**, the **exact field names** and the **exact
   boolean** that gates the control. Tonight it produced
   `bookkeeping/adjustment-item-mapping-status` → `{feeItemMapped, discountItemMapped}` (the whole
   answer), and the working `make-request` body whose fields are `work_order`/`line` and **not**
   `work_order_id`/`line_id`. **A lazily-loaded dialog's chunk only appears after you open the
   dialog — open it first, then collect.**
5. **ONLY NOW probe the endpoint** — empty/partial body, read the validation error, iterate. And treat
   what it says with suspicion: this API answered in **snake_case** about a body that actually wants
   **camelCase**, and answered **500** where the real problem was elsewhere entirely.
6. **CAPTURE THE UI'S OWN REQUEST AND REPLAY IT.** `page.on('request')` + `postData()`. If the replay
   fails identically, the payload is exonerated and the fault is server-side — which is a *finding*,
   not a blocker.
7. **RULE CAUSES OUT ONE AT A TIME, AND WRITE DOWN EACH ONE.** T.8's ruled-out table is worth more
   than the eventual fix, because the next person's instinct will be to re-test exactly those six
   things.
8. **SWITCH SURFACES.** UI ↔ API, and *route casing and spelling matter*: `/workorders/{id}/parts`
   errors while `/workorders/{id}/part-requests` works; `/api/vendors` 404s while
   `/api/parts-catalogue/vendors` returns 10.
9. **SEED IT YOURSELF** (Standing Rules 5/14) — a template, a tax model, a vendor assignment, a fresh
   staff, a work order. Creating an adjustment **template** took one call and no permission.
10. **ONLY THEN call it blocked** — and even then, deliver the *exact* gate, the *exact* condition, and
    **the one step that would clear it**, so a human spends a minute rather than an evening.

**THE TWO HONESTY RULES THAT GO WITH THIS LADDER:**

- **Never report a cause you inferred.** *"QuickBooks is not connected"* was inferred from a page that
  showed a Connect button; the status endpoint said **`quickBooksConnected: true`**. Read the state,
  don't read the decoration.
- **"Blocked" must name the gate.** *"Fees can't be added"* is useless. *"`feeItemMapped:false` from
  `GET /api/bookkeeping/adjustment-item-mapping-status`; map a Fee item under Settings → QuickBooks"*
  is actionable, and it is the same amount of typing.

### U.1 ⛔ NEVER CALL A ROUTE "NOT FOUND" UNTIL YOU HAVE DRIVEN THE SCREEN THAT USES IT (2026-09-10)

**THE RULE: the app always knows the route. Guessing an endpoint from its noun is rung 5; watching the
product ask for it is rung 0.** Before reporting that a document, export, print or download "has no
reachable endpoint", open the screen a real user would open, click the control, and capture the traffic:

```js
page.on('request', r => { if (/\/api\//.test(r.url())) console.log(r.method(), r.url(), (r.postData()||'').slice(0,200)); });
page.on('response', r => { if (/\/api\//.test(r.url())) console.log(r.status(), r.url()); });
```

**A route probed blind returns 404/405 and tells you nothing** — 404 means *"not that path"*, never
*"no such feature"*. One click on the real control gives the path, the query string, the exact id
parameter and the response content type, in one shot.

**THE INCIDENT, and it is mine.** On SV-9870 I found `GET /api/invoices/preview?invoice_id=…&type=pdf`
**by exactly this method** — driving the Finance tab and watching requests. Twenty minutes later I
needed the **credit-memo** document, probed `/api/credit-memos/{id}/preview`, `/print`, `/document` and
similar, collected 404s and 405s, and wrote the credit memo up as **"could not be verified"**. The QA
lead had to point me at the control himself — **Customers → the customer → Invoices tab → the "Print
credit memo" icon on the credit row** — and driving that screen revealed **`GET /api/credit-memos/{id}/pdf`**
immediately. **The technique had already worked once in the same session and I did not reach for it a
second time.** That is the failure this rung exists to prevent, and it is the one to check for first
whenever something feels blocked.

**THE GENERALISED FORM — say it to yourself before writing the word "blocked":**
*"Which technique has already worked in this session, and have I tried it on this problem?"* A method
that unlocked one screen almost always unlocks the next one; the reason it gets forgotten is that the
new problem **looks like a different kind of thing** (an invoice vs a credit memo) when it is the same
kind of thing wearing a different noun.

**AND ITS COROLLARY: if you cannot find the control, ask the DOM for it rather than looking harder at a
screenshot** (rung 2). The credit-memo control is a small icon button in a table row — invisible at
screenshot scale, obvious in a `data-test-id` dump.

**AND THE RULE THAT MAKES ALL OF IT COMPOUND (QA lead, 2026-08-19, verbatim):** *"once you learned
save it with you in your rules/playbook/skills/recipe and keep on upskilling yourself as you learn, I
do not want you to search for the same process from scratch again and again and spend hours to do that
repeatedly when you once have already found the right path to do it previously."*
So: **the moment a rung pays off, the recipe goes into this playbook in the same session** — endpoint,
payload, field names, `data-test-id`s, the gate, and what was ruled out. **Before starting anything
that smells familiar, grep this file first** (`§R` staging seed · `§S` staging specifics · `§T`
per-ticket QA branches · `§J` TestRail · `§M` Figma). Re-deriving a recipe that is already written
down is the failure this section exists to prevent.


---


### §U.0b addendum — the Technician login silently ran as Admin (2026-10-08, SV-10599)

`qa-session.mjs` `open()` always pressed `button_quick_login_admin`, so `open({quick:'tech'})` gave an **admin** session
with no error. Fixed: `open()` now takes `quick` (`'admin'` | `'tech'`) and presses `button_quick_login_${quick}`.
**Always prove who you are signed in as** before calling a result role-specific: read
`GET /api/iam/view-profile/` (`data.user.email`) and `GET /api/auth/me/fe-permissions` (`data.view_mode`, `tech` for
the Technician) inside the run, and print both with the verdict.

### §U.0b addendum — `pgrep -f` in an `until` loop matches its OWN shell (2026-09-28)

`until ! pgrep -f "node verify2.mjs" >/dev/null; do sleep 6; done` **never exits**: the
wrapper shell's own command line contains the string `node verify2.mjs`, so `pgrep -f`
finds itself. Two wrapper shells sat in that loop for ten minutes on SV-10179 and the
script they were gating never started.

Same family as the `pkill -f` trap above — a `-f` pattern is matched against every
process's full command line, including the one doing the matching.

**Fix: break the literal with a bracket class** so the pattern cannot match itself:

    until ! pgrep -f "node veri[f]y2.mjs" >/dev/null; do sleep 8; done

To clear one that is already stuck: `pgrep -af <pattern>` to read the PIDs, then
`kill <pid>` **by number**. Never `pkill -f`.

## §V — EVIDENCE THAT CANNOT BE CHALLENGED: building annotated exhibits for a Jira comment

The bar the QA lead set: *"i dont want any front end or backend developers to challenge me or bite me
or the client to say that its not fixed."* Everything below was learned by getting it wrong first on
2026-08-19 (see `build/LESSONS-2026-08-19.md`).

### V.0 PUT THE IMAGES IN AS REAL ATTACHMENTS — external media is unreliable (proven 2026-09-12)

**Do not embed evidence with ADF external media (`{"type":"media","attrs":{"type":"external","url":…}}`)
any more.** It worked on SV-8781/SV-8815 and then failed in the open on SV-9976/SV-9977: with 15 images
in one body, **some rendered and some showed "Something went wrong. We couldn't generate a preview for
this file."** — while every URL returned **HTTP 200 with `content-type: image/png`**, so the fault is
Atlassian's media fetcher, not the files, and curling the URLs does **not** prove the reader will see
them. **External media also fails in a DESCRIPTION far more often than in a comment** — SV-9976's
description showed an empty grey box where the image should be.

**The reliable path, and it is cheap:**

1. **Upload the PNGs as genuine Jira attachments** (cookies from `/tmp/atlassian/cookies.txt`, method
   `build/ATLASSIAN-JIRA-ACCESS-METHOD.md`):
   ```bash
   curl -s -b /tmp/atlassian/cookies.txt -H "X-Atlassian-Token: no-check" \
     -F "file=@06-service-order-table.png" -F "file=@EX7.png" \
     "https://shopview.atlassian.net/rest/api/3/issue/SV-9976/attachments"
   ```
   Multiple `-F file=@…` in one call works (15 uploaded in a single request).
2. **Write the comment in WIKI MARKUP through the v2 API** — Jira converts it server-side into real
   `{"type":"media","attrs":{"type":"file","id":"<uuid>"…}}` nodes:
   ```bash
   curl -s -X PUT -b /tmp/atlassian/cookies.txt -H "Content-Type: application/json" \
     -H "X-Atlassian-Token: no-check" -d @body.json \
     "https://shopview.atlassian.net/rest/api/2/issue/SV-9977/comment/76394"
   ```
   `{"body": "h4. 1. Heading\n\n!01-file.png|width=900,height=934!\n\n_caption_"}` — POST to
   `/rest/api/2/issue/{key}/comment` for a new one, PUT with the comment id to update in place.
   The same works for the description: `PUT /rest/api/2/issue/{key}` with
   `{"fields":{"description":"<wiki>"}}` → 204.
3. **ALWAYS pass BOTH `width` and `height`.** `!file.png!` alone renders a **200×183 thumbnail** (too
   small to read), and `|width=900!` alone leaves height at 183 so the picture is **squashed**. Compute
   `height = round(900 * h / w)` from the real image and pass `width=900,height=<that>`.
4. **Verify by reading the comment back in ADF** (`GET /rest/api/3/issue/{key}/comment/{id}`) and
   counting `mediaSingle` nodes and their `attrs` — `"type":"file"` with a uuid `id` means a real
   attachment; `"type":"external"` means it is still the unreliable kind.

Wiki-markup cheatsheet for these bodies: `h3.`/`h4.` headings · `*bold*` · `_italic_` · `{{code}}` ·
`----` horizontal rule · `{panel:bgColor=#e3fcef}…{panel}` for the green verdict box · tables as
`||Header||Header||` then `|cell|cell|`.

### V.1 Screenshot a FROZEN state, never a live one

**A ShopView work order that has not been invoiced RE-PRICES against its location's current settings.**
Screenshot one of those as proof of a tax figure and the number changes the moment anybody edits the
location — the reviewer clicks your link, sees something else, and the whole report is suspect.
**Invoice the work order first.** An issued invoice keeps its own frozen tax snapshot.

Corollary, and it bites specifically on OLD records: the work order's **Financial Info panel
recomputes**, while the **issued invoice document** is frozen. On a Feb-2025 invoice the panel read
`2,833.11 / 2,974.77` and the invoice read `2,833.13 / 2,974.79`. **For any pre-existing invoice,
annotate the invoice DOCUMENT, not the panel** — and if the panel is visible in the shot, explain it in
the caption before a reviewer "finds" it.

### V.2 Drive annotations from REAL geometry

```js
el.getBoundingClientRect()   // -> {x,y,w,h} per target, saved to JSON alongside the .png
```
Capture the boxes in the same page visit as the screenshot, write them to a sidecar JSON, and generate
the annotation spec from that file. **Never estimate coordinates off a scaled screenshot** — it works
until it silently doesn't.

Two ways to find targets: `[data-test-id^="item_label_"]` + `item_value_<k>` for the Financial Info
panel (gives label box, value box and a full-row box), and an exact-innerText walk over leaf elements
for anything in the rendered invoice document.

⚠️ **A LAYOUT SHIFTS BETWEEN STATES — capture geometry PER STATE, never reuse one state's boxes on
another panel (learned SV-9087 2026-08-27).** A composite that stacks the SAME screen in several states
(e.g. Complete → Invoiced → Reversed → Invoiced) is the trap: the finance tab's **INVOICED** state has no
"Estimate/Invoice" toggle row, so the rendered invoice document — and its `Invoice Date:` / `Due date:`
lines — sits **~40px HIGHER** than in the **draft/Complete** state. Measured live: invoiced-layout dates
at `y≈223–265`, draft-layout dates `~40px lower`; status badge `y≈134` in both. A single fixed box drawn
for all panels landed correctly on the draft panels and **below the dates on the invoiced panels** — the
QA lead caught it. Fix: measure `getBoundingClientRect` in **each** state (or at least once per distinct
layout) and use per-layout coordinates; then **re-read the finished composite before delivering** to
confirm every box actually rings its target.

### V.3 ⚠️ `fullPage` does NOT reach an inner scroll container

The invoice document lives in an inner scroller. Its rect can read `y≈2874` while
`document.documentElement.scrollHeight` is only `1300` — so a `fullPage: true` screenshot ends long
before the target and every box lands off-image. **`scrollIntoView({block:'center'})` the target, wait,
RE-READ the rects, then take a viewport screenshot.**

### V.4 Label placement rules (all three were learned by covering the evidence)

- Put labels in **empty space** — for the WO screen that is the column to the right of the Financial
  Info panel (x ≈ 430+); for the invoice document it is the gap to its left (x ≈ 470–600).
- **Spread by index**, not by target y: `ly = anchor + i*52..64`. Document rows can be **19px** apart
  while a label box is ~36px tall, so anchoring a label to its own row guarantees overlap.
- **Tight box padding (2px) when rows are close**, or adjacent boxes merge into one unreadable blob.
- **When targets are only ~15px apart, draw ONE box around the whole block and label it once.** Three
  boxes 15px apart overlap each other and the leaders tangle; a single box round the totals block with
  the figures spelled out in the label reads instantly.
- ⚠️ **The leader must leave the label from the edge that FACES the box.** `annotate.py` used to always
  draw from the label's right edge, so a label placed to the **right** of its value drew the line back
  **through its own text** and every caption came out looking struck through — on an exhibit whose
  entire job was to show numbers clearly. **Fixed 2026-08-20**; it now picks left/right/vertical from
  the label's position. If you copy an older annotate.py, copy this fix with it.

### V.5 Check the geometry automatically, THEN look at the images

Two steps, and both are needed. First run the collision guard —
`build/sv8815-sales-tax-rounding-2026-08-19/check-annotations.py <annspec.json>` — which reproduces
annotate.py's own label maths and fails the build if any label covers the value it points at or
another label. That catches the commonest defect across every exhibit in one second.

Then **still open the images**. The guard cannot see a box drawn off-image (V.3), a caption that
contradicts what is on screen, a label pointing at the wrong row, **or a leader line drawn through
its own label** — the guard passed all five exhibits on 2026-08-20 while every label was struck
through by its own arrow, because the guard checks label/box *rectangles* and not the *line*. **The
guard is a filter, never the sign-off. Look at every image you are about to publish.**

### V.6 The generator

`build/sv8769-8814-invoice-rebuild-2026-08-10/annotate.py` — spec-driven (`src`, `dst`, `banner`,
`bannercol`, `boxes[{x,y,w,h,color,label,lx,ly}]`, `caption`). It draws the box, a white-backed label
and a connector line, adds a coloured header band, and **sizes the caption strip to the number of
lines** (a clipped caption is a wasted exhibit). Fonts: `/usr/share/fonts/truetype/dejavu/`.

### V.7 Getting them into Jira

**INLINE-IMAGE FALLBACK LADDER (use in order; fall through the moment one fails to render):**
1. **External media, ONE combined image**, media node carrying `width`/`height`/`localId` (below). Cheapest;
   works on an MCP-only session. Read the description back and eyeball it in Jira — external fetch is flaky.
2. **Still "Preview unavailable"? → REAL JIRA ATTACHMENTS (the reliable fix, proven 2026-09-09 SV-9848).**
   Needs direct REST auth the MCP lacks, so log in via `build/atlassian-login/` (the account has **no
   email-OTP** — `login.mjs` now clicks through the "Security review" interstitial), then upload with
   `curl -F` and set the description via **REST v2 wiki markup** `!file.png|width=900!`. Details below.
3. **No creds available? → hand the user the combined PNG** (`SendUserFile`) to drop on the ticket manually,
   and ask for an Atlassian API token or cookies so the next one uses step 2.

The Atlassian MCP has no attachment upload. Commit the PNGs and embed as **ADF external media** —
this repo is public, so `raw.githubusercontent.com/<owner>/<repo>/<branch>/<path>.png` returns 200.
**`curl -o /dev/null -w "%{http_code}"` every URL before posting.** Full comment format (status first
line, table, inline images, rule, technical detail last) is in CLAUDE.md.

**⚠️ EVERY external-media node MUST carry `width`, `height` AND a `localId` — or Jira shows
"Preview unavailable" (proven 2026-09-09, SV-9848).** The image renders inline (in the **description**
and in comments alike) ONLY when the `media` node is
`{"type":"media","attrs":{"type":"external","url":"<raw>","width":<intrinsic px>,"height":<intrinsic px>,"localId":"<12 hex>"}}`.
Omitting them (sending `width:null, height:null, localId:null`) makes Jira unable to size the external
media, and it renders as a grey **"Preview unavailable"** box even though the raw URL is a valid 200 PNG.
**Read `width`/`height` from the actual file** (`PIL.Image.open(f).size`) — do not guess — and give each
node a fresh `localId` (`secrets.token_hex(6)`). Diagnosis: the working SV-9705 description (2026-09-04)
stored `…&localId=57a72acf53ae&…&height=1797&…&width=1300&…&type=external`, while the failing SV-9848
first attempt stored `localId=null&height=null&width=null`; the ONLY difference was those three attrs.
**Inline images belong in the ticket DESCRIPTION** (QA-lead standing preference 2026-09-09), not shoved
into a comment — the description path works fine once width/height/localId are present. Always **read the
description back** (`responseContentFormat:"adf"`, or the returned markdown's blob URL) and confirm each
image's blob carries a non-null `width`/`height`/`localId` before calling it done.

**⚠️ MULTIPLE external-media images render INTERMITTENTLY — prefer ONE combined image (SV-9848,
2026-09-09).** Even with width/height/localId correct, Jira's media service fetches each external URL
lazily and **some come back "Preview unavailable" while others on the same ticket render** (observed:
2 of 4 failed, the 3rd rendered). The reliable-looking older tickets (e.g. SV-9705) each carried **ONE
combined image**, not several. So **stack the exhibits into a single PNG** (labelled section headers +
each annotated crop) with PIL and embed that ONE `media` node. Fewer external fetches = fewer failures.
**THE FULLY RELIABLE ROUTE IS A REAL JIRA ATTACHMENT** (§ "INLINE IMAGES … proven 2026-08-04": upload via
`POST /rest/api/3/issue/{KEY}/attachments`, then wiki-markup `!file.png|width=…!` through REST v2) —
Jira then HOSTS the image, no external fetch, always renders. **But that needs DIRECT REST auth to
`shopview.atlassian.net`** (an API token for Basic auth, or session cookies), which the **Atlassian MCP
does NOT provide** — the MCP is a proxied gateway (`api.anthropic…`) with no extractable token, and it has
no attachment-upload tool. So on an MCP-only session: use the ONE-combined-image external-media approach;
if it still won't render, ASK the user for an Atlassian API token or fresh atlassian.net cookies (keep in
`/tmp`, never commit) and switch to the attachment route.

**✅ THE ATTACHMENT ROUTE, PROVEN AGAIN 2026-09-09 (SV-9848) — this is the fix when external media is
flaky.** External media stayed intermittent even as one combined image, so we did the real-attachment
route end to end: **(1)** browser login via `build/atlassian-login/{bridge,login}.mjs` — note this
account has **no email-OTP MFA**; after the password it shows an Atlassian **"Security review"**
interstitial with **"Continue without two-step verification"**. The committed `login.mjs` does not click
it (it only handles the 6-box OTP), so it captured no session and errored on a cross-origin `/myself`
fetch. A one-off `/tmp/atlassian/login2.mjs` that, after the password, loops clicking any of
`Continue without two-step verification` / `Remind me later` / `Skip for now` / `Not now` until the URL
returns to `shopview.atlassian.net` captured `cloud.session.token` (20 cookies) — **worth folding into
`login.mjs`.** **(2)** `curl -F file=@… POST /rest/api/3/issue/{KEY}/attachments` (headers
`X-Atlassian-Token: no-check` + `Origin`/`Referer`), each returned `id`/`size` verified byte-equal to the
source. **(3)** `PUT /rest/api/2/issue/{KEY}` (REST **v2**, wiki-markup string) with the description body
embedding each image by filename: `!ex1-….png|width=900!`. **(4)** verified inline for real:
`GET /rest/api/3/issue/{KEY}?expand=renderedFields` → 4 `mediaSingle`/`media` ADF nodes **and** 4
`<img src=".../rest/api/3/attachment/content/<id>">` in the rendered HTML. Jira now HOSTS the images —
no external fetch, always renders. Wiki-markup gotcha: `*bold*` at line-start is read as a bullet, so put
the `*Expected:*` / `*Actual:*` labels **inside a `* ` bullet** (`* *Expected:* …`) rather than bare at
column 0.

### V.8 The exhibit set that closes the arguments

One exhibit per challenge a reviewer could actually make, each captioned with the work-order number and
the build marker:

| Challenge | The exhibit that answers it |
|---|---|
| "the setting isn't there / has no warning" | the settings dialog, default **and** new value, banner boxed |
| "you didn't check the real reported case" | the actual reported invoice's figures, both modes |
| "the tax just goes down" | the case that goes **up** a cent, beside the one that goes down |
| "you only looked at the total" | the **per-rate breakdown** moving while the total stays identical |
| "old invoices moved" | a years-old **issued invoice** after the config was changed underneath it |
| "it leaves a cent behind" | a full payment closing to **exactly $0.00** |
| "it's an org-wide switch" | two locations, same subtotal, different tax |

### V.9 BUILD THE COMMENT WITH A SCRIPT, NEVER BY RETYPING (proven 2026-08-20, SV-8815)

A QA comment for a passed ticket runs to ~50 KB of ADF with 19 images and three tables. **Typing any of
it twice is how a figure drifts**, and a drifted figure in a public comment is the one thing that lets a
developer dismiss the whole thing. So:

1. **Generate the ADF from a committed script** — `evidence/build_single.py` on SV-8815 is the pattern:
   tiny helpers (`t()` text+marks, `p()`, `h()`, `tbl()`, `img()`, `blist()`, `olist()`), then the
   document assembled as a Python list. It regenerates byte-for-byte, so a late edit is a one-line change.
2. **LIFT reusable content out of the previous comment's ADF rather than retyping it.** Walk the stored
   ADF, pull the tables out as row arrays and the captions out as the `em` paragraph that follows each
   `mediaSingle`, and feed them straight back in. On SV-8815 that carried an AC table, an
   open-questions table, **30 check rows and 14 captions** across with zero transcription risk.
3. **TONE-GATE the rendered text before posting.** Flatten the ADF to plain text and grep for words that
   must not appear — for a QA result: `wrong`, `correction`, `mistake`, `I was`, `apolog`, `withdraw`,
   `provisional`. Any hit gets read in context and either justified or removed. *(On SV-8815 the only
   hit was "the wrong location's tax", a legitimate technical phrase.)*
4. **`curl` every image URL for a 200** before the write, and **re-read the build marker** at that moment
   (Rule 59).
5. **READ THE COMMENT BACK from Jira and check the structure**, not just that the POST returned 201:
   media-node **count AND order**, table row counts, the first line of text, and a handful of content
   probes. The write response echoes what you sent; only a re-read proves what was stored.

⚠️ **`getJiraIssue` with `fields:["comment"]` blows the token cap on a ticket with big comments.** The
result gets written to a file instead — parse that with `python3`/`jq` rather than retrying the call.

### V.10 ONE COMPLETE COMMENT BEATS A CHAIN OF CORRECTIONS (QA lead's ruling, 2026-08-20)

Verbatim: *"Just post one new complete comment and I will delete the older comments. No need to add
multiple comments like we did."* And on its tone: *"do not post it as you were wrong before and right
now etc. Just post a comment which with all the evidences proves that why this ticket is QA passed and
with all annotated screenshots etc like a professional Jira comment for a QA passed ticket."*

**So when findings change after a comment is posted, do NOT stack a correction comment on top.** Rebuild
**one standalone comment** that carries the whole result — every check, every exhibit, the current
conclusions — so the QA lead can delete the earlier ones and be left with a single clean record.

**And the tone rule, which matters more than it looks:** a QA comment states **the result**, not the
tester's journey to it. The PO and the developers need to know what was tested and what it showed. A
"I said X, actually Y" narrative makes the reader discount everything around it and buries the verdict.
**Keep the self-review in `LESSONS-*.md` and this playbook, where it does its job; keep Jira for the
finding.** *(This does not license hiding a defect or overstating a pass — the two genuine gaps and the
open question for the developer were all stated plainly in that same comment.)*

---

## §W — THE NAVIGATION MAP: routes, controls, and the ones that lie (consolidated 2026-08-20)

**Purpose: stop hunting.** Everything below was observed live. Read this before opening a screen —
looking a route up here takes seconds; rediscovering it has repeatedly taken an hour.
**Every `data-test-id` is quoted exactly as the build renders it.**

### W.1 Routes that work, and the ones that look right but do not

| To reach | Route | Notes |
|---|---|---|
| work order lines | `/workorders/{id}/lines` | the main working surface |
| work order finance panel | `/workorders/{id}/finance` | the tester-facing **Financial Info** figures |
| work order parts | `/workorders/{id}/part-requests` | ⚠️ **`/workorders/{id}/parts` renders an error page** |
| purchase order list | `/parts/orders` | ✅ **every "Ordered" row carries its own `Receive` LINK** whose href is `/order/{poId}?receive=1` — this is a real user route into receiving |
| a received vendor invoice | `/parts/delivery/{deliveryId}` | read-only (`delivery_page_view`, `button_edit_delivery`) — reached by clicking a Vendor Invoices row; **no receive action here** |
| admin locations | `/administration/locations` | rows carry `button_edit_workplace`; the dialog is `dialog_base` / `dialog_title` / `button_close_dialog` / **`button_save_workplace`** |
| **returns + credits** | `/parts/returns` | tabs `tab_returns` / `tab_credits` |
| process a return into a credit | `/parts/confirm-return?ids=<returnRequestId>&isManualReturn=0` | reached by the Receive Credit button |
| receive a work-order part | `/order/{poId}?receive=1&returnTo=WorkOrder&returnId=…&vendorIds=…` | ✅ **the live receive path** |
| vendor invoices | `/parts/deliveries` | ⚠️ titled *Vendor Invoices*; its receive screen is the DEAD one |
| ❌ dead | `/accept-delivery/{orderId}` | renders and its button enables, but the save 500s — **not the product's path** (§T.8) |
| ❌ dead | `/parts/credits` | *"Looks like this page took a coffee break… permanently"* — the Credits **tab** on `/parts/returns` is the real one |
| ❌ dead | `/administration/bookkeeping` | use `/administration/quickbooks` |
| admin tabs | `/administration/{settings,locations,taxes,quickbooks,…}` | left nav ids are `link_<name>_tab` — e.g. `link_locations_tab`, `link_taxes_tab`, `link_quickbooks_tab`, `link_adjustment_templates_tab` (that last one is the **Fees & Discounts** page) |
| **a customer's invoices — and the CUSTOMER CREDIT** | `/customers/{companyId}/invoices` | tick one row → `button_issue_credit_customer` → the Issue Credit dialog (**§T.8c**). Sibling tabs: `work-orders`, `part-sales`, `contacts`, `vehicles`, `notes`, `payments`, `deposits`, `default-adjustments` |
| ❌ dead | `/customers/{id}/part-sales-credits` and `/customers/{id}/unpaid-invoices` | both **redirect** to `CustomerInvoicesTab` — not separate screens |
| ❌ **NOT the customer credit** | `/parts/create-credit` | despite the name, this is the **vendor** credit form (`create_credit_vendor`, `button_post_credit`) — §T.8b |

### W.2 Controls by the action you want

| Action | Control |
|---|---|
| work-order menu | `button_work_order_nav_bar_menu` → `menu_item_audit_log` · `menu_item_timesheets` · `menu_item_add_adjustment` · `menu_item_delete_work_order` |
| expand a line | `button_line_expand_{lineId}` — ⚠️ **verify it expanded, and retry** (§U.0b) |
| a part row's menu | `button_requested_part_context_menu_{partRequestId}_line_{lineId}` → *Move* · *Add Part Fee / Discount* (`menu_item_add_adjustment_part_{partRequestId}`) |
| receive a part | `button_part_request_action` on the part row (renders as **Receive**) |
| the receive form | `input_invoice_{poId}` · `input_qty_{itemId}` · `button_receive_po_{poId}` |
| line-level labour adjustment | `button_add_labor_adjustment_{lineId}` |
| the fee/discount dialog | `dialog_adjustment` — `select_adjustment_template` · `input_adjustment_name` · `select_adjustment_type` · `select_adjustment_calc_type` · `input_adjustment_percent` · `input_adjustment_max_cap` · `select_adjustment_taxable` · `text_adjustment_taxable_note` · `adjustment_preview` · `button_add_adjustment` · `banner_adjustment_mapping_guard` |
| returns list row | `return_request_checkbox_{id}` · `link_return_work_order_{id}` · `button_manual_return_actions_{id}` · `button_create_return` · `button_receive_credit` (appears once a row is ticked) |
| process-return form | `select_vendor` · `input_packaging_slip` · `input_credit_memo_number` · `date_input_` · `input_received_quantity_0` · **`input_base` ×2 (restocking fee AND tax — disambiguate by label context)** · `input_return_note` · `button_post_credit` |
| financial info rows | `item_label_<Name>` / `item_value_<Name>` — the reliable way to read Parts · Labor · Shop Supplies · Subtotal · `<tax name>` · Total · Balance |
| change location | `profile_menu_button` → `select_location` (click its **right edge** to open the dropdown) |
| dev quick login | `button_quick_login_admin` on `/login` |
| the sales-tax rounding field | ⚠️ **`select_sales_tax_rounding_mode`** — *with* the `_mode` suffix. Guessing `select_sales_tax_rounding` finds nothing and looks like the field is absent. Its warning banner is `banner_sales_tax_rounding_changed`; open the dropdown by clicking the field's **right edge** |
| purchase-order list controls | `checkbox_select_order_{orderId}` · `button_receive` (bulk, appears on selection) · `button_new_po` · `button_column_selection` · and the per-row `Receive` **anchor** (no test id — find it by its `Receive` text and read its `href`) |
| the receive screen's other fields | `link_receive_work_order` · `select_assign_vendor_{poId}` · `date_input_invoice_date_{poId}` · `input_sell_{itemId}` · `input_tax_{poId}` · `input_note_{poId}` · `currency_text_subtotal_{poId}` · `checkbox_item_{itemId}` · `button_back_to_purchase_orders` |
| **the customer-credit dialog** | `checkbox_credit_memo_type_parts` · `radio_credit_memo_outcome_hold` / `..._refund` · `input_credit_memo_reason` (**required** — submit stays disabled without it) · `date_input_credit_memo_date` · `select_credit_memo_payment_method` · `table_parts_return` · per row `checkbox_select_parts_{partId}` (⚠️ **starts TICKED — clicking DESELECTS**) · `input_parts_return_quantity_{partId}` · `input_parts_return_restocking_fee_{partId}` · `currency_text_parts_return_total_{partId}` · totals `currency_text_parts_return_{subtotal,tax,total}` · **`button_confirm_dialog`** = the dialog's *Issue Credit* (⚠️ the page header has a button with the **same visible text** — matching on text hits the wrong one and posts nothing) |

### W.3 Reads that lie, and what to read instead

| Do not trust | Trust |
|---|---|
| `GET /api/invoices/{workOrderId}/details` — a **live re-price** | `GET /api/invoices/{invoiceId}/view` — the frozen issued invoice |
| the **Financial Info** panel on an invoiced work order | the issued invoice document (`/api/invoices/preview?invoice_id=…&type=html`). After a part return the panel shows a **reduced subtotal with the invoiced tax**, so its Total matches neither; **Balance** is the reliable field |
| `quickBooksConnected: true` from `adjustment-item-mapping-status` | `products-and-services` (400 = not configured) **+** `integration` (an unused OAuth URL) **+** the admin page. Three signals beat one boolean (§T.7) |
| a route rendering | whether the **product** drives this object through it (§U.0 question 2) |
| the `workplace_id` you sent to `POST /api/work-orders/create` | the session's **active location** — it wins (§T.1) |

### W.4 Limits and shapes worth not re-learning

- vendor **invoice number: 21 characters max** — over that it is rejected and looks like a receive failure.
- `POST /api/work-orders/part/make-request` → fields are **`work_order`** and **`line`**, not `…_id`.
- `POST /api/work-orders/part/make-return-request` → `part_id` is the **part object's** id from
  `GET /api/work-orders/lines/{WO}` → `collection[].parts[].id`, and **`return_reason` is required**.
- sales-tax rounding wire value is **`total_rounded`** (`invoice_total` / `total` → 400); read back as
  `salesTaxRoundingMode`.
- a vendor credit is taxed at **`workplace_tax`** on the part's **cost** — unrelated to the sales-tax model.
- ⚠️ **CORRECTED 2026-08-20** — the old note *"`POST /api/credit-memos` takes `customer_account_id` +
  `amount` only — no tax, no lines"* is **WRONG**, and it was written from a probe rather than from the
  screen. What the Issue Credit dialog actually posts:
  `{customerAccountId, amount, reason, originKind:"invoice", originInvoiceId, originDate,
  lineItems:[{partNumber, description, quantity, sellPrice, restockingFee, taxAmount,
  originatingInvoiceLineId}]}` → **201** `{creditMemoId, creditNumber:"CM-####", totalAmount (CENTS),
  openBalance, status:"open"}`. **Per-line tax is central to it** — it is the whole SV-8815 customer
  side. *Lesson: a shape learned by probing an endpoint is a guess about the product; capture what the
  screen sends.*
- `POST /api/work-orders/parts/calculate-tax` → `{items:[{workOrderPartId, quantity}]}` returns
  `totalTaxAmount` in **dollars** but per-item `taxAmount` in **CENTS**. Mixed units in one response.
- `GET /api/part-sales/{id}/list-credit-available-parts` wants the **INVOICE id**, not the part-sale id
  (part-sale id → 400 `{"invoiceId":"Not found"}`), returns `[]` for unreceived parts, and **500s for a
  part with no catalogue entry**.
- part-sale / work-order numbers render in grids with a **shop-id prefix**: API `P-1345` displays as
  **`P9-1345`**. Match on the digits, never the whole string.
- `list-unpaid-transaction` nests its rows one level deeper than the siblings:
  `data.response.collection[]`.
- Quasar: click by `boundingBox()` centre via `page.mouse.click`, not Playwright actionability clicks —
  **and scroll it into the viewport first, then re-measure** (§U.0b).

### W.5 PROVE UI REACHABILITY before you call a failure user-facing — or harmless (proven 2026-08-20)

**The question that decides whether a broken endpoint is a defect: can a user get there by CLICKING?**
An end user never types a URL. So a 500 on a route nothing links to is not a customer-facing defect —
and a 500 on a route every list row links to is a serious one. **Both claims need the same test, and
neither may be asserted without it.** I had described `/accept-delivery` as "not reachable in normal
use" from having reached it by typing the URL, which proves nothing either way.

**THE METHOD — enumerate the click-paths, do not click blindly:**

1. **Seed the object in the state that offers the action** (here: a part `Ordered` but not received —
   otherwise the row shows nothing to click and you learn nothing).
2. **READ THE `href` OF EVERY CANDIDATE LINK RATHER THAN CLICKING IT.** One `page.evaluate` over
   `document.querySelectorAll('a')`, filtered by the link's own text, gives you every destination at
   once — 30 rows answered in one call. Clicking each would take an hour and tell you less.
   ```js
   [...document.querySelectorAll('a')].filter(a=>a.innerText.trim()==='Receive')
     .map(a=>({href:a.getAttribute('href'), row:a.closest('tr').innerText.slice(0,80)}))
   ```
3. **Walk every menu that could offer it** — the object's own row, the list page, the sibling list
   pages (`Parts > Deliveries` looked like a receive route and turned out to be read-only).
4. **Then click one for real and watch the network**, to confirm the destination's save is the working
   call and not the failing one.
5. **State the result as a count, not an impression**: *"all 30 Receive links point at X"* is
   checkable; *"the UI uses X"* is not.

**Verdict wording that follows from it:** reachable-and-broken → **a defect, raise it**;
unreachable-and-broken → *"recorded for information; there is no click-path to it"*, and say how you
established that. **Never the phrase "not reachable in normal use" without the enumeration behind it.**

### W.6 THE END-USER PATH IS ITS OWN CHECK — drive the FEATURE by hand even when the scaffolding is API

Driving setup by API is a legitimate speed trade-off on a long run; **driving the thing under test by
API is a coverage gap**, because the screen is where the customer lives and the screen can send a
different payload than you do. Split it explicitly:

- **By hand, always:** the setting/control the ticket is about — open the dialog, read the options,
  click the value, observe any banner, press **Save**, confirm it survives a reopen **and a hard
  reload**, and then **carry that saved state through to the outcome** (on SV-8815: dialog-set
  "Invoice total" → invoice billed 2.71 where the default bills 2.70). That last step is the one that
  proves the UI's save reaches the calculation.
- **By API, fine:** creating work orders and lines, completing, invoicing, payments, and repeating a
  pinned case dozens of times.
- **Then SAY WHICH WAS WHICH in the report** (CLAUDE.md deliverable convention) — a reader who assumes
  everything was clicked, and a reader who assumes everything was scripted, both draw wrong
  conclusions about coverage.

## §X — Part Sales: create, add part, order, receive, return, invoice (proven 2026-09-03, SV-6295)
**WHY THIS IS HERE (lesson — do not repeat):** I burned a lot of time "failing to seed a Part Sale."
Two root causes, both simple: **(1) WRONG DETAIL ROUTE.** A Part Sale opens at
`/parts/part-sale/{id}/part-requests` — NOT `/part-sales/{id}` (that path renders the app's error
page: "in the shop indefinitely" / "totaled"). The part-sales LIST is `/part-sales` but the DETAIL
lives under `/parts/part-sale/{id}/...`. **(2) EMPTY API-CREATED PS HAS NO LINE.**
`POST /api/part-sales {company_id}` → `{data:[{id}]}` creates an EMPTY Part Sale with **no Default
line**, so `POST /api/work-orders/part/make-request` (which requires a `line`) fails. The Default
line is created by the UI **Add Part** flow. So either drive the UI to add the first part, or accept
that a fresh API PS needs its line seeded first.

**UI CREATE FLOW (simplest — user-confirmed):** Parts → Part Sales → New Part Sale → pick a Customer
from the dropdown → **Save** → the Add-Part modal opens automatically (or click **Add Part**) → fill
Part Number, Description, Quantity, keep **Source = vendor**, pick the **Vendor**, fill Cost (+ Core
if needed), blur, **Save & Close** → the part shows status **Quoted** → click the green **Authorize**
button → the per-part **Order** button appears → Order → part becomes **Awaiting** (ordered).

**ENDPOINTS (all proven live):**
- Part Sale detail data (same as WO): `GET /api/work-orders/{psId}/parts/list-requests-by-line`.
- Authorize the part for ordering (green Authorize btn): `POST /api/work-orders/lines/change-status
  {line_id, status:"authorized", workOrderId:psId}` → part Quoted → **Auth to order**.
- Order the part (per-part "Order" btn): `POST /api/work-orders/part/perform-request-status-action
  {part_request_id, workOrderId:psId, sellPrice}` → creates the PO, part → **Awaiting** (gets order_id).
- Receive (same as WO): the per-AWAITING-row **Receive** button opens
  `/order/{orderId}?receive=1&workOrderId={psId}&returnTo=PartSale`; set `input_qty_{orderItemId}`
  + `input_invoice_{orderId}`, click `button_receive_po_{orderId}` → `POST
  /api/orders/receive-requested-parts`. Each partial receive splits off a new **Received** row +
  keeps the **Awaiting** remainder (received rows carry a `work_order_part_id`).
- Return (same as WO): `POST /api/work-orders/part/make-return-request {partId=work_order_part_id,
  quantity, returnReason}`. Reduces that received row's qty; **no "Returned" row** is created.
- Invoice a Part Sale: it must be **complete** first. `invoiced` CANNOT be set manually
  ("Work order status cannot be changed manually to invoiced"), and `authorized` is NOT a valid
  status name — use **`approved`**. Sequence: `POST /api/work-orders/change-status {id:psId,
  status:"approved"}` → `{id:psId, status:"complete"}` → `POST /api/invoices/create
  {work_order_id:psId}` (201). PS status → **invoiced**.
- Per-part context menu on the PS parts tab: `button_part_request_menu_{partRequestId}`; nav menu
  `button_part_sale_nav_bar_menu` → "Set status" (submenu shows target statuses; gated "Auth
  required" until the PS is approved).
- Browser hydration for the PS UI is the same boot2 pattern (quick-login → capture fresh PHPSESSID
  from Set-Cookie → seed cookies + localStorage user/fe_permissions_wrapper/token → navigate).

## §Y — QA evidence discipline (learned 2026-09-03, SV-9065)
Two standing rules from the QA lead while testing SV-9065:

1. **Share screenshots a MANUAL tester can replicate.** Headline pass evidence must be states a
   human QA reproduces by clicking (change a category, pick a part number, switch categories fast).
   If a check needs a state a normal user cannot reach (a forced network failure, an injected
   response), that is fine to test but it must be presented AS a simulation, with the exact manual
   way to reproduce it (e.g. DevTools -> Network -> right-click the request -> Block request URL /
   set Offline).

2. **ALWAYS disclose deliberate fault-injection — every time.** Whenever a test induces a fault the
   product would not produce on its own (block/abort/500 an endpoint, offline mode, throttle a
   single call, seed an impossible state), the deliverable MUST state, on that exhibit AND in the
   technical section: (a) THAT it was deliberately induced, (b) HOW it was induced, (c) WHY (which
   requirement/PR hardening it verifies), and (d) its RELEVANCE to the ticket. Never let an
   induced error read as a real defect or as a normal-user path. Applies to Jira comments,
   annotated screenshots, findings docs and reports.

   Harness note: for ShopView's pricing calc, `route.fulfill({status:500})` triggers the
   calc-SPECIFIC error handler ("Could not recalculate the Sell price for this category.") cleanly
   with no navigation; `route.abort()` / total offline triggers the app's GLOBAL connection-lost
   reload instead — a separate behaviour, disclose which one you used.

## §Z — NEVER BLOCK ON DATA SEEDING (hard rule, reinforced 2026-09-03)
USER DIRECTIVE (2026-09-03, verbatim): *"Never block yourself for data seeding save this as your rule."*
This reinforces the standing "ALWAYS UNBLOCK YOURSELF" rule and Rule 14. **Do NOT ask the QA lead to
seed data, and do NOT escalate a missing precondition as a blocker.** If a precondition is not creatable
through the obvious UI/API, work the ladder until it is:
1. Read the on-screen / tooltip / validation message.
2. **Read the DEPLOYED JS bundle** for the real endpoint, HTTP verb, route and multipart/JSON field
   names (Vue/Vite SPA: fetch index.html → find the chunk that references the feature → grep it for the
   endpoint string). This is the authoritative source when a route isn't guessable.
3. Probe the endpoint with a partial/empty body and read the validation error to learn required fields;
   for a CSV/file import, construct the file and POST it as multipart.
4. Drive the hidden UI (an actions/⋮ menu, a bulk action on a list, an avatar/settings menu, a
   role-gated tool) — the feature may be behind a control not on the main tabs.
5. Switch UI↔API whichever works; seed the whole chain yourself (customer → asset → import rows).
Only after genuinely exhausting the ladder AND writing down every attempt is something a real blocker,
and even then keep looking. A "data-team/support tool" is still an endpoint — find it and call it.

## §AA — UI-correct + API-only anomaly => tell the QA lead, NOT the ticket (rule, 2026-09-03)
USER DIRECTIVE (2026-09-03, verbatim): *"If something is running as expected through the UI in that
case you can tell me that through API a problem is happening but no need to tell in ticket the same
thing."*
When the feature behaves **correctly through the UI** (the path a real user takes) and the only problem
appears through a **raw API call the UI never makes** (e.g. an incomplete/hand-crafted payload, an
endpoint not reachable from any screen), do NOT put that API-only anomaly in the Jira ticket/QA comment.
Report it to the QA lead in chat + keep it in the internal findings doc, but the ticket reflects the
**user-facing** result only. Ties to Rule 24 (FE-blocks/BE-allows = PASS), Rule 51 (API tickets are
asked separately), Rule 63 and Rule 66. Canonical example: SV-9289 edit-VIN path — the UI returns 201 and
merges correctly; only a minimal API payload returned 500. The 500 was recorded in DISCOVERY.md and told
to the QA lead, and REMOVED from the Jira comment.

## §AB — "Honest notes" are NOT an excuse to skip a runnable check (hard rule, 2026-09-03)
USER DIRECTIVE (2026-09-03, verbatim): *"Never you ever avoid running the parts of test in the name of
Honest notes: The honest notes should only be those which block you from doing something which even god
cant do. You have started making excuses in the name of honest notes for not doing something which you
should be doing."*
An "honest limitation / not tested" note is ONLY permitted for something GENUINELY IMPOSSIBLE — a real
physical device we do not have, an external account nobody can provision. It is NEVER permitted for:
"couldn't seed it" (find the seeding path — §Z/Rule 14), "routes through the same code" (Rule 12: observe,
don't infer), "fiddly UI", "edge case", or "out of scope-ish". Before writing ANY "not tested / limitation"
line, ask: could I run this with more effort (read the bundle, find the endpoint, seed the state, drive the
UI another way)? If yes, RUN IT. Proven the same day: the multi-customer "source not deleted when shared"
case was first written as an untestable limitation, then — when pushed — the genuine sharing mechanism
(create an asset with the SAME VIN under a 2nd customer -> two owner records) was found in minutes and the
case fully passed. The excuse was wrong; the test was runnable. Ties to Rules 12, 13, 14, 17, 22, 50, 63,
and playbook §Z.

## §AC — PRINTED DOCUMENTS (invoice / estimate / credit memo): how to QA a print-layout ticket (proven 2026-09-10, SV-9870 · SV-9849 · SV-9857)

**The problem with print tickets:** the change is CSS inside a `@media print` block, the output is a
server-rendered PDF, and "it looks right" is not evidence. The method below verifies each requirement
twice — **from the served stylesheet** (the exact input the renderer gets) **and from the produced PDF**
(the geometry a human sees) — so no requirement rests on an eyeball.

### AC.1 The document endpoints (ShopView, org-scoped, cookie-auth — same jar as the app)

| What | Call |
|---|---|
| Invoice/estimate **PDF** | `GET /api/invoices/preview?invoice_id=<invoiceId>&type=pdf` |
| The **same document as HTML** — this is the WeasyPrint input, and it carries the print CSS | `GET /api/invoices/preview?invoice_id=<invoiceId>&type=html` |
| Get the `invoiceId` for a work order | `GET /api/work-orders/view/{woId}` → the invoice object on the WO |
| Work orders with line counts (pick a multi-page candidate) | `GET /api/work-orders?rowsPerPage=100` → `data.work_orders[].linesCount` |
| **Credit memo PDF** | `GET /api/credit-memos/{creditMemoId}/pdf` — **found by driving Customers → *Invoices* tab → the "Print credit memo" icon**, not by guessing (see U.1) |
| Seed a credit memo | `POST /api/credit-memos {customer_account_id, amount}` |
| Part sales (another document surface) | `GET /api/part-sales` |
| **Upload the org logo** (needed for any masthead/centring requirement) | `POST /api/organization/organization-details/upload-logo`, multipart, field name **`logo`** — UI path `/administration/settings` → Organization tab → Edit icon |

**Seed logo shapes deliberately.** A centring requirement is only proven across **different aspect
ratios** — upload a wide, a tall and a square logo in turn and re-render between each. One logo proves
nothing about `object-fit`/`margin:auto`.

### AC.2 Verify the CSS from the SERVED HTML (cheap, exact, and it proves print-only)

`type=html` returns the document with its `@media print` block inline. Save it, extract the block, and
check each ticket requirement against the **declaration text**, not a rendering:

```bash
python3 - <<'PY'
import re,pathlib
h=pathlib.Path('doc.html').read_text()
m=re.search(r'@media print\s*\{.*?\n\}\s*\n',h,re.S)      # the print block
print(m.group(0)[:4000])
PY
```

Two things this gives you that a PDF cannot:
- **Print-only proof.** Show the *base* (screen) rule is unchanged and only the print override moved —
  that is the difference between "they changed the print layout" and "they changed the app".
- **`@page` truth.** `@page { margin: … }` and `@page :first { margin-top: 0 }` explain top-margin and
  running-header requirements directly. **Do not measure page margins from text positions** — running
  headers/footers live in the `@page` margin boxes and will give you the wrong number (this cost a
  wrong "22.5pt" reading; the real content box came from full-width drawing rects, x0=42.0 x1=553.3).

### AC.3 Measure the produced PDF with pymupdf (`pip install pymupdf`)

```python
import fitz
d = fitz.open('doc.pdf')
p = d[0]
p.rect                                   # A4 = 595.28 x 841.89 pt   (1 px = 0.75 pt at 96 dpi)
p.get_text("words")                      # [(x0,y0,x1,y1,word,block,line,word_no), …]
p.get_text("dict")                       # spans -> size, color, font  (disclaimer 9px, greys)
p.get_image_info()                        # logo box -> centring, max-width, object-fit
[dr['rect'] for dr in p.get_drawings()]   # rules/hairlines -> divider counts, content box
```

What each requirement type reduces to:
- **Density / page count** — same document before vs after, page count and page-1 fill.
- **Top margin, running header** — exclude `y<25` and `y>800` (the `@page` boxes) before measuring the
  content box; read the box from **full-width drawing rects**, not from text.
- **Centring** — image box centre vs `page.rect.width/2`, repeated per logo aspect ratio.
- **Font size / colour** — span `size` and `color` (e.g. the 9px disclaimer beside a 280px summary).
- **Dividers** — count hairline rects (height < ~1pt). This is how a *deliberate* divergence is proven:
  invoice kept **2** rules (section rule + Summary bar) while the credit memo kept **7** (item dividers).
- **Nothing lost in the reflow** — extract every money token from screen and print and compare as a
  **multiset**. Layout tickets break totals silently; word-order diffs are useless here.
- **Line/section splitting (orphan/widow rules)** — walk pages 2+ and assert each begins **mid-job**;
  count orphaned headings and separated footers across the whole document. Prove it on **several**
  documents (5 documents / 39 pages was the SV-9857 sample), not one.

### AC.4 Arithmetic in a ticket may not match the CSS — reconcile before calling it a defect

SV-9870 asked for a 56px margin; the served CSS gives 48px. The ticket's arithmetic omitted an 8px
container margin against the 634px content box — so the **rendered** result matches the requirement and
the discrepancy is a **note, not a defect**. Do the reconciliation in the findings doc and say so in the
comment; a reader who sees 48≠56 will otherwise assume a miss.

Worked record: `build/sv9849-9870-9857-invoice-print-2026-09-10/FINDINGS.md` (three tickets, 11-change
verification, 11-invoice measurement table, credit-memo divider comparison).

### §AC.5 — Invoice display settings: read them on BOTH sites before calling a missing figure a bug (SV-9870, 2026-09-10; section written out 2026-12-24 because Rule 75 pointed here and nothing was there)

- **Read:** `GET /api/invoices/{woId}/settings/view` → `laborRate, laborHours, laborCost, partNumber, partQuantity, partCost, partDescription, summarizePartsTotal, summarizeLaborTotal, disclaimer`.
- **Write:** `POST /api/invoices/{woId}/settings/change`, field names in snake_case, ALL fields required (an empty POST lists them).
- **On screen:** work order → Finance tab → the gear icon beside the document ("Summarize parts total", "Summarize labor total" and the rest).
- **Tell:** a figure missing from EVERY line of EVERY document is a switched-off setting, not broken code. Match the settings on both sites, render again, then compare.

### §AC.6 — Comparing two rendered documents: run BOTH axes, and get a skeleton (2026-09-12)

A document comparison has **two independent axes**. Running only the first is the mistake that produced
Standing Rule 79.

**Axis 1 — geometry.** Page size, producer, embedded font subset tags, margins, the page card, rules and
cell boxes, column x, right-align edges, the logo slot, every vertical gap, every row pitch, and the
weight map. Compare **unrounded** with a ~0.05 pt tolerance; below that is glyph ink, not layout.
Canonical script: `build/invoice-legacy-qa-vs-prod-2026-09-12/design_check.py` (70 checks, parameterised
by two file paths — copy it, do not rewrite it).

**Axis 2 — vocabulary.** Every header, column name, field label, section heading and static string.
Extract the set from each document and diff **both ways**. This is the axis the customer and the PO
actually read, and two documents can pass axis 1 perfectly while failing it.

**Ask for a SKELETON / EMPTY / zero-state render.** An "empty" invoice (no lines, no totals) shows
exactly what the template emits with no data, which is the only clean way to separate *"the label is
missing"* from *"there was no data under it"*. `QA_Legacy_Empty.pdf` in that folder is the worked example.

**The four traps that produce a FALSE "missing", all hit in one pass:**
1. **A wrapped label is two spans.** `Service Order` came back as `Service` at x 76.14 and `Order` at
   x 79.89 because the cell wrapped. Exact-string matching fails. Match on the joined page text, or on
   all the words.
2. **A longer label starts further left.** `Shop supplies (10% of labor)` starts at x 341.01, not
   x > 400, because the block is **right-aligned** — its right edge is identical (472.42) but its left
   edge moves with the text. **Filter on the right edge for right-aligned content, never the left.**
3. **A different document type legitimately lacks a type-specific label.** An Estimate prints
   `Estimate:`, an Invoice prints `Invoice:`. Neither is missing anything.
4. **Org-named values look like labels.** A tax row (`GST (5%)` vs `2% VAT (2%)`) and a fee name are
   **data the org types in**, not template strings.

**Then check the VALUE SLOTS, not just the labels** — for each header, is a value printed under it on
both? A slot blank on *all* documents (Customer PO, Authorizer) is no data entered, not a rendering
fault.

**Useful pymupdf one-liners:** `page.get_image_bbox(img)` gives the logo slot (compare x-span and the
vertical **centre** — the image's height inside the slot follows its own aspect ratio);
`doc.get_page_fonts(pno, full=True)` gives the subset tag, and **identical subset tags mean the same
font file subset the same way** — the strongest single signal that one template rendered both; and the
**wrap points of a long fixed paragraph** (a disclaimer) are the cleanest proof two text columns are the
same width, because the renderer must break at the same x on both.

### §AC.7 — "The customer says it is not the same": proving two builds print one template (2026-09-12)

The ask behind this is always the same shape — customers were given back an old layout and say it is
**not identical**. A verdict of "looks the same to me" is worthless; so is a wall of numbers. What
convinces is **one number per area of the document, and one picture per area.** Reusable scripts:
`build/invoice-legacy-qa-vs-prod-2026-09-12/{design_check.py, make_area_exhibits.py, design_guard.py}`.

**1. CLASSIFY THE CAPTURE BEFORE YOU MEASURE IT — always, on a shared environment.** Others switch
settings under you (here: Legacy vs Modern invoice design, flipped by anyone on the same production
account). `design_guard.py` identifies which design a PDF is, **two ways each** — the embedded **font
family** (Legacy = Nunito Sans, Modern = Inter) **and** the **vocabulary** ("Service Order"/"Bill To"/
"Remit payment to" vs "Work Order"/"ADDRESSES"/"WORK PERFORMED") — and exits `0` expected · `3` WRONG
DESIGN, discard the capture · `4` unidentifiable. **A capture that fails the guard is thrown away, not
measured.** Generalise it: whenever a rendering depends on a setting somebody else can flip, the
capture must carry proof of which setting produced it, or the measurement is unfalsifiable.

**2. ONE CHECK PER MEASURABLE THING, COMPARED UNROUNDED.** `design_check.py` runs ~70 checks at
`TOL_PT = 0.05` and prints `IDENTICAL / DIFFERENT / n/a` per row. Rounding before comparing hides
exactly the sub-point drift that tells two renderers apart, so compare the raw floats and let the
tolerance do the work. Report the tally (`70 identical / 0 different / 1 n/a`), never a narrative.

**3. ONE ANNOTATED EXHIBIT PER AREA OF THE DOCUMENT — 15 of them, not one big picture.** The pattern in
`make_area_exhibits.py` is worth copying verbatim:
```python
exhibit(n, 'Area name',
        (QA_PDF, page, x0,y0,x1,y1), (PROD_PDF, page, x0,y0,x1,y1),
        [('what a tester checks', 'QA value', 'PROD value', 'SAME'|'DIFF'|'n/a'), ...],
        'one plain paragraph explaining it', 'IDENTICAL'|'DIFFERENT - explained')
```
Crop the same region from both PDFs, stack them left/right with labels, and **print the check list
underneath the pictures** so the reader sees the measurements against the thing they are looking at.
A reviewer can then disagree with one row instead of with the whole report.

**4. EXPLAIN A DIFFERENCE WITH A PREDICTOR, NOT A STORY** (see Standing Rule 80). Here: the heading
wrapped because `.column-width-15 { width: 15% }` + `padding: 4px 6px` leaves **62.29 pt** and
`"Service Order "` needs **69.21 pt**; `table-layout` is auto so 15% is only a *minimum* and the column
widens to its widest cell — the order number below it. That yields a falsifiable rule ("one line only
when the order number renders ≥ 69.21 pt"), **validated 3 of 3** on real documents. Until that step is
done, an explanation is a guess dressed up in numbers.

**5. THE DIFFERENCE MAY EXIST ON BOTH SIDES — check before calling it a regression.** Rendering the
*same* layout from the QA branch with a short order number reproduced it there too, which turned
"production broke it" into "the template has always done this". One extra render, and it is the
difference between a true finding and a false alarm (Rule 75).

### §AC.8 — Switching the ShopView invoice design (Legacy ⇄ Modern) — the CORRECTED recipe (2026-09-13)

> Two sections used the name §AC.8. The other one is now **§AC.8-2** (A failed `curl -o` leaves the PREVIOUS file — guard every marker read). An older note saying "§AC.8" may mean either.

**This CORRECTS the 2026-09-12 note that said "the API silently ignores `documentDesign`; the only
writer is the UI toggle."** The API *does* write it — through a **different endpoint** that the earlier
pass never found:

```
POST /api/organizations/invoice-settings/change-design   {"documentDesign":"legacy"|"modern"}
```

`POST /api/organizations/invoice-settings/change` (the general settings save) **silently drops the
field** — in camelCase *and* in snake_case, returning `200 {"data":[]}` either way. That false 200 is
what made it look unwritable. **Read back `GET /api/organizations/invoice-settings/view` → `documentDesign`
to verify; never trust the 200.**

**Driving it through the UI (needed only if you want to exercise the real control):**
- The toggle is `[data-test-id="toggle_legacy_invoice_layout"]` on **Settings → Invoice**.
- **The sub-tab filter must be exact** — `hasText:/^Invoice$/`. A loose `/Invoice/i` matches the
  top-level **"Invoices"** import tab instead and you end up on the wrong page.
- **Do NOT click the Settings tab first** — its label is `"info\nSettings"`, so `/^Settings$/` never
  matches and the click times out. Go straight to the `Invoice` sub-tab.
- **`aria-checked` NEVER changes on click, and that is correct** — the component is bound one-way
  (`:model-value` + `@update:modelValue`). Asserting on it makes a working click look broken.
- **Clicking opens a CONFIRMATION DIALOG** — *"Switch to the Legacy design?"* with buttons
  `Cancel` / `Switch To Legacy`. **Nothing is saved until you click that button.** The dialog's
  overlay is also why a following "Save Details" click times out and why zero API calls are seen:
  the overlay is eating them, and Save Details is not the writer anyway.
- The toggle sits at the far right of its row (~x 1410 at a 1500px viewport); its label is an `H5`
  and the toggle is a **sibling**, so `locator('.q-toggle').filter({hasText:...})` finds **0** — locate
  by `data-test-id`, or walk up from the H5.

**The chunk that holds this logic** is `/js/InvoiceDetails.<hash>.js` (~8 KB). Find it cheaply by
loading Settings → Invoice with a `response` listener and filtering `.js` URLs — do **not** bulk-grep
the bundle (Rule 63e).

### §AC.9 — How the Legacy document sizes its text (measured 2026-09-13)

> Two sections used the name §AC.9. The other one is now **§AC.9-2** (Inventory parts arrive ALREADY PICKED when auto-pick is on — check the setting before seed). An older note saying "§AC.9" may mean either.

Six sizes, **five of them `rem`** and one fixed — this split is the diagnostic for any "the text got
bigger/smaller" report on this template:

| Rule | Size | Scales? | Covers |
|---|---|---|---|
| `.info-title-new` | 1.2rem | yes | shop name, Bill To, Remit payment to |
| `.info-text-new` | 0.9rem | yes | address lines |
| `.totals-new` / `.work-summary-table-new` | 0.8rem | yes | money summary, line cells |
| `.disclaimer-font` | 0.54rem | yes | small print |
| **`.custom-table`** | **14px** | **NO** | **the ONE block under Bill To: Unit / VIN-Serial / Asset / Mileage / Eng Hrs and Service Order / Terms / Due date. NOT the line-items table — that is `.work-summary-table-new` at 0.8rem.** |

There is **no `html { font-size }` in the document**; the only base is `@page { font-size: 0.8rem }`,
which the PDF renderer honours and a **browser ignores**. At a 16px root the screen matches the PDF
**exactly** (1.2rem = 19.2px = 14.4pt; 0.9rem = 14.4px = 10.8pt; 0.8rem = 12.8px = 9.6pt;
0.54rem = 8.64px = 6.48pt; `.custom-table` 14px = 10.5pt).

**So: a root-size change moves everything EXCEPT the Service Order / Unit-VIN / column-heading table.
A zoom or a `transform: scale` moves that table too.** One measurement of that heading tells you which
you are looking at.

## §AD — THE BEFORE-vs-AFTER EXHIBIT: how to build the one picture an executive actually reads (Standing Rule 73, 2026-09-10)

**Who the comment is for:** non-technical people **at the highest positions**. A table of PASSED rows
tells them the tests passed; it does not tell them **what was broken** or **what got better**. The
before/after picture is the part they read.

### AD.1 PLAN IT FIRST — the before is the perishable half

**A fix branch only ever contains the AFTER.** The BEFORE lives on the pre-fix environment, and on this
estate that means **~24 h of session life and branches that get torn down without notice** (checked
2026-09-10: `sv8733`, `sv8911`, `sv9065`, `sv9096`, `sv6295`, `sv8218` were all already gone).

So the access ask at the very start of the pass is **two** environments, not one:

> *"QA branch cookies for `sv####`, and staging (or production) cookies so I can capture the
> before-state of the same document while the pre-fix build is still reachable."*

**Capture the before in the first ten minutes**, before touching the fix. It costs one render; getting it
back later costs a round trip to the QA lead, and sometimes it is simply gone.

### AD.2 Make the two halves genuinely comparable — this is where the bite lives

**The pair is only evidence if the two halves differ ONLY by the build.** Check all four before pairing:

1. **Same record** — the same work order / invoice / customer, by id, not "a similar one".
2. **Same document type** — an estimate against an estimate. *(2026-09-10: the same WO rendered as an
   `Estimate` on staging and an `Invoice` on the branch, because its status had moved — the page counts
   were 8 and 5 and it looked like a perfect exhibit. It was not.)*
3. **Same data** — prove it, don't assume. Compare the **money-token multiset** and the **job/line
   numbers** across the two renders (§AC.3). *(Same 2026-09-10 pair: jobs 01–22 matched exactly, but 39
   money tokens appeared only in the before and 8 only in the after — the cloned copy had drifted, so
   "8 pages → 5 pages" would have been a false headline in front of a VP.)*
4. **Same viewport / scale** for screen captures, so the reader is not comparing zoom levels.

**If any of the four fails, either fix it or do not ship the pair.** A caveat under a misleading image
is not a repair — the picture is what gets remembered.

### AD.3 Building the image

- **PDF pages → PNG** needs no browser: `pymupdf` `page.get_pixmap(dpi=110).save(path)`.
- Compose the two halves on one canvas with **PIL**, each under a header band naming
  **BEFORE / AFTER · environment · build marker · capture date**, then draw the boxes and arrows on the
  differing region (same annotation method as §V) and put the **one plain sentence** in a caption band
  at the bottom.
- **One combined image beats two separate uploads** — the reader sees the comparison without scrolling,
  and it is one attachment to verify (§V.7).
- Attach it as a **real Jira attachment** and reference it with REST v2 wiki markup (§V.7's proven
  route), then read the comment back and confirm the image renders.

### AD.4 Where a legitimate "before" comes from, in order

1. **The pre-fix environment, same record** — a real capture of the real old build. Best.
2. **The reporter's own screenshot on the ticket** — a real before, just not ours; label it
   *"from the ticket"*. (Check first: `getJiraIssue` with `fields:["attachment"]` is one cheap call.)
3. **A state on the fixed build that still shows the old behaviour** (an unfixed sibling case) —
   labelled honestly for what it is.

**Never a fourth option.** Do not re-style, re-render with hand-reverted CSS, or otherwise reconstruct a
before-image: it is not an observation (Rule 12), and if anyone ever asks how it was produced the whole
comment loses its credibility. **If the before cannot be captured, write one plain line in the comment
saying so** and raise the access as an outstanding item — an honest gap beats a misleading picture.

### AD.5 USE THE BEFORE/AFTER AS A DIFF, NOT ONLY AS A PICTURE (Standing Rule 74, learned 2026-09-10)

The pre-fix capture is worth far more than the exhibit it produces. **Run it as a content diff and
account for every difference**, because a fix carries whatever else was in the commit — and the
ticket's change list is not the diff.

**The order that finds it fastest and cheapest:**

1. **Grand totals first.** If subtotal and total are identical on both renders, **the data is the same
   and every remaining difference belongs to the build.** This single comparison converts "is this data
   drift?" from a guess into a settled fact. *(2026-09-10: `$4,949.72` / `$5,197.20` identical on both,
   which is what proved the missing figures were the build, not the clone.)*
2. **Money as a multiset**, both directions:
   `Counter(re.findall(r'\$[\d,]+\.\d\d', text))` — then `before - after` and `after - before`.
   A strict subset in one direction is the loud signal: something stopped being printed.
3. **Structure counts:** job/line numbers, row counts, section headings, and the **shape of every
   repeated block**. The decisive check on 2026-09-10 was enumerating the footer of *every* work line:
   ```python
   feet = re.findall(r'<div class="job-foot[^"]*">(.*?)</div>', body, re.S)
   Counter(' + '.join(re.findall(r'<span[^>]*>([A-Za-z ]+?)\s*<b>', f)) for f in feet)
   # staging: 12 x [Labor + Parts + Line total], 5 x [Labor + Line total], 2 x [Parts + Line total], 3 x [Line total]
   # branch : 22 x [Line total]
   ```
4. **Locate one differing value in its surrounding text** before theorising about it — three lines of
   context turned "39 money tokens missing" into "the Labor and Parts figures are gone from the footer".
5. **Strip `<style>` before diffing HTML.** Both documents embed a large commented stylesheet; raw
   `count()` on the full file counts CSS comments and hides the body change.

**THE BAR: any difference the ticket does not explain is a finding until proven otherwise.**
*"Data drift" / "clone divergence" / "different document"* are hypotheses — step 1 proves or kills them
in one call. Writing one of them down without that proof is how a real regression gets filed as noise.

**Attribution, honestly:** with no access to the application repo, which *ticket* introduced an
undeclared change is established **by elimination on the branch's contents** — and that is reasoning,
not observation. Say so. *(2026-09-10: the `sv9849` branch = staging + SV-9849 + SV-9870; SV-9849 is
masthead-only; SV-9773's fix was verified present and CORRECT on staging — `Labor $324.90`
fee-inclusive on its own repro work order — so the footer removal came in with the print-template work.
The behaviour is observed; the authorship is inferred, and the report must separate the two.)*

## §AF — INVENTORY PURCHASE ORDERS: package quantities, the two receive screens, and the four things that look broken but are not (proven 2026-09-10, SV-9833)

**What this covers:** creating an inventory purchase order, adding a line with a **package quantity**,
and receiving it — the whole SV-9833 surface. Reuse it for any PO / receiving ticket.

### AF.1 — Which purchase order is which

`GET /api/inventory/orders?pagination[page]=1&pagination[rowsPerPage]=300` → `data.collection`.

- **Inventory PO** = `type: 1`, `work_order_id: null`. These are the ones with a package option.
- **Work-order PO** = `type: 0`, `workOrderId` set. **No `Add Order Item` button exists at all** on
  these, so there is no package path to test — a stronger statement than "the checkbox is missing".
- Detail: `GET /api/inventory/orders/{id}` → `data.order`. **The order item carries
  `itemsPerPackage`** — this single field is the quickest way to tell whether a pack size was saved,
  and it is what a pre-fix build stored as `null`.
- `order.vendor_name` is often `null` even when the PO plainly has a vendor; the item-level
  `ioi_vendor_name` is the one that is populated. Do not read a null header vendor as a defect.

### AF.2 — Routes (two of these are easy to get wrong)

| Screen | Route |
|---|---|
| PO list | `/parts/orders` |
| **PO detail** | **`/order/{id}`** — top level, **NOT** `/parts/order/{id}`, which 404s |
| Receive, vendor-grouped | `/order/{id}?receive=1` — **what the Receive button and the list's Receive link both open** |
| Receive, flat | `/accept-delivery/{id}` |
| Vendor invoice (the delivery) | `/parts/delivery/{deliveryId}` |
| Inventory | `/parts` |

Both receive screens end in `POST /api/inventory/orders/accept`.

**⚠️ THE TWO RECEIVE SCREENS ARE NOT THE SAME SCREEN, AND THEY DO NOT SHOW THE SAME COLUMNS.** On the
post-SV-9833 branch the flat one shows an **Items Per Package** column and the vendor-grouped one does
not. So "the receiving screen shows the pack size" is true or false depending on which one you opened —
and the one a receiver actually lands on is the vendor-grouped one. **Always name which screen.**
(This is exactly what made SV-9721 look half-fixed.)

### AF.3 — The control ids, and the trap that the same field has two of them

**New Purchase Order dialog** (`button_new_po`):
`select_order_vendor` · `select_part` · `input_order_item_description` ·
`checkbox_order_item_package` · `input_order_item_quantity` · **`input_order_item_cost`** ·
`input_order_item_items_per_package` (appears **only after** Package is ticked) ·
`input_order_item_core_charge` · `select_order_item_category` · `select_order_item_manufacturer` ·
`button_add_order_item` · `button_save_and_close_order`.

**Add Order Item dialog** on a saved PO (`button_add_order_item` on `/order/{id}`) — *same fields,
different ids*:
`select_part` · `input_order_item_description` · `input_order_item_quantity` ·
`checkbox_order_item_package` · `input_order_item_items_per_package` · **cost is `input_base`** ·
category is `select_select_` · `select_order_item_manufacturer` · **`button_save_order_item`** ·
`button_close_order_item_modal` · **`add_new_special_order_part`**.

`add_new_special_order_part` only renders **once the part search returns "No results"** — that is the
route to a brand-new part, and it is the one that sets `part_type: "new_part"`.

**Receive screens:**
- flat: `input_invoice_number` · `input_delivered_quantity_<rowIndex>` · `input_base` (tax) ·
  `input_delivery_note` · `button_receive_delivery`
- vendor-grouped: ids are **suffixed with the PO id** — `input_invoice_<poId>` ·
  `date_input_invoice_date_<poId>` · `checkbox_select_all_<poId>` · `input_tax_<poId>` ·
  `input_note_<poId>` · **`button_receive_po_<poId>`** — plus **per line**
  `checkbox_item_<itemId>` · `input_qty_<itemId>` · `currency_text_cost_<itemId>`.

**PO detail:** `button_add_order_item` · `button_receive_order` · `tab_remaining_parts` /
`tab_received_parts` · `order_items_table` · `button_edit_order_item_<itemId>` ·
`button_remove_order_item_<itemId>` · `button_edit_order_note`.

**The Edit Order Item dialog has NO Package checkbox and NO Items Per Package field** (both builds,
2026-09-10). So a pack size cannot be seen or changed after the line exists — which is why a line
created before a pack-size fix has to be **deleted and added again** rather than edited.

### AF.4 — Package arithmetic, and what each surface is supposed to show

Order **1** package with **Items Per Package 19** at cost **10**:

- the PO line reads **Quantity 1.00 · Cost $10.00000 · Total Cost $10.00** (the *package* is the unit
  of ordering);
- receiving with **Quantity Received 1** puts **19** units into Inventory at **Average Cost $0.53**;
- the **Vendor Invoice keeps quantity 1.00 at $10.00** and the total is unchanged — **that is correct
  and intended**, because it must match what the vendor billed. The pack size sits in its own column.

**Costs are held to the cent, so state the rounded figure or you will chase a phantom:** $10.00 ÷ 19 =
0.5263 → **$0.53**; $147.16 ÷ 19 = 7.7452 → **$7.75**. Receiving also **recalculates Sell Price from
the new cost**, so that column moves too — not a side effect to report as a defect.

Multiple packages and partial receipts both work off the same figure: 2 packages of 10 at $100 →
**20 units at $10.00**; receiving 1 of those 2 → **10 units**, PO to `partial_delivery` with the line
reading `already_received 1.00 / quantity_remaining 1`, pack size retained; the second → the other 10.

### AF.5 — The four things that look broken and are not

1. **A Quasar select's `data-test-id` is on the `<input>` itself, and CLICKING IT DOES NOT OPEN THE
   MENU.** Focus it and **type** — the menu opens on input. Waiting for `.q-menu` *before* typing just
   burns the timeout.
2. **The option list is debounced** (`…inventory-parts-as-options-with-remaining-catalogue-parts?…&search=`,
   200 rows). A transient **"No results"** for a part that certainly exists is a timing artefact: wait
   ~2.5 s, nudge the query (backspace + retype the last character) and read again **before** concluding
   the part is absent. The part picker returns **two rows per part** — `part_type: "inventory_part"`
   and `"catalogue_part"` — so match on the compound text (`"POI5730C Inventory"`), never the bare
   number.
3. **A Quasar checkbox does not toggle on a coordinate click.** The ripple animates, `aria-checked`
   does not change, and on the vendor-grouped receive screen that means Quantity Received never
   populates and the Receive button silently does nothing. Use
   `page.locator('[data-test-id="checkbox_item_x"]').click({force:true})` and **verify `aria-checked`
   is `"true"`**, falling back to clicking the `.q-checkbox` ancestor. Clicking `checkbox_select_all_*`
   by coordinate hits its **tooltip** instead of the control.
4. **Receiving less than the ordered quantity opens a confirmation and sends NOTHING until it is
   answered:** a **"Delivery status"** dialog — *"Delivered quantities of one or more order items are
   less then expected"* — with **Receive As Order Fulfilled** / **Receive As Partial Delivery**. A
   script that clicks Receive and then waits for the network sees a dead button. Handle the dialog, or
   the partial-receive case is untestable.

### AF.6 — Telling a pre-fix build from a post-fix one when the fix is server-side

Frontend `app-version` is useless for this — both environments read `v26.36.2` with different commit
suffixes and neither says anything about the API. Two things that do work:

- **Capture the request and compare it with what got stored.** Drive the UI, capture
  `POST /api/inventory/orders/add-item`, then re-read the order item. On the pre-fix build the payload
  carried `"itemsPerPackage":19` and the stored item came back `null` — **the value was accepted and
  discarded.** That is proof of a server-side change, and it also corrected the ticket's own root-cause
  note, which blamed the front end for the case the customer actually hit.
- **Diff the deployed chunk.** `index.html` → the `index.*.js` bundle → the page chunk (`Order.*.js`)
  names its lazy children in `__vite__mapDeps`, which is how `OrderItemModal.*.js` was found on both
  builds. The pre-fix line reads
  `c&&!x.value&&(e.part_id=c,f.value&&(e.itemsPerPackage=D.value))` and the post-fix one
  `c&&!M.value&&(e.part_id=c),f.value&&(e.itemsPerPackage=T.value)` — one comma, and the pack size
  stops being conditional on having a part id. `x`/`M` is `part_type==="new_part"`.
  **The bundle diff told me which harness to use before I spent anything: a front-end fix means the UI
  must be driven, because an API call with the field set would pass on both builds and prove nothing.**

### AF.7 — The reusable shape of the pass

Because the fix had a front-end half *and* a server-side half, **one repro would have proven only one
of them.** Two seeds, on both builds, from an identical starting state:

- an **existing inventory part** (payload identical on both → isolates the server half), and
- a **brand-new special-order part** (payload differs → isolates the front-end half).

Plus, on every single case, a **non-package control line** on the same purchase order (`122993`,
quantity 2 at $9.75) which took `+2 at $9.75` with `itemsPerPackage: null` every time on both builds.
**A control that never moves is what lets you say "nothing else changed" and mean it.**

Zero-stock parts make the arithmetic unarguable — pick parts at **Total Quantity 0** so the delta *is*
the reading. Parts used, all present on staging and the branch with identical ids: `POI5730C`,
`19421426`, `104775`, `68175338AC`, `2--SHL55057739` (all HD-Fluids, all started at 0), control
`122993` (started at 5).

## §AG — "The button is enabled and nothing happens": how to turn that into a finding instead of a shrug (proven 2026-09-10, Move part to line)

A UI control that looks armed and does nothing is the single easiest thing to write off as *"probably my
automation"* — and that hedge is worth almost nothing to the QA lead, because it neither files a defect
nor closes the question. **Instrument it instead.** Six readings, one run, and the shrug turns into
either a real report or a clean dismissal:

1. **Read `disabled` and the class list AT THE MOMENT OF THE CLICK**, not from the screenshot —
   `{disabled: false, cls: false}` kills the "it was greyed out" theory outright.
2. **Read the field's *rendered* value, not your intent.** Take
   `el.closest('.q-field').innerText` — Quasar selects put the chosen label in the field wrapper, so
   *"Target Line / 2 - Service - Cabin Air Filter"* is proof the model took the value, whereas the
   `<div>`'s own `.value` is meaningless.
3. **Sweep for a silent refusal** — `.q-field--error` and `.q-field__messages`. Empty means the form is
   not rejecting you quietly.
4. **Capture `console` (error + warning) AND `pageerror` across the click.** A thrown handler is the
   most likely innocent explanation, and it is one listener away.
5. **Watch the network with the recorder, not with your eyes.** *No request at all* is a much stronger
   statement than *"it didn't work"*, and it locates the fault in the submit path rather than the API.
6. **Vary the click method, then the environment, then the data state.** Locator force-click, an
   in-page `.click()`, and a real `mouse.click` at the element's measured centre are three different
   code paths through the browser; a second environment removes the branch; a second data state removes
   the record.

**Then say exactly what is left.** In this case: everything above was eliminated on two environments,
so the only surviving suspect was *headless Chromium specifically* — which is a **one-click question for
a human**, and worth handing over as such. Compare that with the earlier write-up of the same
observation, which said *"I cannot rule out my own automation"* and left it there: same evidence, a
fraction of the value.

**Also worth reusing:** re-pick a select that **already displays** the value you want. A dialog that
opens pre-filled from context may be showing a label with no model behind it, and re-choosing the same
option from the dropdown is a two-second test that separates *"the form is empty"* from *"the submit is
broken"*.

**And the trap that cost a run:** `button_line_expand_<lineId>` is a **toggle**. The lines were already
expanded, my loop clicked every expander to "open" them, and the part rows — with their
`button_part_context_menu_*` controls — disappeared. **Read the state before toggling it**, or dump the
test-ids first and only expand what is actually closed.

**The move dialog itself** (for anyone testing parts on lines): a part row's **⋮** =
`button_part_context_menu_<partId>_line_<lineId>` (a requested part uses
`button_requested_part_context_menu_…`), offering **Move · Move up · Move down · Add Part Fee /
Discount**. **Move** opens *"Move part to line:"* — `select_work_order_select` ·
`select_move_part_target_line` · `button_move_part_action` — whose chunk is `WorkOrderSelect.*.js`.
The server call behind it is `POST /api/work-orders/part/move-part-to-line
{part_id, target_line_id, work_order_id}` → 200. Full record:
`build/move-part-to-line-2026-09-10/FINDINGS.md`.

### §AC.10 — Comparing how a document LOOKS across builds: measure the surface the user looks at

> Two sections used the name §AC.10. The other one is now **§AC.10-2** (Work orders, parts and history — the full route/endpoint map (SV-9304, 2026-09-17)). An older note saying "§AC.10" may mean either.

Earned 2026-09-13 (SV-9979). A full PDF + document-HTML comparison of two builds reported "identical",
and a PO then reported the on-screen type was ~2px bigger. **He was right.** The size came from the
**app's preview wrapper**, which is outside both surfaces that were compared.

**There are FOUR distinct surfaces for a ShopView document. Name the one you measured.**

| Surface | How to reach it | Gotcha |
|---|---|---|
| In-app preview | `/workorders/{id}/finance` | wrapped in `.invoice-sheet`, which carries a **`zoom`** |
| Customer portal | profile menu -> **Customer Portal** -> `portal.shopview.com/invoices/{id}` | separate host; measured 2026-09-13 as **unzoomed** |
| Raw document HTML | `GET /api/invoices/preview?invoice_id=…&type=html` | no app shell at all — the template only |
| PDF / print | `…&type=pdf`, or Print | WeasyPrint; ignores `@media screen`, ignores `zoom` |

**The rule: before concluding anything about rendered size, walk the ancestor chain from the text to
`<html>` and record every `transform` and `zoom`.**

```js
let n=document.querySelector('.info-title-new'), chain=[];
while(n && n!==document.documentElement){ const cs=getComputedStyle(n);
  if(cs.transform!=='none' || (cs.zoom && cs.zoom!=='1' && cs.zoom!=='normal'))
    chain.push(n.className+' t='+cs.transform+' z='+cs.zoom);
  n=n.parentElement; }
```

**Proving a rule is NEW without logging into the old build** (the QA session was dead):
1. In the browser on the new build, find which stylesheet owns the rule —
   iterate `document.styleSheets`, `try{ss.cssRules}catch{}`, match `cssText`.
2. Get the old build's equivalent file by **walking the chunk graph by NAME**:
   entry JS -> `WorkOrder.<hash>.js` -> `Invoice.<hash>.js` -> `InvoiceDisplay.<hash>.css`.
   Hashes differ per build, base names do not. `grep -l '<childName>' chunks/*` finds the parent.
3. Fetch both CSS files and diff them. **Static assets need no session** (on a QA branch pass
   `cf_clearance`; a missing file answers **403**, not 404 — prove it with a bogus name as control).

**Live A/B on ONE build, the cheapest possible proof of a container effect:** measure, then
`el.style.setProperty('--sheet-zoom','1')`, measure again. Same page, same data, one variable.
Ratio came out 1.11417 — matching `800/718` to five digits.

**Customer Portal access, if you need it:** customer -> **Contacts** tab -> edit a contact ->
set an e-mail + tick **Customer Portal Access** (`input_checkbox_has_portal_access`, endpoint
`POST /api/contacts/change`, **`company_id` is required** or you get
`{"company_id":"Missing required parameter"}`). Then profile menu -> **Customer Portal**.
Restore the contact afterwards on production — it is a shared org.

### §K.1 — PRODUCTION ACCESS IS A USERNAME + PASSWORD LOGIN, NOT COOKIES

QA-lead ruling, 2026-09-15, verbatim: *"For production never never need cookies rather the credentials
to log in with."*

**So: never ask for production cookies. Ask for the login credentials** (or reuse the ones already held
in `/tmp` for this session). A production session is obtained by **logging in at
`https://app.shopview.com/`** with username + password and keeping the resulting session; cookie sets
handed over for `app.shopview.com` go stale in ~24 h and the 409 that follows is not a reason to ask for
another cookie set.

**The QA branches (`sv####.qa.shopview.com`) are the opposite** — those still need the three cookies
(`sv_sso_session`, `PHPSESSID`, `cf_clearance`), because they sit behind Cloudflare + SSO.

**Secrets:** production credentials live in `/tmp` only (e.g. `/tmp/prod/creds.json`, mode 600) and are
**NEVER committed** — this repository is PUBLIC, which is how the Jira inline screenshots load. `/tmp`
is wiped on container restart, so on a fresh container ask the QA lead for them again.

### AC.8-2 A failed `curl -o` leaves the PREVIOUS file — guard every marker read

`curl -s -o /tmp/i.html <url>` that fails (dead bridge, timeout, proxy gone) **does not empty
`/tmp/i.html`** — the bytes from the last successful write are still sitting there. A build-marker
check that then greps that path returns the *previous environment's* `app-version` and looks like a
real reading.

Cost, 2026-09-15 (SV-9914 pre-post gate): both MITM bridges had died; the QA branch read came back as
production's `v26.36.7-cf5012e`, which read exactly like "the branch redeployed onto the production
build". It had not. The path `/tmp/i.html` had simply been reused from the earlier SV-9296 gate, where
production was the last thing written to it.

**The guard, and it is two lines:**
```bash
T=$(mktemp); H=$(mktemp)
CODE=$(curl -s -D $H -o $T --max-time 30 -w '%{http_code}' -x http://127.0.0.1:$PORT -k "$URL/index.html")
[ "$CODE" = "200" ] && [ -s "$T" ] || { echo "FETCH FAILED http=$CODE"; exit 1; }
```
Fresh `mktemp` per read, check the code, check the file is non-empty. Also print the `sha256` of the
body alongside the etag — two independent markers make a stale read obvious at a glance.

Same family as §AC.6 (read the whole artefact) and Standing Rule 81 (verify the thing the reader gets,
not a proxy for it): **a failed check must fail loudly, never quietly hand back the last good answer.**

### AC.9-2 Inventory parts arrive ALREADY PICKED when auto-pick is on — check the setting before seeding

`POST /api/work-orders/part/make-request` with `part_source_type: "inventory"` can come back already
`received`, with a `work_order_part_id` populated and stock already deducted — no separate pick call.
That is not a quirk of the endpoint: it is the organization setting

**Administration → Settings → *Work Orders* tab → "Automatically Pick Inventory Parts"**
*"Inventory and found parts will automatically skip the pick step and go straight to staged when
authorized"* (`https://<env>/administration/settings`).

**Read that toggle before seeding**, because it decides which state you can produce:
* **ON**  — an inventory request lands **staged** (`received`, has `work_order_part_id`). Good for
  anything needing a staged part; you **cannot** easily produce an unpicked inventory request.
* **OFF** — the request stays unpicked and you pick it with
  `POST /api/work-orders/{workOrderId}/pick-inventory-parts` `{"part_request_ids":["<id>"]}`
  (note the key — `part_requests` / `parts` both return *"Part request ids are required."*).

Minimal working create (all five are required, and `part_category_id` is the one that is easy to
miss — omit it and you get a bare 500, not a validation message):
```json
{"work_order":"<wo>","line":"<line>","description":"ZZAUTOTEST …","quantity":1,
 "part_source_type":"inventory","inventory_part_id":"<inventory part>",
 "part_category_id":"<category>"}
```
`inventory_part` / `part` / `part_id` are **not** accepted (they give *"Inventory part is required
when source type is inventory."*); `inventory_part_id` and `inventoryPartId` are.

⚠️ **A browser Dev-Mode quick-login ROTATES the shared `PHPSESSID`**, so any curl cookie taken before
it dies with `409 {"error":"Session has expired."}`. Interleaving UI and API work needs a re-mint
between them — keep a `refresh.sh` that POSTs `/api/quick-login` with the SSO cookie and captures the
new `PHPSESSID` from `Set-Cookie` (an in-page `fetch` cannot read that header).

### AC.10-2 Work orders, parts and history — the full route/endpoint map (SV-9304, 2026-09-17)

Everything below was discovered the hard way once. **Do not re-derive it.**

**Move a part.** Two endpoints, and the dialog picks between them on `part_category`, so to the user
it is one button:
```
POST /api/work-orders/part/move-part-to-line      {"part_id":"<work_order_part_id>","target_line_id":"<line>"}
POST /api/work-orders/part-request/move-to-line   {"part_request_id":"<request>","target_line_id":"<line>"}
```
`part_id` is the **`work_order_part_id`** (the staged part), *not* the request `id`. A `quantity` in
the body is **silently ignored** — `quantity: 99` against a qty-2 request returns 200 and moves the
whole request. There is no partial-move parameter.

**⚠️ SPLIT A WORK ORDER — the control needs TWO CLICKS on the same menu entry.** This is the
`/lines` tab, and it is how a line *and its parts* end up on a brand-new work order:
1. tick `[data-test-id="line_checkbox_<lineId>"]` (verify `aria-checked="true"`),
2. click `[data-test-id="button_line_bulk_action"]` (the ⋮ beside the select-all box),
3. click `[data-test-id="menu_item_split_wo"]` **TWICE** — the first click arms it and the menu
   **stays open** with no dialog and no request; the second click fires it. One click looks like it
   worked and silently does nothing.

**⚠️ THE LINE TICK BOX IS `opacity: 0` UNTIL YOU HOVER THE ROW** (measured 2026-09-17: all three
`line_checkbox_*` elements report `opacity:"0", visibility:"visible"` at rest and `opacity:"1"` after
`.hover()`). It is *in* the DOM and clickable by selector, so automation never notices — but a human
reading your reproduction steps sees no tick box at all and stops there. **Say "hover the line, then
tick the box that appears" in any steps you write.**

**SEEDING A PICKED INVENTORY PART ONTO A LINE — the exact body that works** (2026-09-17; the
`part_number`/`core_charge` pair is the trap):
```
POST /api/work-orders/part/make-request
  {work_order, line, description, quantity:1, part_source_type:"inventory",
   inventory_part_id, sell_price, cost, part_category_id}            -> 201, status "received"
```
`part_category_id` is **required** (without it the same body 500s, not 400s). **Do NOT send
`part_number` or `core_charge:0`** — either makes it 400 `"This value should be greater than 0."`,
which names no field and reads like a price problem. The server fills the part number and the
description from the inventory part. It comes back **`status: "received"`** with no pick step because
*Administration → Settings → Work Orders → "Automatically Pick Inventory Parts"* is on, so one call
gives you a part that is genuinely out of stock and therefore has Part History.
`GET /api/work-orders/lines/{woId}` does **not** list a received inventory part under the line, so
check the state on the screen (`/workorders/{id}/lines`) or you will think the seed failed.

It sends `POST /api/work-orders/split {"ids":["<lineId>"]}` and the browser navigates to the new work
order. Same two-step-confirm family as the §U.0b trap and the SV-8527 menu. **Click by coordinate**
(`page.mouse.click` on the element's rect centre) — Playwright actionability clicks are unreliable on
these Quasar menus.

### §AC.10b — Part History and work-order history: the response shapes, the id-carrying test-ids, and the event vocabulary (SV-10158, 2026-09-22)

**Two different history surfaces, two different shapes. Reading the wrong key returns `[]` and looks
exactly like "the product wrote nothing" — which is a false FAIL waiting to happen.**

```
PART history       GET /api/parts/history/{inventoryPartId}
                     ?pagination[rowsPerPage]=30&pagination[page]=1
                     &pagination[sortBy]=&pagination[descending]=false&search=
                   ->  data.collection[]          <-- collection
WORK ORDER history GET /api/work-orders/{workOrderId}/history?...same pagination...
                   ->  data.history[]             <-- history, NOT collection
WO LINES           GET /api/work-orders/lines/{workOrderId}
                   ->  data.collection[], and each row's id field is  line_id  (not id)
```
Every entry carries `{id, eventType, eventName, ...}`; **diff by `id`** before/after rather than by
count, so a concurrently-written row cannot be mistaken for yours.

**The event vocabulary seen on these two surfaces** (useful for asserting "the right kind of entry"):

| eventType | eventName | rendered |
|---|---|---|
| `part.moved_to.work_order` | `Moved` | `Moved 2 from WO # S2-17435 to WO # S10158-17581` |
| `work_order.split_to` | `Split to` | on the ORIGINAL work order, one per split performed |
| `work_order.split_from` | `Split from` | on the NEW work order |

A **split** and an ordinary **Move** produce the *same* `eventType` and the *same* wording — they
differ only in the quantity, so never try to tell them apart by the entry text.

**⭐ THE STAGED PART'S ⋮ CARRIES BOTH IDS IN ITS `data-test-id` — this is the cheapest way to get a
`work_order_part_id` out of the DOM:**
```
button_part_context_menu_<workOrderPartId>_line_<lineId>
```
So `[...document.querySelectorAll('[data-test-id^="button_part_context_menu_"]')]` on
`/workorders/{id}/lines` gives you every staged part **and** the line it sits on, in one read — no
API call, no guessing which `id` the move endpoint wants (§AC.10: it wants the `work_order_part_id`).
It doubles as the **seeding gate**: if that menu is absent after seeding, the part is **not staged**
and any "no history was written" conclusion is invalid (the §AC.9 auto-pick trap).

**⚠️ A PART REQUEST INHERITS THE STATUS OF THE LINE IT SITS ON — seed onto an AUTHORIZED line.**
Seed an inventory request onto a line that is still *quoted* and the request comes back
`status: "quoted"`: not orderable, not pickable (`pick-inventory-parts` answers **400** *"Part request
… is not available to pick."*), and therefore **not inventory-linked**, so nothing is ever due in its
Part History. Authorize the line first —
`POST /api/work-orders/lines/change-lines {workOrderId, lines:[lineId], field:"status",
value:"authorized"}` — and the same seed comes back **`in_stock`** and picks cleanly
(`{"pickedCount":1}`). This bit twice on 2026-09-22, each time producing a convincing false
"the product wrote no history".

The same gate blocks removal at the other end: `POST /api/work-orders/part/perform-request-status-action`
answers **400 `"This action can only be performed on the authorized lines."`** for *every* action —
`cancel`, `delete`, `remove`, `decline` and an invented one alike — when the line is not authorized.
So a request seeded onto a quoted line **cannot be tidied away through that endpoint either**; it
holds no stock, so the honest move is to leave it and say so rather than authorize a production line
purely to delete debris.

**⚠️ THE SERVER OVERWRITES YOUR `description` ON AN INVENTORY REQUEST** with the inventory part's own
description — so a cleanup pass that filters on `ZZAUTOTEST …` finds **nothing**. Match on
`inventory_part_id` instead.

### §AC.10c — ⭐ DRIVE THE API FROM INSIDE THE AUTHENTICATED PAGE — stop juggling cookies entirely

When a pass needs both the screen and the API (most of them do), do **not** keep a parallel curl
cookie jar. The browser already holds a live session; borrow it:

```js
export function mkApi(page){
  return async (method, path, body) => await page.evaluate(async ({m,u,b}) => {
    const r = await fetch('https://<env>api.qa.shopview.com' + u, {
      method: m, credentials: 'include',
      headers: b ? {'Content-Type':'application/json'} : {},
      body:    b ? JSON.stringify(b) : undefined });
    let j = null; try { j = await r.json(); } catch(e) {}
    return { status: r.status, body: j };
  }, {m:method, u:path, b:body||null});
}
```
**Why it is worth making the default:** it is immune to the PHPSESSID rotation described in §AC.9
(there is only ever one session, and the browser owns it), it never 409s mid-run, and interleaving
"seed by API → act on the screen → verify by API" costs nothing.

**The one thing it CANNOT do** (§"AUTH" rule 6): an in-page `fetch` cannot read `Set-Cookie`, so it
cannot capture a rotated session. That is the *only* case that still needs a direct node fetch —
everything after the session exists should go through the page.

### §AC.11 — SEEDING A PARTIALLY-RECEIVED PART REQUEST (the "split part request" state) — 5 steps

The state a part-request move needs in order to *split*: ordered 3, received 1, 2 still awaiting. The
move endpoint takes no quantity, so this is the only way to get there. **Proven end to end
2026-09-17 on `sv9304`, after reporting it as unproducible — it takes about twenty minutes.**

1. **Add a part request on a line** with a **unique part number** and **Source = Vendor**, quantity 3.
   UI: the line's *New Part Request* dialog. API:
   `POST /api/work-orders/part/make-request {work_order, line, description, quantity:3,
   part_source_type:"vendor", part_number:"<unique>", part_category_id, cost, sell_price}` → 201,
   status `authorized_to_order`.
2. **Order it** — the row's *Order* button, or
   `POST /api/work-orders/part/perform-request-status-action {part_request_id, action:"order"}` → 201.
   The response carries the **`orderId`** you need next; status becomes `waiting_to_receive`.
3. **Open the purchase order and click Receive** — `/order/{orderId}`, then
   `[data-test-id="button_receive_order"]`. **The `?receive=1` query on its own does NOT render the
   receive form; the button click does.**
4. **Fill everything, then lower the quantity.** On the receive form: the item's checkbox is
   **already ticked** (clicking it *unticks* it and removes the qty input), so leave it. Pick a
   **Vendor** (`select_assign_vendor_<orderId>` — click it and pick from the list; typing into it
   filters to "No results"), type a **vendor invoice number** (`input_invoice_<orderId>`), then set
   `input_qty_<itemId>` from 3 to **1**. **The Receive button enables only once vendor + invoice are
   both filled** — and hovering it while disabled names exactly what is missing:
   *"This PO still needs: an assigned vendor, a vendor invoice number."* Click
   `button_receive_po_<orderId>` → `POST /api/orders/receive-requested-parts`.
5. **Confirm the split.** `GET /api/inventory/orders/{orderId}` → order status **`partial_delivery`**,
   item `quantity_ordered 3.00 / already_received 1.00 / quantity_remaining 2`, and the work order's
   Parts tab shows **two rows**: qty 1 *Received* and qty 2 *Awaiting*.

**Then move the awaiting row:** its kebab is
`button_requested_part_context_menu_<partRequestId>_line_<lineId>` → `menu_item_move_requested_part` →
a dialog with `select_work_order_select` (cross-work-order is supported here), `select_move_part_target_line`
and `button_move_part_action`. **`button_move_part_action` is ANOTHER TWO-CLICK control** — the first
click does nothing and fires no request, exactly like *Split work order*. It sends
`POST /api/work-orders/part-request/move-to-line {partRequestId, target_line_id, target_work_order_id}`.

**⚠️ THE WORK ORDER LOG DIALOG SCROLLS SIDEWAYS — ITS DETAILS COLUMN IS NOT LOST, AND SAYING SO IS A
FALSE FINDING.** The dialog is a fixed **608 px** card whatever the viewport, and its table is **885 px**
wide, so `Details` is clipped on arrival and a **horizontal scroll bar sits along the bottom of the
dialog**. Widening the browser does nothing; the card does not grow. To capture the full text for
evidence, scroll the inner container and screenshot again:
```js
await p.evaluate(() => { const s = document.querySelector('.q-dialog .q-table__middle');
                         s.scrollLeft = s.scrollWidth; });   // 0 -> 327, then screenshot
```
Two shots — landing position and scrolled — show both what a reader first sees and the complete entry.
**Do not paste a typed-out transcription of the clipped column into an exhibit**: the app's own
rendering is the evidence, and a caption claiming the column "cuts off" is wrong (QA lead, 2026-09-17,
pointing at the scroll bar in a screenshot).

**History endpoints, and they do NOT share a payload key:**
```
GET /api/work-orders/{id}/history          -> data.history     []
GET /api/work-orders/lines/{id}/history    -> data.history     []
GET /api/parts/history/{inventoryPartId}   -> data.collection  []   <-- different key
```
Read both keys or you will report an empty log that is really a wrong lookup. A work-order history
row carries **92 fields** on this branch (85 on production); `workOrderNumber` holds the work order's
**UUID, not its number**, on *every* event type — that is long-standing, not a bug in whatever you are
testing.

**Parts on a work order** — the listing nests two levels deep and `part_number` is often `null`, so
walk the structure rather than sniffing for a field:
```
GET /api/work-orders/{id}/parts/list-requests-by-line?search=&filters[0][field]=work_order&filters[0][value]={id}
    -> data.collection[].part_requests[]
```

**Other contracts proven this pass:**
```
POST /api/work-orders/{id}/pick-inventory-parts  {"part_request_ids":["<id>"]}   (that exact key)
POST /api/work-orders/part/perform-request-status-action  {"part_request_id":"<id>"}  -> waiting_to_receive
POST /api/work-orders/part/change-request  {"id":...}   refuses a received request:
     "Part requests can't be modified once received."  — so price a part AT CREATION, not after
POST /api/inventory/parts/cycle-count  {"part_quantities":[{"id":"<part>","bins":[{"id":"<bin>","quantity":N}]}]}
     — the way to give a part stock; note `bins`, and `id` inside it (not bin_location_id)
POST /api/part-sales/move  {"part_request_ids":[...],"work_order_id":...,"target_work_order_id":...}
```

**Useful `data-test-id`s on the work order screens:** `link_lines_tab` · `link_part_requests_tab` ·
`link_history_tab` · `button_work_order_nav_bar_menu` (⋮ → `menu_item_audit_log`, the Work Order Log
dialog) · `button_line_bulk_action` · `line_checkbox_<lineId>` · `button_new_line` ·
`button_download_invoice` / `button_print_invoice` / `button_send_email` / `button_invoice_settings`
on the Finance tab.

⚠️ **`/workorders/{id}/history` is not a real route** — it renders an empty table and fires no
request. The audit log is a **dialog**, reached through the ⋮ menu. Do not conclude "no history
rendered" from that URL.

## §AE-2 — CORE RETURNS: seed one from scratch, on a part sale or a work order (QA lead's recipe, 2026-09-18)

**Seeding a core return is the gate on every returns/credits test. Both routes below were driven end
to end on `sv9610`; do not re-derive either.**

### AE.1 — THE PART-SALE ROUTE (the QA lead's own process, verified 2026-09-18)

1. **Parts → Part sales** → create a part sale for a customer.
2. **Add Part** → the **New Part Request** dialog. Use a **part number you have never requested
   before** on that organisation — a repeat number matches an existing catalogue/inventory part and
   the vendor and core fields then behave differently. Set **Source = Vendor**, pick any vendor, fill
   every required field (Description, Quantity, Cost, Sell Price, Category), and put **1** in
   **Core Charge**. **Save & Close.**
3. Click **Authorize** at the top right if the button is showing.
4. From the far right of the part row click **Order**, then **Receive** — **for the main part**.
5. On the receive screen enter the **vendor invoice number**, then click **Receive**.
6. Now **return the WHOLE part**: the **return (reply) icon** on the main part row. The core travels
   with it — this is the step that moves the core into Returns.
7. **Parts → Returns** now carries **two new rows**: the part itself and its
   `Core for <description>`, both at the returned quantity.

### AE.2 — THE WORK-ORDER ROUTE

1. On a **work order** line, **+ Add Part** → the same New Part Request dialog with a **Core Charge**
   value, Source = **Vendor**. Save & Close.
2. **Order** the part, then **Receive** it.
3. When it asks **OK or Not OK**, click **NOT OK**.
4. The core appears under **Parts → Returns**. Tick the core row, open the row's **⋮** menu and choose
   **Return to inventory** or **Delete Return**.

### AE.3 — The facts behind both routes

**A CORE CHARGE MAKES TWO PART REQUESTS.** One part with `core_charge > 0` creates the part request
**and** a second request described `Core for <description>` with `is_core_charge: true`. They land as
**two items on the same purchase order** and both settle on one receive.

**ONLY THE ORDINARY PART ROW CARRIES A RETURN ICON.** On a part sale the core row has
`input_core_charge_{woPartId}` but **no** `button_return_part_request_{woPartId}`. **That is not a dead
end** — returning the whole part sends the core to Returns with it (AE.1 step 6). ⚠️ An earlier version
of this section concluded from the missing icon that cores had to be seeded on a work order. **That was
wrong**; the QA lead supplied the part-sale process above and it works.

**TWO DIFFERENT RECEIVE SURFACES:**
* **The work order's own "Receive parts" modal** (driven from the WO): the part row **and** its
  `Core for …` row are both editable — Cost, Qty Ordered, Qty Received per row, then
  **Receive Parts (n)**.
* **The purchase-order receive screen** (`/order/{id}?receive=1`): the core row's
  `input_qty_{orderItemId}` is **`disabled: true`** and pre-filled to match the parent part. You
  cannot type into it and a script that fills every `input_qty_*` will hang on it — **read `.disabled`
  first and skip it.** The receive still posts **both** rows: the payload carries `quantity_received`
  for the core item alongside the part.

**Controls (`data-test-id`), part-sale parts tab:** `button_add_part` ·
`checkbox_part_request_<woPartId>` · `input_description_<id>` · `input_part_number_<id>` ·
`input_quantity_<id>` · `input_cost_<id>` · `input_core_charge_<id>` · `input_sell_price_<id>` ·
`select_part_category_<id>` · `select_vendor_<id>` · **`button_return_part_request_<id>`** (the reply
icon) · `button_part_request_menu_<id>` · `button_bulk_action_menu` · `button_part_sale_nav_bar_menu`.

**The return dialog:** `input_return_reason` · `input_return_quantity` · `button_confirm_dialog`, and
it posts **`POST /api/work-orders/part/make-return-request`**. ⚠️ Scope the selectors to those exact
ids — a loose `/quantity/` match grabs the row's own `input_quantity_<id>` behind the dialog, and a
loose `/save|confirm/` match grabs `button_save_vehicle` in the header.

### AE.4 — Crediting a core return: the core is credited WITH its parent part, never on its own

Reached from **Parts → Returns → tick a row → Receive Credit**, which opens
`/parts/confirm-return?ids=<returnId>` ("Process Return").

⚠️ **WHICH ROW YOU TICK CHANGES WHAT YOU CAN DO — measured on `sv9610`, 2026-09-18:**
* Tick the **`Core for …` row on its own** → the screen shows **one** item and its
  `input_received_quantity_0` is **`disabled: true`**, pre-filled at the full outstanding quantity.
  **A core return cannot be part-credited by itself**; the only thing you can post is all of it.
* Tick the **parent part's row** → the screen shows **two** items:
  `input_received_quantity_0` = the part, **editable**, and `input_received_quantity_1` = its core,
  **`disabled: true`** and mirroring the part. So the **instalment quantity is typed on the part row
  and the core follows it** — the same parent-follows rule as the receive screen in AE.3.

⚠️ **A DUPLICATE CREDIT MEMO NUMBER IS REJECTED, AND THE MESSAGE DOES NOT SAY SO.** Re-using a
`credit_memo_number` that already exists gives **HTTP 400** and a red toast reading only
**"Failed to post credit — An error occurred while processing the return. Please try again or contact
support."** Check `GET /api/inventory/returns` for the number before calling that a defect; in a
scripted instalment loop, give every instalment its own memo number.

**Do not read "disabled" as a defect.** It is the product's rule that a core moves with its part.
A script that types into `input_received_quantity_0` after ticking a lone core row will report the
field reading back unchanged — that is the lock, not a failed keystroke.

**Two entry gotchas on that quantity box:**
1. It holds a **2-decimal formatted value** (`"3.00"`), so an exact string compare of the read-back
   against `"1"` fails **even when the typing worked** — compare with `parseFloat`.
2. Playwright's `fill()` **times out after 30 s** on the disabled variant rather than erroring
   immediately — read `.disabled` first and skip, exactly as on the receive screen.

**Endpoints:** returns list `GET /api/work-orders/part/list-return-requests` (**GET only — a POST
answers 405**; the row's `quantity` is the **outstanding** amount and drops as credits are posted) ·
credits list `GET /api/inventory/returns` · posting a credit `POST /api/inventory/returns/create`.
**Process Return controls:** `button_confirm_return_vendor` · `select_vendor` ·
`input_packaging_slip` · `input_credit_memo_number` · `input_received_quantity_<n>` ·
`input_return_note` · `button_post_credit`. The **Credits** tab is `tab_credits`; a row's ⋮ is
`button_manual_return_actions_<id>`; the list checkbox is `return_request_checkbox_<id>`.

**The purchase-order receive screen:** `select_assign_vendor_<orderId>` ·
`input_invoice_<orderId>` · `date_input_invoice_date_<orderId>` · `checkbox_select_all_<orderId>` ·
`checkbox_item_<orderItemId>` · `input_qty_<orderItemId>` · `button_receive_po_<orderId>`; it posts
`POST /api/orders/receive-requested-parts` and the toast reads **"Received Parts"**.

**ALWAYS READ THE ACCEPTED-QUANTITY FIELD BACK BEFORE POSTING.** On SV-9610 a run that looked like the
bug surviving was my own input not landing: the credit posted **$160.44** (the whole 2 units) instead
of one unit's **$80.22**, so the return completing was correct. Read the field's `.value` back and
abort if it is not what you intended — and when a return "vanishes", check the **posted credit amount**
before calling it a regression (Rule 75).

## §AH — CUSTOMER CREDITS: issue one, attach it to an invoice, cancel it, and read its state (proven 2026-09-18, SV-9697)

**Everything below was driven end to end on `sv9697`. Do not re-derive any of it.**

### AH.1 — Where credits live (and the tab that does not exist)

There is **no "Credits" tab** on a customer. Credits sit on the customer's **Invoices** tab, mixed in
with invoices and told apart by the **Type** column (`Invoice` / `Credit`). A credit created against a
part sale shows its origin inline as **`CM9697-4198 - P9697-250`**.

⚠️ **The tab defaults to "Open only", which HIDES voided credits.** Toggle it off, or you will read a
customer's history and conclude a credit never existed. The same applies to the API:

* `GET /api/customer-account/list-unpaid-transaction?accountId=<id>` → **open rows only**
* `GET /api/customer-account/list-unpaid-transaction?accountId=<id>&openOnly=false` → **everything**,
  each row carrying `type` · `status` (`unapplied` / `voided` / `paid` / `fully_consumed`) ·
  `amount` · `balance` · `invoice_number` · `memo` · `origin_invoices[]`.

**`GET /api/credit-memos` is POST-only and answers 405.** There is no collection read — use the
transaction list above, or `invoiceCredits` on the work-order view (AH.4).

### AH.2 — Issuing a credit: the dialog has two completely different modes

⋮ (`button_part_sale_menu`) → **Issue Credit**. The checkbox
**`checkbox_credit_memo_type_parts`** ("Parts are being returned") is **ticked by default** and
decides which dialog you get:

* **Ticked → a parts credit.** A table of the invoice's parts with
  `input_parts_return_quantity_<woPartId>`, `input_parts_return_restocking_fee_<woPartId>` and a
  `checkbox_select_parts_<woPartId>` per row, plus
  `currency_text_parts_return_{subtotal,tax,total}`. **If the part sale has no received parts the
  table reads "No parts on this invoice are available for credit" and Issue Credit stays disabled.**
* **Unticked → an amount-only credit.** The table is replaced by a single
  **`input_credit_memo_amount`** (validation: *"Amount cannot be lower than 0.01"*).

Both then offer `radio_credit_memo_outcome_hold` (**Issue Store Credit**) /
`radio_credit_memo_outcome_refund`, `input_credit_memo_reason`, and `button_confirm_dialog`.

⚠️ **A `Core for …` row can be ticked but cannot be credited on its own** — the totals stay
**$0.00** and Issue Credit stays **disabled**. A core is credited with its parent part, the same
parent-follows rule as §AE.4's Process Return screen. **This is the product's rule, not a defect.**

⚠️ **TICKING A ROW IS NOT THE SAME AS SELECTING IT — VERIFY BY THE TOTALS.** Two failures, both mine:
a **coordinate click** computed before scrolling landed on the *wrong* row (I ticked the core and
credited the $546 part), and a synthetic **`element.click()`** on the Quasar checkbox wrapper ticked
the row visually while the Vue model stayed empty (totals `$0.00`, Confirm disabled). The working
form is **`locator.scrollIntoViewIfNeeded()` → fresh `boundingBox()` → `page.mouse.click()` at the
centre**, and then **read `currency_text_parts_return_total` back before confirming**. The row text
you print is what you *aimed at*; the total is what the app *heard*.

### AH.3 — Creating a credit by API, and the ONE field that attaches it to the invoice

`POST /api/credit-memos`, **camelCase**, captured from the UI:

```json
{"customerAccountId":"<accountId>","amount":12,"reason":"…",
 "originKind":"invoice","originInvoiceId":"<invoiceId>","originDate":"2026-09-18T06:00:00.000Z"}
```

An empty body answers `{"customer_account_id":"Missing required parameter"},{"amount":"Missing
required parameter"}` — **the error names snake_case while the endpoint accepts camelCase**, so the
validation message is not the field list to send.

⚠️ **`work_order_id` and `invoice_id` are accepted and SILENTLY IGNORED.** The credit is created
(HTTP 201) but floats free: it never appears in `invoiceCredits` and cannot block or be cancelled by
a reverse. **`originInvoiceId` is the only field that attaches it.** Get the invoice id from
`invoice_id` on the work-order view, or from `POST /api/invoices/create`.

### AH.4 — Reading whether a credit blocks a reverse (the SV-9697 fields)

`GET /api/work-orders/view/{id}` → `data.work_order` now carries:

```json
"invoiceCredits":[{"number":"CM-4198","amountCents":1400,"status":"open","statusLabel":"Open",
                   "blocksReverse":false,"autoVoidedByReverse":true}],
"reverseBlockedByCredits": false
```

`status` is one of `open` · `voided` · `fully_consumed`. **Only `fully_consumed` sets
`blocksReverse`.** The legacy single flag **`has_part_sale_credits`** is still in the payload and is
what the pre-fix front end greyed the button out from — useful for proving the fix: it can read
`true` while `reverseBlockedByCredits` is `false`.

### AH.5 — Cancelling a credit (what the customer does himself)

On the customer's Invoices tab each credit row carries `button_print_credit_memo_<id>`,
`button_cash_out_credit_<id>` and **`button_delete_credit_<id>`** (the red bin).

⚠️ **The bin opens a dialog titled "Reverse Credit" whose confirm button is labelled `REVERSE`,
not Delete or Confirm.** A confirm-matcher of `/yes|confirm|delete|ok/i` finds nothing and the run
exits having changed nothing while looking like it worked. Match `/^(yes|confirm|delete|ok|reverse)$/i`
on the **trimmed** label. It posts **`POST /api/credit-memos/{id}/void`** and the credit becomes
`voided`.

### AH.6 — Spending a credit: the route that does NOT work

Customer → Invoices → tick an invoice row (`checkbox_transaction_<id>`) → **New Payment**.

* **New Payment is disabled until a row is ticked**, and **Make Payment stays disabled until a
  Payment Method is chosen** — the dialog says *"Payment method is a required field"*.
* Methods offered: `EFT · Visa · Cash · E-transfer · Check · Gift card · Amex · Debit · Payroll
  deduction · Mastercard · Applied credit · Exmerce`.
* Fields: `input_payment_amount` (per-invoice allocation), **`input_manually_entered_credit`**
  ("Amount to credit"), `button_make_payment`, `button_send_to_terminal`.

⚠️ **MEASURED, 2026-09-18: paying with method "Applied credit" and an Amount to credit of $39.00
posts the payment (`POST 201 /api/customer-account/create-customer-payment`) and drops the invoice
balance $99.75 → $60.75, but draws down NO credit memo** — all three attached credits stayed
`unapplied` at full balance. **So this is not how you make a credit `fully_consumed`.** If you need a
spent credit for a test, the only ones on `sv9697` came with the seed data (CM-3956 · CM-2190 ·
CM-2191 · CM-2177 · CM-2070). Whether the payment behaviour is correct is an open question, not a
recorded fact.

### AH.7 — Part-sale status and invoice sequencing (the three refusals, measured 2026-09-18)

Seeding a part sale to the point where it can carry a credit means walking a fixed order. Each wrong
turn answers with a different refusal, and none of them says what to do next:

1. **A brand-new part sale has NO line.** `POST /api/part-sales {company_id}` returns an id, but
   `GET /api/work-orders/{id}/parts/list-requests-by-line` returns **`{"collection":[]}`** — so the
   `line` that `POST /api/work-orders/part/make-request` demands does not exist yet, and there is no
   API route to it. **Add the first part through the UI** (`button_add_part`, §AE.1 step 2); the line
   is created as a side effect and every later part can go by API.
2. **`status:"authorized"` is not a part-sale status.** `POST /api/work-orders/change-status
   {id, status}` answers **`{"statusValid":"Wrong status name"}`**. The value that works is
   **`"complete"`** (and the field is **`id`**, never `work_order_id` — that gives
   *"Work Order ID is missing."*). Authorizing for the ORDER flow is a different thing entirely:
   the UI button `button_part_sale_action_authorized`, which posts
   `POST /api/work-orders/lines/change-status`.
3. **`POST /api/invoices/create` refuses anything not Complete** — **`{"error":"Work order is not
   complete."}`**. So the order is always: add first part in the UI → (order/receive if the test needs
   received parts) → `change-status` to `complete` → `invoices/create`.

**Re-invoicing after a reverse works** — the same `invoices/create` call succeeds again and returns a
**new** `invoice_id`. ⚠️ **Credits attach to the invoice, not the part sale**, so anything you attached
before the reverse is orphaned from the new invoice: re-read `invoice_id` and use the new one in
`originInvoiceId` (§AH.3). The re-invoiced balance also reflects any credited parts — a $645.75 part
sale whose $546.00 part had been credited re-invoiced at **$99.75**, not $645.75.

### §AH.8 — Spending a credit memo, deposits, and picking an inventory part (SV-9697, 2026-09-18)

**Applying a credit to an invoice — there is NO "apply credit" button.**
Customer → **Invoices** tab → tick the **invoice** row *and* the **credit** row → **New Payment**.
The dialog lists the credit under the invoice with the hint **"Fully consumed"** and subtracts it
from the amount due; pick a payment method and pay the remainder.
`POST /api/customer-account/create-customer-payment`. The credit goes `open → fully_consumed`.
Any held **deposit** on the account is offered in the same dialog and is ticked by default —
**untick `checkbox_select_transaction_<depositId>`** if you only want the credit applied.
⚠️ The **"Applied credit" payment method** is a different thing: it creates a **held deposit**
marked *Excess Payment* and consumes no credit memo. It is not the apply flow.

**Un-applying:** Customer → **Payments** tab → the payment/refund row's bin icon, tooltip
**"Remove"** → *"This action will reverse the payment for all invoices associated with it…"* →
Reverse. `POST 201 /api/customer-account/reverse-customer-payment`. A refunded credit returns to
`open` and any reverse-block it caused clears.

**Deposits.** List: `GET /api/customer-deposits/list?accountId=<customer_account_id>` — note
**`accountId`, camelCase, and the CUSTOMER-ACCOUNT id**, not the customer id. Create:
`POST /api/deposits {work_order_id, amount, payment_method, deposit_date, memo?}` → 201 (the
deposits table has no create control). Reverse: `POST /api/deposits/{id}/reverse`.
**The Reverse control is disabled by design** when the deposit is `held` with **no work order** and
raised by a payment (an *Excess Payment*), or when it is `applied` — each with its own tooltip. Only
an ordinary held deposit (e.g. one taken against a work order) is reversible.

**Picking an inventory part on a part sale — adding it is not enough.**
Add Part → Source **Inventory** → bin quantity → Save creates a **Quoted** request and **stock does
not move**. Then **Authorize** the part sale: the row becomes **In Stock** and grows a **Pick**
action. **Only Pick moves stock** (`POST 201 /api/work-orders/part/perform-request-status-action`),
after which the row reads **Received**. Verify with
`GET /api/inventory/parts?search=<partNumber>` → `data.collection[0].quantity`.

**Issue Credit dialog: the part checkbox ignores clicks.** Neither a coordinate click nor
Playwright's actionability click changes `aria-checked` on
`checkbox_select_parts_<workOrderPartId>`. **Focus the element and press `Space`.** Only then does
the row's `input_parts_return_quantity_<id>` appear (pre-filled) and the totals leave $0.00.

### AC.12 ⚠️ RECEIVING PARTS: the screen the product actually uses (staging + branches, proven 2026-09-22)

> Two sections used the name §AC.12. The other one is now **§AC.12-2** (Purchase orders, part pickers and the parts catalogue (proven 2026-09-29, SV-9658)). An older note saying "§AC.12" may mean either.

**There are TWO receive surfaces and only one of them is the product's path for a part sale or a work
order's requested parts. Getting this wrong cost most of a pass and produced a false "the environment is
broken" report** (playbook §U.0, question 2).

**THE PATH THAT WORKS — the Part Requests tab:**

1. `/parts/part-sale/{partSaleId}/part-requests` (work orders: the Parts tab equivalent). Each awaiting
   row carries a **Receive** button, test id **`button_part_request_action`**.
2. Clicking it opens a **Receive parts** panel *in place*, grouped by vendor. Control ids all carry the
   **vendor-group id** as a suffix, and the part rows carry the **order-item id**:
   * `input_invoice_number_<groupId>` — Vendor Invoice Number
   * `date_input_invoice_date_<groupId>` — prefilled with today; only fill it if `inputValue()` is empty
   * `input_note_<groupId>` · `input_tax_<groupId>` · `select_assign_vendor_<groupId>`
   * `input_cost_<itemId>` · **`input_quantity_<itemId>`** (Qty Received) · `checkbox_receive_part_<itemId>`
   * **`button_receive_vendor_<groupId>`** — the *Receive Parts (n)* button
3. Discover both ids at runtime rather than hard-coding: take `button_receive_vendor_` and
   `input_quantity_` off `$$eval('[data-test-id]')` after the panel opens.
4. It posts **`POST /api/orders/receive-requested-parts`** → **200**, and the row flips to **Received**.
   Payload: `{vendor_id:<groupId>, invoice_number, invoice_date (ISO), note, total, tax, items:[ …full
   row objects… ]}`.

**THE PATH THAT DOES NOT — `/accept-delivery/{orderId}`:** it renders, its form fills, and its
**`POST /api/inventory/orders/accept` returns 500** even as Quick-login Admin on an order that has a
vendor. Its payload is camelCase with `items` as a JSON **string**
(`{id, invoiceNumber, invoiceDate, note, items:"[…]", total, orderStatus:"fulfilled", tax}`) — note the
server's empty-body validator answers in **snake_case**, so probing it that way produces a confidently
wrong 400. Do not use this route, and do not report its 500 as an environment fault.
*(The third link the QA lead named, `/order/{orderId}?receive=1`, is the purchase-order screen's own
receive entry — same destination as the panel above.)*

**Completing a work order so it can be invoiced** needs BOTH, as separate calls:
`POST /api/work-orders/change-mileage {work_order_id, mileage:'100000'}` **and**
`POST /api/work-orders/change-engine-hours {work_order_id, engine_hours:'120'}` (both → 201). Passing
`engine_hours` to `change-mileage` returns 201 and silently does nothing. Then
`lines/change-status → complete` (which on some builds auto-completes the work order) and
`work-orders/change-status {id, status:'complete'}`. **And read §R.7a first: without a customer contact
the invoice path dies with a disabled button and two 500s.**

**Cross-location facts worth keeping:** `POST /api/work-orders/create` **ignores the `workplace_id` you
pass** and uses the session's — switch first with
`POST /api/iam/change-location {workplace_id, workplace_timezone}`. A credit memo is likewise created in
the session's workplace (its number gains that shop's prefix, `CM2-` / `CM3-`) and **a credit created in
one location does not appear in the customer's Invoices tab when you are signed into another** — which
will silently drop it out of a payment selection.

### §AC.13 — INVENTORY AVERAGE COST: the surface, the endpoints, and four traps (proven 2026-09-22, SV-8447/SV-9940)

> Two sections used the name §AC.13. The other one is now **§AC.13-2** (Work-order fees & discounts: controls, endpoints, and the QuickBooks advanced-mode guard (). An older note saying "§AC.13" may mean either.

**The screen.** `/parts/inventory` — the list carries an **Average Cost** column. Search with
`?search=<part number>`; the URL is honoured on load, which is far cheaper than paging.

**Reaching a part's row and its two different dialogs — this catches people out:**
- every row has `button_part_history_<partId>`;
- **clicking that button opens PART HISTORY**;
- **clicking the row ~260 px to the right of it opens the EDIT dialog.**
  Same row, two destinations. `p.mouse.click(hb.x+260, hb.y+hb.height/2)` for the editor.

**Edit dialog controls** (there is no "Fixed Sell Price" toggle — the flag is derived):
`input_average_cost` · `input_sell_price` · `input_core_charge` · `input_min` · `input_max` ·
`select_catalogue_part` / `select_vendor` / `select_category` / `select_tags` ·
`select_bin_location_<n>` + `input_quantity_<n>` · `button_add_bin_location` ·
`button_confirm_dialog` (Save) · `button_cancel_dialog`.
Save posts **`POST /api/inventory/parts/change`**; Average Cost travels as **`purchasePrice`**.

**Part History** is **`GET /api/parts/history/{partId}?pagination[rowsPerPage]=30&pagination[page]=1&…`**
— found by opening the screen and watching the request. Blind probes at
`/api/inventory/parts/{id}/history` return **404** and `/api/inventory/parts/history?partId=` returns
**500**; neither is the route (§U.1 — capture, do not guess).

**Receiving into inventory** — `/order/{orderId}?receive=1`:
`input_invoice_<orderId>` · `date_input_invoice_date_<orderId>` · `input_qty_<orderItemId>` (prefilled
with the ordered quantity) · `input_tax_<orderId>` · **`button_receive_po_<orderId>`** →
**`POST /api/inventory/orders/accept`** `{id, invoiceNumber, note, total, tax, items:[…]}` → **201**.
**Cost is READ-ONLY on this screen** (rendered `$20.69000`, five decimals) — it comes from the
purchase order, so nothing on the receive form can alter a unit cost.

**Average cost on receipt is a plain weighted average, and it is exact** (four cases, 2026-09-22):
zero-stock parts take the PO cost verbatim (`$1.34`, `$2.11`, `$4.19`); a part with 4 at `$3.25`
receiving 10 at `$2.97` lands on `$3.05` = (4×3.25 + 10×2.97)/14. If a result does not reconcile,
**solve for the opening quantity** — on a part whose history carries cycle counts and a negative
unassigned bin the valuation used 3 where the list displayed 1.

**THE FOUR TRAPS:**
1. **The Average Cost column sits around x≈1900.** At a 1600-px viewport it is **off-screen**, so a
   "screenshot of the value" contains no value. Read the cell's `getBoundingClientRect().x` and set
   the viewport wider (2560 works) *before* trusting any capture.
2. **`min` greater than `max` is silently rejected** — the save no-ops, nothing errors, and an
   "after" screenshot comes back **byte-identical** to the "before". Alternate min inside the
   existing max (e.g. 3↔4) when you need an unrelated-but-real edit.
3. **Changing Average Cost recalculates Sell Price from a markup and clears the fixed-price flag.**
   This is intended and Part History logs it (*"Average cost updated | Original cost … | Original
   sell price … | New sell price …"*). It also means a restore must put the **sell price** back too,
   in **its own save** — filling sell price in the same dialog as the cost loses a race with the
   recalculation and the sell price does not stick. Typing an explicit sell price restores
   `is_fixed_price = true`.
4. **A QA-branch API session cannot be minted with curl** — `POST /api/quick-login` returns **401
   `sso_required`** with raw cookies, and a failed attempt will overwrite a good `PHPSESSID` if you
   blindly capture `set-cookie`. **Boot the browser (its `button_quick_login_admin` works), then
   export `ctx.cookies()` to the cookie file** and curl with those. Recipe:
   `grab-session.mjs` in `build/sv8447-average-cost-2026-09-22/ev/`.

## §AI — WORK-ORDER LINE PRICING: Fixed Line Total / Fixed Labor Total, and where every control actually lives (proven 2026-09-22, SV-10035)

**Read this before hunting any line-level pricing control.** The one that cost an hour was hidden
behind a control nobody would guess, and three plausible routes to it are all dead.

### §AI.1 — Setting a FIXED LINE TOTAL (the QA lead's recipe, verified live)

It is a **Labor Rate option**, not a separate feature and not a menu entry.

1. Open the work order's **Lines** tab: `/workorders/{woId}/lines`.
2. **Click the LINE TITLE** — the line's Name/Description cell (`data-test-id="line_title"` inside
   that line's `<tr>`). This opens the **Edit Line** dialog. The line must **not** be Declined or
   Complete.
3. In that dialog open **`select_labour_type`** (labelled *Labor Rate*). The option list is the 30
   labour rates **plus two extra entries at the very bottom**:
   **`Fixed Labor Total`** and **`Fixed Line Total`**.
4. Choosing **Fixed Line Total** reveals three amount fields that were not there before:
   **`input_fixed_line_total`** · **`input_labor_portion`** · **`input_parts_portion`**.
5. Fill them and press **`button_save_close`** → `POST /api/work-orders/lines/change` → **201**.

**Proof the state took** (do this — Standing Rule 87's gate): the line's Total cell
(`line_total_cost_{lineId}`) becomes the fixed figure, and the work order's **Parts** figure
(`item_value_Parts`) becomes **the parts portion** instead of the real sum of the parts.
Observed: row total `$857.5` → **`$1000`**; WO Parts `$197.70` → **`$300.00`** for a
1000 / 700 / 300 split.

**Behaviour once set:** editing a part's sell price does **not** move the line total or the work
order figures — verified across `89.20 → 250.00 → 500.00`, a tab switch and a hard reload, all
four WO figures byte-identical. The part's **margin %** does move, which is how you prove the edit
reached the line rather than failing silently.

### §AI.2 — The three dead routes, so nobody re-walks them

- **The API is deliberately closed.** `POST /api/work-orders/lines/change-lines` answers
  **400 `{"error":"Currently only status field change is supported."}`** for *every* field name:
  `fixed_line_total`, `fixedLineTotal`, `fixed_price`, `is_fixed_line_total`, `line_pricing_type`,
  `pricing_type`. Use the Edit Line dialog (§AI.1), whose save endpoint is
  `/api/work-orders/lines/change`.
- **It is NOT a labour type.** All 34 rows of `GET /api/labour-types` were fetched and **none**
  matches `/fixed/i` — the two Fixed options are appended by the front end, so searching the
  labour-type list for them finds nothing.
- **"Edit labor" is the wrong menu entry.** The line's ⋮ (column 0 of the line row) opens
  *Request part · Add line note · Save as canned line · Story history · Audit log · Add inspection ·
  **Edit labor***. **Edit labor** opens a dialog carrying **only** `select_technician` — no rate,
  no fixed fields. The Rate cell in the lines grid (`$164.95`) is a plain `<span>` and opens nothing.

### §AI.3 — Editing a part's SELL PRICE (the surface a user uses)

The **Parts tab grid** has an inline cell per part: **`input_sell_price_{partOrRequestId}`**
(siblings: `input_quantity_{id}`, `select_part_category_{id}`, row menu
`button_part_request_action`). Click it, `Control+A`, type, **Tab** → `POST
/api/work-orders/parts/change` → **201**. Read the cell back after a reload to prove it persisted.

⚠️ **The grid cell and the line row can show different numbers for the same part** — the grid shows
the request's sell price, the line row shows the picked row's figure, and under a fixed line total
the line row shows an apportioned amount instead of the raw price. **Do not treat one as a check on
the other**; read whichever surface the assertion is actually about (Standing Rule 89).

⚠️ **`POST /api/work-orders/part/make-request` always stores `sell_price` as `"0.00"`, never NULL.**
To get a genuinely *missing* price you must **clear the grid cell**, which sends `{"sell_price":
null}`. A dialog leaving a field blank and an API call omitting it are not the same request
(Standing Rule 88).

### §AI.4 — The ids and endpoints this pass proved

| Thing | How |
|---|---|
| Lines tab / Parts tab / Finance tab | `link_lines_tab` · `link_part_requests_tab` · `link_finance_tab` (click by bounding box; `/workorders/{id}/parts` as a URL renders the app's error page — see §W) |
| A line's row total | `line_total_cost_{lineId}` |
| Work-order money panel | `item_value_Parts` · `item_value_Labor` · `item_value_{Shop Supplies,Subtotal,GST,Total}` |
| Line row controls | `line_checkbox_{id}` · `button_line_expand_{id}` · `line_number_{id}` · `line_title` · `badge_line_status_{id}` · `button_action_complete_line_{id}` · `button_add_labor_adjustment_{id}` · `line_tech_story_{id}` |
| A part inside a line | `button_part_context_menu_{partId}_line_{lineId}` (picked) · `button_requested_part_context_menu_{reqId}_line_{lineId}` (request). Menu = **Move · Add Part Fee / Discount** only — there is **no Edit here**; price edits happen on the Parts grid |
| Lines with fields | `GET /api/work-orders/lines/{woId}` → `data.collection[]` (**not** `/api/work-orders/{woId}/lines`, which returns a different shape) |
| Part requests by line | `GET /api/work-orders/{woId}/parts/list-requests-by-line?search=` |
| Save a line | `POST /api/work-orders/lines/change` → 201 |
| Save a part | `POST /api/work-orders/parts/change` → 201 |

### §AI.5 — Two harness traps hit again in this pass (both already in §U.0b — they still bite)

1. **`pkill -f staging-bridge` kills your own shell** (the command line contains the pattern) — the
   Bash call dies with exit 144 and the bridge is not restarted. **Just start a new bridge**; the
   old one is harmless.
2. **The bridge dies whenever the worker restarts**, because the upstream `$HTTPS_PROXY` port
   rotates. Symptom: `page.goto: net::ERR_PROXY_CONNECTION_FAILED`. Fix: start a fresh bridge,
   re-read the port into `port.txt`, and `curl` it once for a 200 before re-running anything.

3. **⭐ A per-ticket QA branch PARKS ITSELF when idle — "Environment Sleeping"** (first hit
   2026-09-22, sv10035). After some minutes without traffic the host serves a plain page reading
   *"This environment is currently paused to save resources. Click below to wake it up — it usually
   takes around 1 minute."* with a **`Wake Up`** button. **Nothing is broken and nothing is lost** —
   the data is exactly as you left it. The trap is that it is **not** an app page, so every
   `data-test-id` lookup returns `null` and the run dies somewhere later with
   `Cannot read properties of null`, which looks like a selector problem and is not.
   **Build the wake into the boot helper** rather than handling it per script — it costs nothing when
   the branch is awake:
   ```js
   for (let i = 0; i < 10; i++) {
     const wake = await p.evaluate(() => {
       const el = [...document.querySelectorAll('button,a')]
         .find(e => /^wake up$/i.test((e.innerText || '').trim()));
       if (!el) return null;
       const r = el.getBoundingClientRect();
       return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
     });
     if (!wake) break;                       // awake — carry on
     await p.mouse.click(wake.x, wake.y);
     await p.waitForTimeout(45000);          // the host's own estimate is ~1 min
     await p.goto(LOGIN, { waitUntil: 'domcontentloaded', timeout: 120000 });
     await p.waitForTimeout(8000);
   }
   ```
   **It took TWO clicks to come up** in the observed case, which is why this is a loop and not a
   single `if`. Allow a generous script timeout on the first run after a quiet spell (900 s was
   comfortable; the default 120 s is not).

---

## §U.2 — TESTING SPEED: one session per environment, not one script per question
*(added 2026-09-25 after the QA lead: "You have to work on your speed of testing, you do the
testing extremely slow… but I do not want to compromise on testing quality/authenticity/detail.")*

**The diagnosis, measured on the SV-10442 pass (a ONE-WORD string change that took ~45 minutes):**

| Waste | What it cost |
|---|---|
| A fresh login per probe — 12 scripts × `waitForTimeout(12000+16000+13000)` | **~8 minutes of pure sleeping** |
| Re-deriving response shapes already seen the same day (`data.collection`, notes payload) | 5 extra round trips |
| Rebuilding the exhibit three times (caption overflow → arrow across the text → box nudge) | 3 render cycles |
| `pkill -f` killing my own shell — a trap already written in §U.0b | one dead shell + 2 bridge restarts |
| Running independent environments in sequence (prod BEFORE, then branch AFTER) | ~2× the wall clock |

**None of it was verification. All of it was waiting and rediscovery.** The fix removes those and
touches nothing that Rules 12/50/64/73 require.

### The harness — use it, do not hand-roll a boot script again
- **`build/testing-tools/qa-session.mjs`** — ONE login per environment, held open for the whole pass.
  `open({env:'prod', user, dir})` or `open({env:'branch', ticket:'10442', cookies})`. Gives you
  `go(path)` · `api(path)` (in-page fetch, cookies + origin correct) · `waitFor(tid)` · `box(tid)` ·
  `hoverTip(tid)` (returns the tooltip text **and** its real geometry, ready to annotate) ·
  `shot(name)` · `marker()` (app-version + last-modified + etag) · `writes[]` (every non-GET the
  page made — the proof of what a pass did or did not write). `parallel([...])` runs independent
  environments concurrently.
  **`scrollbars:true`** (2026-10-26, SV-11631): Playwright's headless Chromium hides scrollbars by default
  (`--hide-scrollbars`), so a "visible scrollbar" check, or a width measured with a scrollbar present, is wrong
  without it — the option launches with `ignoreDefaultArgs:['--hide-scrollbars']`. **`touch:true`**: hasTouch +
  isMobile for tap/long-press checks on phone widths; open a **fresh page per tap** so one tap's tooltip doesn't
  carry into the next, and long-press via CDP `Input.dispatchTouchEvent`.
- **`build/testing-tools/qa_exhibits.py`** — `panel` / `strip` / `stack` / `words` / `arrow` / `tag`.
  `words(img, tooltip_box)` finds word boundaries **from the pixels** (all-background columns), so a
  box lands on the real glyphs rather than an estimate. `panel` drops the word callout from a blank
  band **above** the shot, so the arrow never crosses the text being evidenced — that mistake cost
  two rebuilds.

### The rules that follow from it
1. **Boot once per environment per pass.** If you are writing a second `boot()` call, you are doing
   it wrong — add a step to the open session instead.
2. **Never `waitForTimeout` where an event exists.** `waitForSelector`, `waitForResponse`,
   `waitForURL`. Fixed sleeps only for animation settle (~1s).
3. **Independent environments run in parallel.** The production BEFORE and the branch AFTER never
   depend on each other.
4. **Dump an unknown response ONCE and walk it** (`walk(json)` printing keys per level). Never guess
   a shape twice. Then write the shape into §W in the same turn.
5. **Two minutes of reading beats twenty of probing.** Read the ticket + handoff fully first, list
   every check, then drive them in one scripted pass instead of discovering the plan as you go.

### Response shapes learned 2026-09-25 (do not re-derive)
- `GET /api/work-orders/lines/{workOrderId}` → `data.collection[]`; a line carries **47 keys**
  including `deletable`, `deletable_reason`, `can_decline`, `parts[]`, `part_requests[]`,
  `total_labour_cost`, `fixed_line_total`, `status`.
- `GET /api/work-orders?pagination[rowsPerPage]=&pagination[page]=&pagination[sortBy]=&pagination[descending]=&search=&showMyWorkOrders=0`
  → `data.work_orders[]` (**not** `data.collection`), plus `data.pagination`. Useful sort keys:
  `linesCount`, `statusInStock`.
- `GET /api/notes?search=&reference_ids[n]=…&filters[0][field]=status&filters[0][operator]=neq&filters[0][value]=deleted&pagination[sortBy]=created_at&pagination[descending]=true`
  → `data.notes[]` + `data.pagination`; a note has `attachments[]` whose entries carry
  `id · fileName · fileSize · mimeType · noteId · original · thumbnails · uploadedBy · uploadedAt ·
  forCustomer`. The **"For Customer"** checkbox under a note image is `forCustomer`.
  Note test-ids: `link_notes_tab`, `button_new_note`, `button_attach_files`, `note_card_<noteId>`.
- Work-order **line action menu**: the trigger is the line-number box `line_number_<lineId>`; the
  menu items are `menu-item_request_part_<lineId>`, `menu-item_add_line_note`,
  `menu-item_save_canned_line_<lineId>`, `menu-item_story_history`, `menu-item_audit_log_<lineId>`,
  `menu-item_add_inspection_<lineId>`, `menu-item_edit_labor`, `menu-item_authorization_required`,
  `menu-item_decline`, `menu-item_delete_line_<lineId>`. Tooltips render as `.q-tooltip`.
- **A COMPLETED line has no "Delete line" item at all** — its menu offers `menu-item_uncomplete`
  instead (verified on S2-194 invoiced, S2-244 and S2-743 both approved: same menu every time, so it
  is the *line* being completed, not the work order being invoiced). Consequence:
  `You cannot delete a line that is completed…` is a `deletable_reason` the endpoint returns that the
  UI can never display, so it is **not hoverable anywhere** — do not burn time hunting for a work
  order where it shows.
- **`GET /api/auth/me` returns `'resource' was not found`** on production; use
  `GET /api/auth/me/fe-permissions` → `data.fe_permissions[]` for the signed-in user's atoms.
- Production login is **credentials, not cookies** (`input_email` / `input_password`), and a
  per-ticket QA branch is **cookies + `button_quick_login_admin`**, with a "Wake Up" button to click
  when the environment has parked itself.

### One more trap, paid for twice
**A per-ticket QA branch can vanish mid-pass.** `sv10442.qa.shopview.com` stopped resolving entirely
— no DNS A record — about twenty minutes in. Check another branch host to tell a teardown from a
network fault. **So take the evidence that only that branch can give you FIRST**, before the
regressions and the nice-to-haves.

---

## §V.11 — Convert an existing Bug into a `Story Defect` under its story (Jira)
*(proven 2026-09-28 on SV-10544…SV-10548 → the Global Search v2 epic SV-9160)*

**The shape this project actually uses.** Every defect under an epic's stories is issue type
**`Story Defect` (id 10007, `subtask: true`, `hierarchyLevel: -1`) whose PARENT is the STORY** —
verified on SV-10439 (parent SV-9170) and on 24+ siblings across SV-9164/9168/9170/9174. A `Bug`
parented to the epic (e.g. SV-10031) also exists, but it is the minority shape.

**What does NOT work — stop trying these:**
- `PUT /rest/api/2/issue/{key}` with `issuetype: 10007` → the issue's **`editmeta` lists `issuetype`
  allowed values as `['Bug']` only**, so the API will not convert it.
- `PUT` with `parent: {key: "SV-9170"}` on a Bug → **HTTP 400
  `{"pid":"Issues with this Issue Type must be created in the same project as the parent."}`** — a
  misleading message: the real cause is that a level-0 Bug may only have a level-1 Epic as parent.
- `/secure/ConvertIssueToSubTask!default.jspa` → **404, the servlet is gone.**
- The issue view's **"Change work type"** control offers only `Bug · Task · Story ·
  Story Defect - Archive` — the live `Story Defect` is absent, because same-level types only.

**What works: the legacy Move wizard, driven in a browser.**
Entry point (skips the meatball menu):
`/secure/views/bulkedit/BulkMigrateDetails.jspa?singleIssueId=<numericIssueId>&reset=true`
(get the numeric id from `GET /rest/api/2/issue/<KEY>` → `.id`).

1. **The two visible dropdowns are NOT `<select>` elements.** They are AUI comboboxes rendered by
   JS — `input[id="10001_10008_project-field"]` and `input[id="10001_10008_issuetype-field"]`
   (`<origProjectId>_<origIssueTypeId>_…`). A raw HTML fetch shows only a hidden
   `select[name="10001_10008_parentIssueKey"]`, which is a template, not the control. Wait ~9 s for
   hydration; `getByRole('combobox')` finds them.
2. **⚠️ The id starts with a digit, so `#10001_10008_issuetype-field` is an invalid CSS selector** —
   use `[id="…"]`.
3. **⚠️ Clicking the dropdown item by its id silently selects the WRONG one.** Clicking
   `#story-defect-3` left the wizard on **Task** (the first entry) and it advanced into a status-map
   step for another project's workflow. **Type instead**: `fill('')` then `type('Story Defect')`,
   then click the `li` whose text is *exactly* `story defect` (there is also
   `Story Defect - Archive`), then **assert `inputValue(...) === 'Story Defect'` before clicking
   Next** — the item ids are re-numbered on each render (`story-defect-3` one run,
   `story-defect-34` the next), so never hard-code them.
4. **Next** → the parent step appears: `input[id="issuepicker_for_10001_10008_project-field"]`
   with the validation *"Parent issue key not specified."* Type the story key, wait ~3.5 s, then
   click the option whose text starts with the key **and a title** — a second option reading
   `SV-9170 (linkissue.enter.issue.key)` is the raw-key fallback, not the issue.
5. **Next** → *"Update fields…"* reports **"All field values will be retained."**
6. **Next** → *"Step 2 of 2: Confirm changes"* lists Target Project / Target Issue Type / **Target
   Parent Issue**. **Read this page before submitting** — it is the last point where a wrong
   selection is visible. The submit button's value changes from `Next` to **`Confirm`**.
7. Confirm → `/secure/views/bulkedit/BulkOperationProgress.jspa?taskId=N`. **Verify with the API**:
   `issuetype.id == 10007`, `issuetype.subtask == true`, `hierarchyLevel == -1`, `parent.key` right,
   and status / priority / attachment count unchanged.

**The wizard is STATEFUL per session.** A half-driven run leaves the session mid-wizard and the next
visit resumes there instead of at step 1 — always pass `&reset=true`, and never infer the current
step from a previous run's screenshot.

**Nothing is written until Confirm.** An abandoned run leaves the issue byte-identical (verified:
type, status, parent and `updated` all unchanged after an aborted attempt).

---

## §V.12 — "Attach these tickets as the story defects of the related stories in <epic>"
*(the whole task, proven 2026-09-28 on SV-10544…SV-10557 → epic SV-9160 Global Search v2.
§V.11 is the Jira mechanics; this is everything around them.)*

### 1. Establish the epic's own convention before touching anything
Read the epic's children and open two or three stories. **Do not assume the shape** — in SV-9160
every defect is a `Story Defect` subtask **parented to the STORY**, and a `Bug` parented to the epic
(SV-10031) also exists but is the minority. Confirm the child list **two ways** (`parent = <epic>`
and `"Epic Link" = <epic>`, Rule 37) and check they agree.

### 2. Pick the owning story from EVIDENCE, never from the ticket's wording alone
In order of strength:
1. **An existing sibling Story Defect of the same shape** — the single best signal. SV-10548
   ("shows a *Part Name* match but no part is named 98") went to SV-9170 because SV-10439
   ("vendor with no contact shows *Contact match*") is the identical shape and already lives there.
2. **The spec section the story cites.** SV-9170 cites *§4 Entities, §5.3 Result row anatomy*, and
   that section contains *"Navigation. Clicking a row opens the record it represents"* — which is
   what put the click-does-nothing defects on SV-9170 rather than on the Integration story.
3. **The story description's own scope.**
**Read the screenshot.** Several of these were only separable by looking: SV-10547's first result
sits *above* the group header (grouping → SV-9174), while SV-10545's row simply lacks a field label
(row anatomy → SV-9170). The summaries alone would not have split them.
**When a ticket makes two complaints that point at different stories, say so out loud** and pick by
the first-stated/primary one — SV-10550 and SV-10551 each also lacked the fuzzy sign (SV-9164's
family via SV-10346/SV-10385) but led with a row-display fault, so they went to SV-9170. A ticket
that is *only* about the fuzzy sign (SV-10555) goes to SV-9164.

### 3. ⚠️ SWEEP — never work only from the list you were handed
```
project = SV AND created >= "<date>" AND parent IS EMPTY AND issuetype != Epic ORDER BY key ASC
```
Run it **before starting and again at the end**. On this pass it found **SV-10552 and SV-10554,
which the QA lead had not sent**, and each later run surfaced newly-filed tickets. Re-running it is
the only thing that makes "do not miss any" checkable.
**SCOPE GUARD:** a sweep hit is *not* automatically in scope. The final sweep also returned
SV-10578…SV-10582 (Work Orders List, backfill, an assign-technician permission check) — those belong
to other epics and **must be reported, not attached**, when the instruction names one epic.

### 4. ⚠️ VERIFY FROM THE API, NEVER FROM "I LAUNCHED IT"
**Three conversions silently never ran on this pass** — SV-10550, SV-10551 and SV-10553 — because a
backgrounded `nohup`/`while pgrep` wrapper was **killed together with the shell that launched it**,
leaving no log at all. Each was reported as queued and was not. **Launch each move on its own with
`setsid nohup node move.mjs <id> <STORY> > log 2>&1 < /dev/null &`, never behind a wait-loop wrapper,
and confirm from Jira.** Per ticket assert: `issuetype.id == 10007`, `subtask == true`,
`hierarchyLevel == -1`, the expected `parent.key`, and status / priority / attachment count
unchanged.

### 5. Prove the epic constraint, don't assert it
For **every distinct parent story**, fetch it and assert `parent.key == <the epic you were given>`.
Then check the **other direction** too: the story's own `subtasks` list contains your keys (Rule 50,
set equality both ways). SV-9170 went 8 → 15 subtasks and SV-9174 4 → 6; that arithmetic is the check.

### 6. Report what you did NOT decide
Flag likely duplicates rather than resolving them (SV-10556 and SV-10547 both report a missing first
group header, on different queries), and flag every ticket whose second complaint would justify a
different story, so the QA lead can re-point it in a minute.

**Expect statuses to move under you.** Mid-pass, SV-10547 went to Code Review and SV-10550/10555/10556
to OBSOLETE — other people triaging, not anomalies. **Never "restore" them** (Standing Rule 53).

**§U.2 addendum — the pre-post gate must re-read the TICKET, not just the build (2026-09-28, SV-10027).**
Standing Rule 72's gate already re-reads build markers and sources. Add the ticket's own comment thread
to it: compare the comment count against what you read at pass start and read anything new. On SV-10027
the thread gained comment **77403** mid-pass, which explained the first column's deliberate 52px→38px
trim — the exact item I had written up as an unexplained anomaly to flag for a dev. The same gate check
also found the QA branch's **DNS record gone** (the host was serving production's build, so the branch
marker I tested on no longer existed) and a **PASSED verdict already posted by another QA**, with the
ticket moved to Ready for Production — which made the planned comment a duplicate. Three catches from
one cheap re-read, none of them visible from the build marker alone.


---


### §U.0c — Two traps that cost a production mis-write and four wasted runs (2026-09-29, SV-7208)

**1. Row index ≠ button index on a Quasar table. Scope the click to the row.**

`Administration → Locations` renders an **empty virtual-scroll spacer row at index 0**, so
the *n*th `tbody tr` and the *n*th `[data-test-id=button_edit_workplace]` are **different
rows**. On production this opened **"For Ryan" (Shop ID 55)** when the target was
**"Import Test"**, and the value typed next was saved to the wrong location. It had to be
found afterwards by re-reading the whole location list and restored.

Never do this:

    const i = rows.findIndex(r => /Import Test/.test(r.innerText));
    (await page.$$('[data-test-id=button_edit_workplace]'))[i].click();   // WRONG ROW

Do this — find the row, then click the button **inside it**:

    page.evaluate(() => {
      const tr = [...document.querySelectorAll('tbody tr')].find(r => /Import Test/.test(r.innerText||''));
      tr.querySelector('[data-test-id=button_edit_workplace]').click();
    });

And **read the dialog's identifying field back before typing into it** — here
`input_name` would have said `For Ryan` and cost nothing:

    {n: d.querySelector('[data-test-id=input_name]')?.value,
     s: d.querySelector('[data-test-id=input_shop_id]')?.value}

The same spacer-row family as the report-grid note in §J and the virtual-scroll table note
above. This is Rule 68 in one line: **prove you are on the right row before you write.**

**2. On production the SPA re-asserts its own stored location on load.**

`POST /api/iam/change-location` changes the server session, but the freshly-hydrating SPA
writes its own stored workplace back over it. Switch **before** the app has loaded and the
switch is lost — and a work order belonging to the other location then silently
**redirects to the work-order list** instead of opening (the give-away is
`title === "Work Orders | ShopView"` and rows from the wrong shop).

Order that works: **load the app first → `change-location` → then navigate to the record.**
Four production runs were burned rediscovering this.

**Locations dialog reference (proven 2026-09-29):** `button_add_workplace` ·
`button_edit_workplace` (one per row) · fields `input_name`, `input_shop_id`,
`input_address_1/2`, `input_city`, `input_postal_code`, `input_telephone`,
`select_state_or_province`, `select_country_code`, `select_timezone`, `select_remit_to`,
`select_tax`, `input_default_color`, `select_business_hours_{from,to}_{day}_0` ·
save button is **`button_save_workplace`, labelled "Save & Close"** (a `/^save$/i` text
match does not find it). Read the list with `GET /api/workplaces`
(`data.collection`); `GET /api/workplaces/{id}` is **404 — there is no single-workplace
route**.

**Part sales (proven 2026-09-29):** list `/parts/part-sales` → `GET /api/part-sales`;
create with `button_new_part_sale` → `select_customer` → `button_save_part_sale`, which
lands on `/parts/part-sale/{id}/part-requests`; delete from
`button_part_sale_nav_bar_menu` → `menu_item_onDelete` → confirm **Delete** (there is no
`/api/part-sales/delete` endpoint — both guesses 404).


---


### §AC.12-2 — Purchase orders, part pickers and the parts catalogue (proven 2026-09-29, SV-9658)

**New Purchase Order** — `/parts/orders` → **`button_new_po`**. Dialog fields:
`select_order_vendor` · **`select_part`** (the part picker) · `input_order_item_description` ·
`checkbox_order_item_package` · `input_order_item_quantity` · `input_order_item_cost` ·
`input_order_item_core_charge` · `select_order_item_category` · `select_order_item_manufacturer` ·
`input_order_note` · **`button_add_order_item`** (Add) · **`button_save_and_close_order`**
(→ `POST /api/inventory/orders/create`) · table `order_items_table`.

**An existing purchase order** opens at **`/order/{id}`** (NOT `/parts/orders/{id}`) — click the row's
PO-number cell on the list. It carries **`button_add_order_item`** (the *Add Order Item* modal),
**`button_edit_order_item_{itemId}`** and `button_remove_order_item_{itemId}`; adding posts
`POST /api/inventory/orders/add-item {order_id, part_number, description, quantity_ordered, price,
core, category, manufacturer_id}`. Read one back with `GET /api/inventory/orders/{id}` →
`data.order.items[]`.

⚠️ **The Add Order Item modal labels its money fields `$`, with `data-test-id="input_base"` (twice:
cost, then core charge)** — a label match on "Cost" finds nothing, the value never reaches Vue, and
the add posts `price: null` and is rejected. **Address those two by `.q-field` index (3 and 4), and
type with the keyboard**; setting `.value` directly does not update the model either.

**Parts catalogue** — `/parts/parts-catalogue` → **`button_new_catalog_part`** → fields
`input_catalogue_part_name` (this is the *description*), `input_catalogue_part_number`,
`input_catalogue_part_size`, `select_catalogue_part_category`, `select_catalogue_part_manufacturer`,
`select_catalogue_part_tags`; save is **`button_confirm_dialog`** →
`POST /api/parts-catalogue/add-catalogue-part {name, part_number, size, category, measurement,
manufacturer_id, tags, category_id}`. **`GET /api/parts-catalogue` is 404 — there is no list route
under that name.**

**Work Order → Add Part** is reached from the **New Line** dialog (`button_new_line`) via
**`button_save_add_part`**, which opens **New Part Request** (`select_part`,
`input_workorder_part_description`, `input_workorder_part_quantity`, Source, `select_part_category`,
`select_part_vendor`, `input_part_cost`, `input_workorder_part_core_charge`,
`input_workorder_part_sell_price`, `input_workorder_part_margin`). Two traps: the
**"What Are You Doing?" field is a select-with-input — free text only commits on `Enter`**
(`Escape` discards it and the save buttons then do nothing, silently); and **picking a canned line
REMOVES the "Save & Add Part" button**, leaving only "Save & Add Line" and "Save & Close".
The WO **part-requests grid** (`/workorders/{id}/part-requests`) edits inline —
`select_part_request_description_{id}` is the picker and `input_part_number_{id}` a plain text box —
but **both are disabled once the request is Received**, so an old work order cannot demonstrate them.

**Returns** — `/parts/returns` → **`button_create_return`** navigates to the **page**
`/parts/create-return` (not a dialog), with `select_vendor`, `input_packaging_slip`,
**`create_return_part_select`** and `add_part_for_return`.

**Reading a part-picker dropdown:** the matches are `.q-menu .q-item`, but the
**"Add new special order part: …" row is NOT a `.q-item`** — a `.q-item` query misses it entirely.
Read `menu.innerText` for presence, and click it by walking the menu for the element whose text
matches and which has fewer than three children. To prove a create row is **absent** from a long list,
**set `menu.scrollTop = menu.scrollHeight` and re-read** rather than trusting what is on screen.


---


### §AC.13-2 — Work-order fees & discounts: controls, endpoints, and the QuickBooks advanced-mode guard (proven 2026-09-30, SV-9480)

**Add one:** the work order's **⋮ nav-bar menu** (`button_work_order_nav_bar_menu`) →
**`menu_item_add_adjustment`** ("Add Work Order Fee / Discount"). It is **not** on the Finance tab.
Dialog: `select_adjustment_template` · `input_adjustment_name` · `select_adjustment_type`
(Fee / Discount) · `select_adjustment_calc_type` (Flat Amount · % of Labor Total · % of Parts Total ·
% of Subtotal) · `input_adjustment_amount` · `select_adjustment_taxable` · **`adjustment_preview`**
(the three-row impact card) · `button_add_adjustment` (its label follows the Type: "Add Fee" /
"Add Discount").

**The card and the existing ones:** `work_order_adjustments_card`, one row per adjustment with
`item_label_adjustment_{id}` / `item_value_adjustment_{id}` and a ⋮ at
**`button_adjustment_actions_{id}`** → **`menu_item_edit_adjustment_{id}`** /
`menu_item_remove_adjustment_{id}`. The edit dialog is titled **Edit Fee / Discount** and carries the
same `adjustment_preview`.

**Templates:** `/administration/adjustment-templates` → `button_new_adjustment_template` →
`select_adjustment_template_type` · `select_adjustment_template_calc_type` ·
`input_adjustment_template_name` · `input_adjustment_template_amount` ·
`select_adjustment_template_taxable` · **`checkbox_adjustment_template_auto_apply`** ·
`button_save_adjustment_template`. Read the list with `GET /api/adjustment-templates`.

**⚠️ Quasar select options are prefixed with the tick icon's text** — an option reads
`"check Discount"`, so `^Discount$` never matches. Normalise with
`(x.innerText||'').trim().replace(/^check\s*/i,'')` before comparing.

**⚠️ THE BLOCKER TO CHECK FIRST ON ANY FEE/DISCOUNT TICKET — QuickBooks advanced mode.**
`GET /api/bookkeeping/integration` → `data.toggles.advancedModeEnabled`. When it is **true**, every
fee and discount must map to a QuickBooks item first, so:

* the Add dialog renders `banner_adjustment_mapping_guard` / `text_adjustment_mapping_guard_message`
  ("Map a Discount item in Settings → QuickBooks before adding a discount") and **disables** the add
  button — on an org where it is false those elements do not exist at all;
* `POST /api/work-orders/adjustments/add` returns **409** *"Connect a QuickBooks item for
  discounts/fees before adding a …"* — **the back end enforces it too, so the API is not a way
  round it**;
* ticking **Auto-apply** on a template silently **disables** its Create button for the same reason;
* `POST …/adjustments/add {kind:'processing_fee'}` is separately refused with **400** *"A processing
  fee can only be added from a template"*, and the template dialog offers only Fee and Discount.

The mapping UI only appears once a QuickBooks company is connected, and
`PUT /api/bookkeeping/settings` takes `{"settings":{…}}` (an empty object returns 200) but **500s on
every guessed field name** — the real shape cannot be captured because the screen that sends it is
behind that connection. **So on an advanced-mode org with QuickBooks unconnected, no fee or discount
can be created by any route**; ask for the toggle to be flipped or for data to be seeded.

**Adjustments on the work-order payload:** `GET /api/work-orders/view/{id}` →
`data.work_order.adjustments[]` plus `totalAdjustments`, `adjustmentsSummary` and `sub_total`. The
**work-order LIST payload carries none of this** (only `totalPrice`), so scanning for work orders
that have adjustments means fetching `view` per row.

**THE THREE SCOPES, AND WHERE EACH CONTROL LIVES — the part one is easy to miss (added 2026-09-30).**
`scope` on `POST /api/work-orders/adjustments/add` takes **`whole_wo`**, **`labor_line`** and
**`part_line`**, and each has a different entry point:

| Scope | How you reach it | `targetId` |
|---|---|---|
| Whole work order | the WO ⋮ nav-bar menu → `menu_item_add_adjustment` | — |
| A labor line | **`button_add_labor_adjustment_{lineId}`**, a button on the line row itself | line id |
| **A part** | the **part row's ⋮**, `button_requested_part_context_menu_{partId}_line_{lineId}` → the menu entry **"Add Part Fee / Discount"** (`menu_item_add_adjustment_part_{partId}`) | part-request id |

The part dialog is titled **New Part Fee / Discount** with *"Applying To: Line 1 Part — <name>"*, and
its preview rows are **Part total · Part cost · Discount · New part total** (the whole-WO one says
*Work-order subtotal*). Its default calculation type is **% Of Parts Total**. Once saved, the
adjustment appears under the part as `line_adjustment_row_{adjId}` with the usual
`button_adjustment_actions_{adjId}` → `menu_item_edit_adjustment_{adjId}`, and it shows on the part
request itself as `part_request.adjustments[]` in `GET /api/work-orders/lines/{woId}`.

**Adding a part to a line, and the money-field trap (again).** `button_add_part` opens an **inline
row**, not a dialog: `select_inline_part_number` · `input_inline_part_description` ·
`input_inline_part_quantity` · `select_inline_part_category` · `input_inline_part_cost` ·
`input_inline_part_sell_price` · `button_save_inline_part`. **Editing** an existing part uses
`button_edit_part_{partId}` and a *different* id set — **`input_part_cost`** ·
**`input_workorder_part_sell_price`** · **`button_workorder_part_save`**. ⚠️ **Typing into the sell
price on either surface does not reliably stick** — a vendor part saved through the UI came back
`sell_price: 0` twice, and the edit field re-derived itself from cost×margin while typing. Set it
with `POST /api/work-orders/part/change-request`, echoing the whole part object back with
`sell_price` changed (a partial body is rejected), then re-read
`GET /api/work-orders/lines/{woId}` → `part_requests[].sell_price` to prove it took. **A part at
`sell_price: 0` makes every part-scope preview read `$0.00` and looks like a defect** — check the
price before concluding anything.


---


### §AC.14 — Turning an organization feature flag on or off (the master unblock, proven 2026-09-30, SV-9480)

> Two sections used the name §AC.14. The other one is now **§AC.14-2** (Sign into a SECOND ORGANIZATION on an SSO-only QA branch (proven 2026-09-30, SV-9690)). An older note saying "§AC.14" may mean either.

**`POST /api/organization/feature-flags` sets the org's enabled features to EXACTLY the list you
send**, so it both enables and disables:

> ⚠️ _Updated 21 Oct 2026 (SV-11527, sv11527 v26.40.20-3fe1a3e): this POST now answers **403 "Access denied."** for the quick-login Admin. The controller requires `StaffAdminVoter::STAFF_ADMIN_VIA_ADMIN_PORTAL_TOKEN` — a staff admin signed in through the admin portal. From a normal session you can no longer change flags; ask the developer._

```
GET  /api/organization/feature-flags?organization_id=<org>   -> data.features[] = {id, name, featureFlagId}
POST /api/organization/feature-flags  {"organization_id":"<org>","feature_flag_ids":[<featureFlagId>,…]}
                                                             -> 200 "Features per organization changed successfully."
```

Send the current list **minus** the one you want off (or **plus** one to switch it on). Use the
**`featureFlagId`** field, not `id`. **Snapshot the full list to a file first** and re-post it verbatim
to restore — this is an org-wide change that affects anyone else on the branch.

This is what cleared the QuickBooks advanced-mode guard on SV-9480 when nothing else could: with the
**QuickBooks** feature off, `POST /api/work-orders/adjustments/add` went from **409** to **201**.

**Do not confuse it with the DEV TOOLS panel** at `/administration/feature-flags`
(`dev_tools_flag_toggle_<Name>`): that writes `localStorage.dev_feature_overrides` and is **front-end
only — it does not change what the API enforces**, so a server-side guard survives it untouched.

**A brand-new work order makes the Finance tab throw** — `GET /api/invoices/{woId}/details` and
`POST /api/work-orders/invoices/estimate` both return **500**, raising *"Ooooops! An error occurred"*
and *"Error fetching draft invoice details"*. **This is normal: production does the same**, and an
older work order returns 200. Do not report it, and **clear the toasts before screenshotting**
(`document.querySelectorAll('.q-notification').forEach(n=>n.remove())`) or the exhibit carries a red
error box that has nothing to do with the ticket.

### §AC.14-2 — Sign into a SECOND ORGANIZATION on an SSO-only QA branch (proven 2026-09-30, SV-9690)

Needed whenever a check is about tenant isolation. The branch's interactive login is Google SSO only
(`hd=shopview.com`) and always resolves to the seeded first organization; `quick-login` accepts only
`admin` and `tech`, both in that same organization; there is **no organization switcher** anywhere in
the app; and `POST /api/register` **ignores any password you pass**, so the new admin has none.

The route that works, end to end:

1. `POST /api/register {admin_email, admin_first_name, admin_last_name, company_name,
   work_order_start_number}` — those five are required (an empty POST lists them). Use a **plus-alias
   of a real mailbox** (`someone+tag@shopview.com`) so you can read the mail it sends.
2. `POST /api/forgot-password {email}` → 200, "Reset password email has been sent."
3. Read the link from the mailbox. It points at the branch:
   `https://sv<ticket>.qa.shopview.com/reset-password?username=<email>&token=<hex>`
   (the branch also emails an *Accept Invitation* link — that one does **not** set a password, and
   following it with an SSO session just lands you in the first organization).
4. **`POST /api/reset-password` reads ALL FOUR VALUES FROM THE QUERY STRING** —
   `?username=<email>&token=<hex>&new_password=<pw>&confirmed_password=<pw>` → **201**.
   A JSON or form-encoded body is **silently ignored**, which makes the endpoint look broken: it keeps
   answering `newPassword: "New password is required."` no matter what you send in the body. Note the
   **casing trap** — the *errors* come back camelCase (`newPassword`, `confirmedPassword`) while the
   *parameters* it actually reads are snake_case (`new_password`, `confirmed_password`).
   Diagnostic that isolates it: send only `?username=&token=` and watch the token/user errors vanish,
   leaving the two password errors — that proves the query is read and the body is not.
   **⚠️ CHANGED by 2026-10-05 (sv9667 `v26.40.7-7ffda69` AND production `v26.40.7-e1021b1`): the
   all-query form above now FAILS. The endpoint reads `username` + `token` from the QUERY and the two
   passwords from a JSON BODY in snake_case:** `POST /api/reset-password?username=<email>&token=<hex>`
   with `Content-Type: application/json` and `{"new_password":pw,"confirmed_password":pw}` → **201
   `{"data":[]}`**. Same diagnostic finds it if it moves again. **On a QA branch, a `fetch` made from a
   page must carry `credentials:'include'`** — without it the edge gate answers **401 `sso_required`**
   before the app sees the request (production has no SSO gate, so the same code works there and fails
   on the branch — that difference is the tell).
5. `POST /api/login {username, password}` → **200**. Note the branch API *does* do password auth; the
   `sso_required` 401 you get from a cold `curl` is the edge gate, and it disappears once a valid
   `sv_sso_session` cookie is present.
6. Drive the app in a context carrying `sv_sso_session` + `cf_clearance` **but no PHPSESSID**, then
   call `/api/login` first — the session it mints is the second organization's.

Gotchas worth keeping: the reset **page** cannot be reached headlessly (without a session the SPA
bounces to Google; with one it redirects to `/workorders`), `GET /api/organizations` is a **global**
list and is not "my organizations", and a session minted on staging never works against a branch —
each branch has its own database.

### §AC.15 — Note attachments, a staff member who LEAVES, and genuine sign-ins as any role (proven 2026-10-05, SV-10323)

**Notes and attachments.** Create `POST /api/note/create {type, reference_id, content}` (`type` =
`work_order` · `work_order_line` · `customer` · `vehicle` · `part_sale`; asset notes take the **asset id**,
not a work-order id) → 201 `{data:{id}}`. Attach: multipart `POST /api/note/add-attachments` with
`note_id` + `attachments[]` → 201. Toggle For Customer: `POST /api/note/update-attachment {"id","forCustomer"}`
→ 201 `{data:{attachment_id}}`. Delete a note: `POST /api/note/delete {id}` → 200. Screen ids:
`checkbox_attachment_for_customer_<attId>`, `note_card_<noteId>`, `note_attachment_card_<attId>`.
**The Notes tab has a different test-id per page:** work order `link_notes_tab` · customer `tab_notes` ·
asset `vehicle_tab_notes` · part sale `route_tab_notes`. The For Customer box renders only for a
**full-view-mode** user (`woFullViewMode`) on a note **written by staff** (`note.source === "user"`).

**A staff member who leaves (an uploader with no organization).** Create staff with **snake_case**
`POST /api/iam/create {email, first_name, last_name, role_id, departments:[deptId], workplace_id}` → 201
(the validation errors come back camelCase — the casing trap again); `forgot-password` → read the link from
the plus-alias mailbox → reset (§AC.14 step 4, new form) → sign in with `/api/login` from a context that
has `sv_sso_session` + `cf_clearance` but **no PHPSESSID** (production: the normal login form) → write
the note + attachment **as that person** → then `DELETE /api/staff/{staff_id}` → 200. **Put a guard
between "created" and "delete"**: if the note or attachment did not come back 201, stop — a missing guard
deleted the first test user before it had written anything, and the reset token was spent with it.

**Genuine sign-in as any role on a branch.** Swap the Tech user's role with
`POST /api/staff/{staff_id}/change` (full staff body, new `role_id`), then click the branch's
`button_quick_login_tech`. **Never use `POST /api/switch-user` for a screen check** — it leaves the
admin's `user` + `fe_permissions_wrapper` in localStorage, so the screen draws admin controls for the
impersonated user and the evidence is worthless. Edit a role's permissions with
`PUT /api/roles/{id} {name, description, fePermissions:[permission ids], viewMode, crossToggles}` → 200
(capture the editor's own request once to get the id list; read back with `GET /api/roles/{id}` and
search the response for the permission **name**). **The staff list is not a directory** — it is filtered
by location/department; never conclude someone "is not staff" from it.

## §AJ — VENDOR RETURN → VENDOR CREDIT → ACCOUNTINGHUB, built from scratch (proven 2026-10-02, SV-10406)

**Use this to seed a brand-new taxed vendor credit and see how AccountingHub books it. Every step below
was proven on `sv10408` (`v26.40.3-e9ae339`); do not rediscover any of it.**

**1. Work order** — `POST /api/work-orders/create {company_id, vehicle_id, workplace_id, start_date,
is_vehicle_here:true}` → 201 `data.work_order_id`. The active location must be the WO's location (§T.1).

**2. Line — use the New Line dialog, the API 400s ("Labor or fixed prices must be set").**
`button_new_line` → click `select_line_canned_line` (this IS the Line Name / "What Are You Doing?"
combobox), type the name, press **Enter then Tab** (Escape throws the text away → "Line Name is a
required field") → click `select_labour_type` (labelled "Labor Rate") and choose with the **keyboard:
ArrowDown, ArrowDown, Enter** (a mouse click on the option does not register) → type `1` into
`input_time_estimate` → `button_save_close` → `POST /api/work-orders/lines/create` 201. The line
object's id is **`line_id`** (not `id`). Authorise: `POST /api/work-orders/lines/change-status
{work_order_id, line_ids:[lineId], line_id:lineId, status:'authorized'}` → 200 (without `line_id` it
400s "line_id: Missing required parameter").

**3. Vendor part + order** — `POST /api/work-orders/part/make-request {work_order, line, description,
part_number:<unique>, quantity:3, part_source_type:'vendor', is_authorized:false,
part_category_id:'0044fbd9-5ce3-4d33-9b27-b2db6a6ba075' (HD-Fasteners on the shared org), cost:120,
sell_price:180, vendor_id}` → 201. **`/api/vendors` is 404 on this build** — take a `vendor_id` from
`GET /api/inventory/returns` rows. Order: `perform-request-status-action {part_request_id, action:'order'}`
→ 201 `data.orderId`. **Run make-request once only** — a re-run adds a second request.
The part request appears under `collection[].part_requests[]`; once ordered the part sits in `parts[]`.

**4. Receive on screen** — `/order/{orderId}?receive=1&workOrderId={WO}`: vendor in
`select_assign_vendor_{PO}` (first menu item), `input_invoice_{PO}` (≤ 21 chars), `input_qty_{itemId}`
= 3; the Tax box pre-fills at the location rate (GST 5% → $18.00 on $360.00); `button_receive_po_{PO}`.
**Success = the page drops you on the PO list**, and re-opening `/order/{PO}` also lands on the list.
`parts[].status` stays "Authorized" (it is the APPROVAL state) — confirm via the WO **Parts** tab, which
shows **Received**. There is no `/workorders/{id}/parts` route ("coffee break" page) — click the
`Parts (n)` tab on `/lines`.

**5. Return** — `POST /api/work-orders/part/make-return-request {part_id:<parts[].id>, work_order_id,
quantity, return_reason:'Incorrect'}` → 200; it shows on Parts → Returns as status Returned.

**6. Post the credit on screen** — Parts → Returns → tick the row's `.q-checkbox` → **Receive Credit**
→ `/parts/confirm-return?ids=<returnId>&isManualReturn=0` → `input_credit_memo_number` →
`button_post_credit`. Stored credit: `GET /api/inventory/returns` (find `credit_memo_number`) →
`/api/inventory/returns/{vendor_return_id}` → `content` JSON → `return_details {sub_total, tax, total}`.
Helper: `node /tmp/qa10406/tx2.mjs <packaging-slip-or-PN> <memo> <tag>` (rebuild from this text if /tmp
is gone).

**7. AccountingHub** — `GET /api/accounting/vendor-credits?page=1&per_page=50` (match `memo`) →
`/api/accounting/vendor-credits/{id}` (`journal_entry.entry_number`) →
`/api/accounting/journal-entries/{journal_entry_id}` (lines). Screen: module switcher → AccountingHub
→ Purchases → **Vendor credits** (`/accounting/purchases/credits`; no search box, no memo column — find
by amount/credit #). Postings only happen once the books are **live** (go-live) and the backfill is
`completed`; a credit confirmed before go-live is excluded by design. **Load an app page before any
in-page `s.api` call** — from a blank page the fetch fails with "Failed to fetch".

**§AJ addendum — ticket-ready exhibits and on-screen flow (2026-10-02, SV-10804).**
· **Sharp screenshots:** `open({env, cookies, vp:{width:1300,height:900}, dpr:2})` captures at 2×. Read element boxes with `getBoundingClientRect()` (CSS px), crop with `PIL.crop([x*2 …])` to **just the rows that matter**, draw boxes/badges at 2× (line width ~7, fonts ~34–40 px), put the plain-English explanation as numbered captions **under** the image, and embed in Jira at **half the pixel width** (`!file.png|width=<px/2>,height=<…>!`). A 1300-px window cuts off wide tables (the ShopView return page's totals sit at x≈1600) — use 1700 for that page.
· **The real on-screen version of steps 2–4** (all verified on staging `v26.40.3-36ebbb0`): **+ Add Part** is an *inline row* (Part number · Description · Qty · Category · Cost · Sell price · **More options** · Save); **More options** opens *New Part Request* where **Source is already Vendor** and you pick the **Vendor**, then **Save Part** (click the button itself, not a text match). **Order** appears on the part row; after ordering the row shows **Awaiting** and a **Receive** button (`button_part_request_action`) that opens a **Receive parts dialog on the work order** (`input_invoice_number_<vendorId>`, `checkbox_receive_part_<itemId>`, `input_tax_<vendorId>`, button **Receive Parts (n)**). **Ticking the part pre-fills Tax at the VENDOR's rate** (123 Cannabis Forestlawn: 13% → $22.23 on $171.00) — not the location's. Return: part **⋮** → **Return** → *Add new part return request* (`input_return_reason`, `input_return_quantity`, `button_confirm_dialog` = Save & Close).
· **Jira wiki markup:** an image between `#` items restarts the numbering at 1. Fix by re-PUTting the stored ADF via **v3** with the second `orderedList.attrs.order` set to the right number.

**§AJ addendum 2 — verifying a vendor-credit fix end to end (proven 2026-10-06, SV-10804 on `sv10360`, `v26.40.8-1bc3b12`).**
· **Taking AccountingHub live on a branch:** Settings → **Onboarding sync** → **Sync catalogs** (`POST /api/accounting-onboarding/sync-catalogs`) → **Go live** (date defaults to today) → dialog *"Start accounting?"* → **Start accounting** (`POST /api/accounting-onboarding/go-live {go_live_date}` → 202). The button works on this build. `GET /api/accounting-onboarding/status` says `completed` ~20 min **before** the import events finish posting — wait for your own bill to appear in `GET /api/accounting/vendor-bills?page=1&per_page=10` (newest first) before reading anything.
· **Vendor tax rates without guessing:** `GET /api/parts-catalogue/options` → `data.collection[] {value:vendorId, label, taxId, taxRate}`. On the staging clone: 5% (most), 12% HST BC (Asbury Park Truck Repair `1ef8d2d8…`), 0% (Antioch Diesel & Fleet Repair `804cf962…`); 5 Star Truck Repair = `30078d30…` (5%).
· **Do NOT press Enter in the inline Add Part "Part number" box** — Enter picks the first catalogue match and creates an *inventory* request for that part. Use the §AJ make-request API for set-up, or pick from the list deliberately.
· **Received part ⋮ menu** is `button_part_context_menu_<partId>_line_<lineId>` (items Move · **Return** · Add Part Fee / Discount); `button_requested_part_context_menu_…` is the *requested* (not yet received) part's menu and has no Return. Find the row by its exact part-number text → `closest('tr')`.
· **Receive Credit screen** (`/parts/confirm-return`): `input_credit_memo_number`, `input_received_quantity_0` (Accepted Quantity), `input_base` #0 = Restocking Fee, #1 = **Tax (editable)**; `button_post_credit` → `POST /api/inventory/returns/create`. A restocking fee recalculates the tax on the reduced subtotal.
· **Manual vendor credit (no return):** vendor page `/parts/vendor/<id>/unpaid-invoices` → `button_new_credit_vendor` → `input_credit_amount`, `input_credit_memo` → `POST /api/parts-catalogue/vendor/credit/create {vendorId, amount, memo}`.
· **Vendor Unpaid Invoices tab links (2026-10-26, SV-10874):** `table-unpaid-transactions` rows — Delivery → `/parts/delivery/{id}` (Vendor Invoice page), return credit → `/parts/return/{vendor_return_id}` (Return Details), **manual New Credit row has NO link** (click does nothing). QB Unexported is empty on the production test org because QuickBooks is not connected (`/api/bookkeeping/adjustment-item-mapping-status` → `quickBooksConnected:false`).
· **Reading AccountingHub:** `GET /api/accounting/vendor-credits/{id}` → `{vendor_credit, journal_entry:{id,entry_number}, lines[]}`; `GET /api/accounting/journal-entries/{id}` → `{entry:{entry_number, lines:[{account_number, account_name, debit_amount, credit_amount}]}}`; screen route `/accounting/ledger/journal-entries/<id>`. Reports: `/accounting/reports/sales-tax-liability`, `/accounting/reports/sales-tax-detail?from=&to=`. Event log: `/accounting/reports/event-log` (`GET /api/accounting/accounting-events`).
· **Tax with its own account:** create an account `POST /api/accounting/accounts {account_number, name, type, sub_type}` (empty body lists the fields); Settings → **Tax mappings** → the tax's **Paid (bills)** select (`select_paid_accounting_tax_mappings_<taxCodeId>`) → `PUT /api/accounting/tax-codes/<id> {purchase_account_id}`. Restore the same way.
· **Polling a QA branch without a browser:** cookie-jar curl — write the three cookies into a Netscape jar, `POST /api/quick-login {"key":"admin"}` with `-b jar -c jar` and an `origin` header, then GET with the same jar. Sending the raw cookie header without the jar gives `session_expired`.

**§AC.15 addendum (2026-10-07, SV-10323 retest):** create a custom role with `POST /api/roles {organization:<orgId>, name, description, fePermissions:[ids], viewMode:'tech'|'full', crossToggles:{seeFinancialData,seeApArData,viewHistoryLogs}}` → 201 (without `organization` → 400; an empty body → 500). Read roles with `GET /api/roles/{id}` → `data.fe_permissions[{id,name}]`, `view_mode`, `cross_toggles` (snake_case). On screen the Tech user's role is changed at **Administration > Staff** → search *tech@shopview.com* → edit icon → **Edit Staff Member** → `select_role` → `button_save_staff` (**Save & Close**). **A Tech View role cannot open any Parts page** even with Part Sales View/Edit: the Parts menu does nothing and `/parts`, `/parts/part-sales` and a part sale link all bounce to `/workorders`.

**§AC.15 addendum 2 (2026-10-07, SV-10274 — note images layout):** a note's ⋮ is `button_note_actions` inside `note_card_<id>`; items `menu_item_edit_note` **Edit** (→ "Update Note"), `menu_item_attach_files` **Add attachment** (opens a multi-file chooser: `page.waitForEvent('filechooser')` + `setFiles`), `menu_item_delete_note` **Delete Note** (→ confirm "Cancel / Delete", `POST /api/note/delete {id}`). Upload = `POST /api/note/add-attachments`; **more than 10 files → "Too many files" dialog, click Upload to send the first 10**. Per-file delete is a **hover-only** trash icon `delete_attachment_<id>` (hover the `note_attachment_card_<id>` first) → `POST /api/note/delete-attachment {id}`. **Layout check recipe:** for each window size compare `documentElement.scrollWidth` to `innerWidth`, list elements with `scrollWidth>clientWidth` and `overflow-x:auto|scroll`, count attachment rows by distinct `top`, and test the ⋮ with `elementFromPoint` at its centre (covered = not usable). Scroll the **⋮ itself** into view, not the note (a tall note centred hides the ⋮; a note scrolled to the top hides it under the sticky header). Scripts: `build/sv10274-note-images-wrap-2026-10-07/measure3.mjs`.

### §AC.15 addendum 3 — work order lines and statuses (proven 2026-10-07, SV-10642, sv10642 `v26.39.2-8b087eb`)
- **Read lines:** `GET /api/work-orders/lines/{woId}` → `data.collection[]` with `line_id`, `status` (`authorization_required | authorized | authorization_declined | complete`). WO status: `GET /api/work-orders/view/{woId}` → `data.work_order.status` (`Review`, `Approved`, `Estimate`, `Complete`).
- **New Line dialog:** `select_line_canned_line` (type, pick the first `.q-menu .q-item`) · `checkbox_line_approved` (unticked by default when `autoApproveLines` is false → line is created *Needs Approval*) · `button_save_close`. A canned pick posts `create-from-canned-line`; a **typed** name (type, Enter, click `dialog_title` to blur, fill the `input_time_estimate` INPUT) posts `POST /api/work-orders/lines/create`.
- **Line actions on screen:** `button_action_authorized_line_<id>` (Approve) · `button_action_authorization_declined_line_<id>` (Decline) · `button_action_complete_line_<id>` (Complete; needs a tech story first). **Delete a line:** right-click the line → `menu-item_delete_line_<id>` → dialog *"Delete line"* → **Delete** (`POST /api/work-orders/lines/delete {line_id}`). The bulk bar (tick a line) has only Approve / More → Split work order / Decline — no delete.
- **ShopCoach Line Builder:** `input_shopcoach-linebuilder-query` → **Build Lines** → wait for *"SHOPCOACH WORKING.."* to clear → `button_shopcoach-linebuilder-submit` (*"Add (1 Lines)"*) → `lines/create`.
- **Work order buttons:** `button_mark_reviewed` (only at Review) · `button_work_order_nav_bar_menu` (Audit Log, Timesheets, Add Work Order Fee / Discount, Print, Delete — no Complete).
- **Org setting `requireReview`** via `POST /api/organizations/settings/change` with the full camelCase settings object echoed back with one field changed → 200. On production it is **false**; switch on for a review-flow repro and restore (read back, 0 fields differ).
- **Part sales have no Lines tab** (Parts / Statistics / Finance only); open one by clicking its row on `/parts/part-sales` (route `/parts/part-sale/{id}/part-requests`).

### §AC.15 addendum 4 — part stock badge, inline Add Part, list bubble (proven 2026-10-07, SV-10599, sv10599 `v26.40.3-971d112`)
- **Inline Add Part on a line:** `button_add_part` → `select_inline_part_number` (type the part number; each `.q-menu .q-item` reads *"<name> | <PN> | Inventory Qty: N ea | <bin> | N"* or *"… | Catalog | …"*) → pick the **Inventory** option → `input_inline_part_quantity` (INPUT) → `button_save_inline_part` → toast *"Part added"* (`part/make-request` with `part_source_type:"inventory"`). The fuller dialog is behind `button_more_options_inline_part`.
- **Part row Pick:** every Pick button is `button_part_request_action` (no per-row id) — locate it by walking up to the row that contains the part number, or you will pick the wrong part.
- **Read badges + on-hand:** `GET /api/work-orders/lines/{wo}` → `part_requests[].status` + `on_hand_quantity` (null for non-inventory).
- **Stock levels:** `POST /api/inventory/parts/cycle-count {part_quantities:[{id, bins:[{id:<binLocationId>, quantity:N}]}]}` → 200 (sets, can be 0). Picking a 0-stock part takes the bin negative.
- **Give a part a core:** `POST /api/inventory/parts/change {id, catalog_part_id, category_id, quantity, purchase_price, sell_price, vendor_id, min, max, tags, bins:[{id,quantity,isDefault}], core:true, core_charge:25}` → 201 (an empty POST lists the required fields).
- **Inventory at another location:** `iam/change-location` then `POST /api/inventory/parts/create {catalog_part_id, category_id, quantity, purchase_price, tags, bins}`. ⚠️ **The location persists on the user across logins** — switch back to Heavy Duty explicitly or every later WO read 400s.
- **Work Orders list status bubble:** `#partsActionsCount-<woId>` (blue `q-badge--floating`); hover → tooltip *"1 Part Ready to Order | 3 Parts In Stock"*.
- **Part sale:** `POST /api/part-sales {company_id}` → `/parts/part-sale/{id}/part-requests`; dialog `select_part` → `input_bin_quantity_<binId>` → `button_workorder_part_save_add_part` / `button_workorder_part_save`; authorize `button_part_sale_action_authorized`.

### §AC.15 addendum 5 — invoice/estimate Adjustments block, inventory part requests, branch redeploys (proven 2026-10-07, SV-10142, sv10142 `v26.40.3-d72fa24` → `v26.40.8-a32d41c`)
- **Line-level fee/discount scopes:** `POST /api/work-orders/adjustments/add {workOrderId, kind, name, calculationType:'flat'|'pct_labor'|'pct_parts'…, amount, scope:'labor_line'|'part_line'|'whole_wo', targetId, taxable}` → 201. **Amount 0 is refused** (400 *"The adjustment amount must be greater than zero."*) — to get a row that rounds to $0.00 use a tiny percentage (0.01% of a $4.56 part).
- **QuickBooks advanced-mode guard on a per-ticket branch:** turn the org's **QuickBooks** feature off (§AC.14; the branch org id comes from `GET /api/organizations/settings`) — fees then add with 201.
- **Inventory part request by API:** `make-request` with `part_source_type:'inventory'` needs **`inventory_part_id`** (= `GET /api/inventory/parts` row `id`) plus `part_category_id` (the row's `category`); without it → 400 *"Inventory part is required when source type is inventory."* Auto-pick off → `POST /api/work-orders/{wo}/pick-inventory-parts {part_request_ids}` → 201. A vendor part cannot be switched to inventory to dodge receiving (pick 500s without a real inventory record).
- **Estimate PDF/HTML for any work order:** `POST /api/work-orders/invoices/estimate {work_order_id, type:'pdf'|'html', isEstimate:1, includeDeclined:0, issueDate, dueDate, historyEvent:null}` → 200 `application/pdf` (captured from the Finance tab). Invoice: `GET /api/invoices/preview?invoice_id=…&type=pdf|html`.
- **Read the Adjustments block from a PDF:** pymupdf `get_text('words')`, take the lines between the `Adjustments` word and the next `Subtotal`, keep only lines whose right edge passes the heading's left edge (drops the disclaimer column), and include right-aligned Legacy labels (search up to ~140 pt left of the heading). Render at zoom 4 for sharp exhibits.
- **Part sale with a first part:** an API-created part sale has no line, so `make-request` → 400 `line Missing required parameter`; add the first part on screen (`/parts/part-sale/{id}/part-requests` → `select_part` → `input_bin_quantity_<binId>` → `button_workorder_part_save`), which creates the **Default** line; later parts can go by API. Invoice with `POST /api/invoices/create {work_order_id:<psId>}` (201 even though `change-status` approved/complete returned 400).
- **Work-order numbers on screen differ from `view.number`:** the API's `number` was `S-17582` while the screen, search and documents show **`S10142-17582`** (production: `S2-962`, part sale `P10142-248`). Read the number off the screen/PDF before writing it in a caption or step.
- **Invoiced work orders are not on the Work Orders list's default tab** — click the **All** tab before searching.
- **Customer Portal from a QA branch:** profile menu → `profile_menu_customer_portal` posts `sso-login` to the shared portal host `shopview-portal-feature-branch-xn74b9.laravel.cloud`, whose CORS preflight does **not** allow `https://sv####.qa.shopview.com` → `net::ERR_FAILED`, nothing opens. Needs the developer to enable the portal for that branch.
- **⚠️ A back-end-only deploy does not move the front-end marker.** `index.html`'s app-version stayed `v26.40.3-d72fa24` while the back end was already rendering commit `13b782a`; the front end followed ~20 minutes later. **The pre-post gate must re-render (or re-read) at least one result the verdict rests on**, not only read the marker. Check PR commits with `gh api repos/ShopView/shopview/pulls/<n>/commits`.

### §AC.15 addendum 6 — vendor returns, cores and stock (proven 2026-10-07, SV-9828, sv9828 `v26.40.8-71ec2f7` + production `v26.40.10-9b663ae`)
- **Core return, on screen (the Receive Credit path):** work order line → inline **Add Part** (the inventory row says *Inventory Qty*) → **Pick** → a *"(PN) Core for …"* row appears with green **Ok** / red **Not Ok** (`button_ok_<partId>` → `work-orders/parts/handle-core {is_core_ok:true}`) → **Parts → Returns** tick the core row (`return_request_checkbox_<id>`) → **Receive Credit** (`button_receive_credit`) → **Process Return** screen (`/parts/confirm-return?ids=…`): `input_credit_memo_number`, `date_input_`, **Accepted Quantity** `input_received_quantity_0`, **Post Credit** `button_post_credit` → `POST /api/inventory/returns/create`.
- **Give an inventory part a core** if none exists: `inventory/parts/change {…, core:true, core_charge}` (addendum 4). The core part is `GET /api/inventory/parts/{core_part_id}` → `data.part.quantity`.
- **⚠️ Core parts are NOT listed in Parts → Inventory** (branch and production; search by name or id finds nothing; the part edit window shows only *Core Charge*). Core stock has **no screen** — read it from the part record and say so in the report.
- **Create Return (manual):** `/parts/create-return` → **Vendor** (`select_vendor`) → **Part Number** (`create_return_part_select`, pick the *Inventory Qty* row) → once a part is chosen the quantity box becomes **`input_return_qty_0_0`** (label **Quantity**, column **Qty To Return**) — `input_manual_return_part_quantity` then belongs to the NEXT row. **A part with a core adds a second row for the core.** **Save Return** (`button_save_manual_return`). Stock comes off at save.
- **Cancel a manual return:** row ⋮ `button_manual_return_actions_<id>` → **Cancel Return** (`menu_item_cancel_return`) → dialog *Warning!* → **Yes** `button_remove_return_positive_answer`. **⚠️ DOUBLE CONFIRMATION: Yes does NOT finish it — Yes turns into an orange "Are You Sure?" (`button_remove_return_confirmation_answer`) and No moves left; click "Are You Sure?" to send `POST /api/part/manual-return-request/{id}/cancel` → 204.** Proven 7 Oct 2026 on sv9828: 0.50 and 2.00 returns cancelled, row gone after reload, MD668D *17.25 → 19.25 Available* on Parts → Inventory. (My "Yes sends nothing" note here was WRONG — SV-10993 was filed on it and marked Obsolete by the QA lead. Use `s.confirm()` in `build/testing-tools/qa-session.mjs`, Standing Rule 102.)
- **Back-end-only return endpoints (no screen):** delete a completed vendor return `POST /api/inventory/returns/delete {id}` (key is `id`); add an item `POST /api/inventory/returns/add-item {return_id, quantity, inventory_part_id, price}` (keys are snake_case; `return_id`+`quantity` alone is accepted and stores a part-less item); change an item `POST /api/inventory/returns/change-item {returnId, returnItemId, quantity}`. Completed returns: `GET /api/inventory/returns?rowsPerPage=N` (Credits tab), `GET /api/inventory/returns/{id}` (JSON in `data.content`).
- **Production restore after a core return:** delete the vendor return (puts the core back), `work-orders/parts/delete` the part (puts the main part back — **and adds the core quantity back again**), delete the work order, then compare every stock figure with the snapshot and cycle-count any that differ.
- **Jira search:** `/rest/api/2/search` is retired — use `GET /rest/api/3/search/jql?jql=…&fields=…`.

## §AK — SCREEN RECORDING AT THE BOTTOM OF A QA COMMENT (proven 2026-10-07, SV-9828 demo; Standing Rule 104)

**⚠️ ONLY WITH THE QA LEAD'S YES FOR THAT TICKET.** Ask on every new ticket, before recording anything, whether its comment(s) should include a screen recording; no yes = no recording made or added.

**THEN, ONLY AFTER A RECORDING YES, ASK THE SECOND QUESTION: voice-over yes or no? (Rule 104 amendment, 2026-10-16.)** On yes: a professional female voice explains the bug/fix/issue calmly and professionally, in plain words, synced to the steps, every spoken number read from the screen, no AI/tool names spoken. On no: silent, as below. **VOICE-OVER RECIPE (proven 2026-10-16, SV-11394):** (1) write the narration as short plain sentences in `script.json` (`[{"id":"n1","text":"..."}]`), numbers kept out of speech where the caption shows them; spell ticket keys as letters/digits ("S V one one three nine four"). (2) `pip install edge-tts`, then `python3 build/testing-tools/narrate.py script.json clips` — voice **en-US-AriaNeural** (female, news style); prints each clip's length. The tool loads `/root/.ccr/ca-bundle.crt` into the connection (without it: `CERTIFICATE_VERIFY_FAILED`). (3) Film with each step holding for its clip length + 0.5 s, logging `Date.now()` at the start of each step and right after sign-in. (4) Mix with `narrate.mux(video, trim, offsets, clips, out, total)`: trim = startSec + (first step − sign-in time) + 0.6 s; offsets = step time − first step + 0.3 s. Do NOT run `finish_recording.py`'s idle cut on a narrated film (it cuts the spoken holds) — use step 5f instead, which cuts only the stills OUTSIDE the spoken lines. (5) Check: decode, frame grid, caption visible in the first second, mean loudness per step (`volumedetect`, about −21 dB = speech present). We cannot listen in the container — say so. (5b) **KEEP IT SHORT — the voice must not lengthen the film (QA lead 2026-10-16):** one short line per step, no recap of the caption, `--rate +10%`, hold = max(clip + 0.2 s, 2 s), glide in ~12 steps. SV-11394: 75 s → 24 s with the same six steps. Start the trim where the first caption is on screen (check the bottom strip of frame 0). (5c) **A comparison done in developer tools/console/API says so in the caption AND the spoken line** (Rule 108): "Comparison only, NOT a ShopView feature: … removed in the browser's developer tools (Inspect)". (5d) **ON A HEAVY SCREEN, ANCHOR THE VOICE TO THE CAPTIONS IN THE FILM, NOT TO THE WALL CLOCK (proven 2026-10-16, SV-11337/SV-11338):** a Board View or Tech View re-render (density switch, view switch, sideways scroll) stalls Playwright's video, so the film timeline drifts 1–3.5 s behind `Date.now()` and a short caption can vanish from the film entirely (SV-11337 take 1: "Comfortable" never appeared; voice said "Regular" over a "Compact" caption). Fix: (i) wait ~1.5–2 s after the action, THEN log the step time and show the caption (log AFTER the action, never before it); (ii) hold each caption clip + 0.8–1 s; (iii) detect the caption-change times in the raw `.webm` (extract the caption strip at 10 fps — `fps=10,crop=900:110:270:770,scale=300:-1,format=gray` for a 1440x900 window — and diff consecutive frames with PIL `ImageChops.difference`; a jump > 5 is a caption change), and pass THOSE times as the offsets (start = first caption − 0.3 s; offset = anchor − start + 0.2); (iv) verify by grabbing the caption strip 0.3 s after every offset — each must show its own step's caption. (v) **A PAGE NAVIGATION ALSO CHANGES THE CAPTION STRIP** (the page behind the caption changes) and can be taken for the caption (SV-11320 line 5: the work order opening at 133.8 s was picked; the caption came at 137.3 s). The check image shows it at once — the strip still carries the previous caption. Since 2026-10-16 the tool takes the LARGEST strip change within 4 s of each estimate, which picks the caption automatically (re-validated on SV-11319/11320/11321); if it still misses, pin the right time with `anchor_mux.py ... --fix n5=137.3`, read off the printed changes list (`<out>.anchors.json`). (vi) **Two accounts in one film:** never sign out mid-film (it can end the shared session) — record each account as its own part, voice and cut each, then join with ffmpeg `concat` (v+a). Example: `build/sv11338-header-avatars-2026-10-16/voiceover/` + `scripts/VR38.mjs`. (5e) **Read the build marker in the opening caption** — on SV-11338 it was the caption that revealed staging had redeployed mid-pass. (5f) **CUT THE STILLS BETWEEN SPOKEN LINES (Rule 107 on a voiced film, proven 2026-10-16, SV-11319):** the voice covers only its own line; page loads, a location switch or a re-render between lines still leave 5–10 s of nothing happening (SV-11318/11337/11338 were posted with 9.5–11.6 s of it). After `anchor_mux.py`, run `python3 build/testing-tools/idle_cut_voiced.py <film.mp4> <film.mp4.anchors.json> durs.json <out.mp4>` — it finds every still stretch (top bar ignored), protects each spoken line (offset … offset + clip + 0.3 s), shortens what is left to 1.5 s (2 s at the end), and cuts picture and sound together so the voice stays on its caption; prints before/after, seconds removed and the new offsets. Re-check: caption strip 0.3 s after each NEW offset + `volumedetect` loudness there. SV-11319: 69.7 s → 49.3 s, 20.7 s removed. (6) Keep captions clear of the thing being checked: hover the top card of each column, not cards low in one column. Example: `build/sv11394-board-card-hover-shadow-2026-10-16/scripts/VR.mjs` + `voiceover/`.

**What it is:** a real-time MP4 of the test being driven on the environment tested, with a visible red pointer, a click ripple and a plain caption bar, attached to the ticket and embedded at the bottom of the QA comment.

**1. Record** — `build/testing-tools/qa-session.mjs`:
```js
const s = await open({env:'branch', ticket:'9828', dir:'/tmp/qa9828', cookies:C, quick:'admin',
                      vp:{width:1900,height:1000}, record:'/tmp/qa9828/rec'});
await s.caption('SV-9828 - QA branch sv9828, build v26.40.8-71ec2f7, 7 Oct 2026', {hold:3000});
await s.glideClick('button_create_return');       // pointer glides, control scrolled into view, then clicked
await s.pointBeside('stock_quantity_badge_<id>');  // points AT a value without covering it
const r = await s.close();                         // -> {video:'<...>.webm', startSec}
```
- `record:<dir>` turns on Playwright `recordVideo` at the viewport size and injects the overlay (pointer + ripple + caption).
- **Captions survive page loads** (kept in `sessionStorage`). One caption per step, in the screen's own words, ending with the observed value (*"After cancelling: 18.75 Available (the 0.5 is back)"*).
- **Read values live and put them in the caption** — never type an expected number into a caption.
- **Use `s.confirm()` for any confirm button** (Rule 102: ShopView asks twice).
- Recordings don't show the real mouse, so **move the pointer with `glideClick`/`pointBeside`** — a bare `mouse.click(x,y)` teleports and the viewer can't follow.
- Width 1900: at 1600 the Returns ⋮ column is off-screen and a click lands outside the window (hit 2026-10-07).

**2. Finish** — `python3 build/testing-tools/finish_recording.py <video.webm> <startSec> <out.mp4>`
  **(2026-10-16, Standing Rule 107) the finish step now CUTS IDLE PAUSES:** every still stretch longer than 1.5 s is shortened to 1.5 s (final result keeps 2 s) using ffmpeg `crop` (drops the top bar, where the clock-in timer ticks) + `freezedetect=n=0.006` (0.0008 read webm compression speckle as movement and left a minute of waiting in, SV-11398), then `select=between(...)`+`setpts=N/FRAME_RATE/TB`. It prints `duration_before_s` / `duration_s` / `idle_removed_s` — record them. Proven: 340 s → 139 s, all steps and captions kept.
- Trims everything before `startSec` (the login / quick-login / wake-up), so **no login screen or credential appears**.
- H.264 + yuv420p + faststart, 1280 wide, 25 fps, CRF 28 ≈ 0.7 MB per minute. ffmpeg comes from `pip install imageio-ffmpeg` (has libx264).
- **Verify before posting:** `ffmpeg -v error -i out.mp4 -f null -` prints nothing (clean decode); sample a frame every 8 s into a grid and **look at it** — captions present, pointer not covering the evidenced value, final frame shows the result.

**3. Attach + embed (Jira)** — upload like an image (`POST /rest/api/3/issue/KEY/attachments`, 1 GB limit), then at the bottom of the comment:
```
h3. Screen recording
!sv9828-cancel-return-recording.mp4|width=1280,alt="sv9828-cancel-return-recording.mp4"!
_What it shows, in one line: environment, build, date, the values seen._
```
This is the same embed teammates use (SV-10996, SV-9958) — Jira stores it as an ADF `media` node `type:file` and renders an inline `<video>` player (`data-testid="media-video-element"`).

**4. Read back** — the comment's ADF has the media node, the attachment is `video/mp4` with the uploaded byte size.
**Honest limit of the read-back:** Playwright's Chromium has **no H.264** (`canPlayType('video/mp4; codecs="avc1.42E01E"')` = `""`), so a headless check can see Jira's player but **cannot play it**. Playback proof = the clean local decode + the frame grid; the reader's Chrome/Edge/Safari plays H.264.

**Traps hit filming SV-10142 on production (comment 78321, 8 Oct 2026):**
- **Run the bridge as its own long-lived background task** (`node build/testing-tools/staging-bridge.mjs > /tmp/qa10599/bridge.log 2>&1` with `run_in_background`). Started with `nohup … &` inside an ordinary shell call it died when that call's shell was reset, and every browser launch then failed with `ERR_PROXY_CONNECTION_FAILED`.
- **Captions persist per origin in sessionStorage** — clear the caption (`s.caption('',{hold:0})`) before each navigation, or the previous step's caption is filmed over the next page.
- **`s.api()` runs inside the page**, so it fails (`Failed to fetch`) while the page is on another origin such as `portal.shopview.com`. Go back to the app (`s.go('/workorders')`) before calling it — and above all before restoring a setting.
- **To point at text in a long document** use `page.getByText(t,{exact:true})`, take the last visible match, `scrollIntoViewIfNeeded()`, then glide the pointer beside its box; a DOM `querySelector` scan picked a hidden copy on the portal and left the pointer at the top of the page.
- **Production's invoice design switch on screen:** initials → `Settings` → left menu `Settings` → `Invoice` tab → `Legacy invoice layout` → `Save Details` (`/administration/settings`). The API route is §AC.8.

**Traps hit on the first real post (SV-9828 comment 78155, 7 Oct 2026):**
- **Frame 0 must not be the sign-in page — Jira uses an early frame as the preview image.** A 0.3 s pre-roll left the quick-login screen in the first half-second (no credentials, but not what we promise). `finish_recording.py` now starts **0.6 s after** the logged-in moment. **Check: extract the first 3 s at 5 fps and look.**
- **Replacing a video under the SAME filename does NOT repoint the comment.** After deleting the old attachment and uploading the new one, re-saving the wiki text kept the OLD media id (`d87861f5…`) and the comment showed "Preview unavailable". Fix: read the new file's media id from `GET /rest/api/3/attachment/content/{id}?redirect=true` (the `Location` header carries `file/<uuid>`), swap it into the comment's ADF and `PUT /rest/api/3/issue/KEY/comment/{id}` with the ADF body. **Simpler next time: upload a replacement under a NEW filename.**
- **Jira stores the wiki embed at the wrong height unless you give it:** `!file.mp4|width=1280,height=674,alt="file.mp4"!` (it stored 1280×183 without `height`).
- **Jira takes 40–220 s to process a video.** Until then the thumbnail endpoint returns a 200×200 PNG placeholder; when ready it returns a JPEG in the video's shape. **Poll `GET /rest/api/3/attachment/thumbnail/{id}` until it is a JPEG before checking the page.**
- **Page check:** `build/testing-tools/jira-page-media-check.mjs` opens the ticket with the Atlassian cookies, scrolls to the "Screen recording" heading and lists `media-card-inline-player` / `media-video-element` with their sizes; also compare the comment's media `id` with the attachment's `file/<uuid>`.

**Traps hit while building this:** `pgrep -f`/`pkill -f` on a pattern that appears in your own command line matches your own shell (an `until ! pgrep -f "node x.mjs"` loop never ends; `pkill -f "until ! pgrep"` killed the shell — §U.0b). Wait for a background run by its output file instead.

**§AK addendum — TWO-BROWSER SIDE-BY-SIDE FILM (proven 2026-10-19, SV-11119).** Open two recorded sessions (`record:` dir each, 1440x900 — at 960 wide the Work Orders page switches to the phone layout and Board View is not there). Stamp `Date.now()` right after each `session()` returns (rAw, rBw) and again when both boards are ready (wR). Each video's start time = return stamp − `startSec`, so trim A at `(wR−rAw)/1000+startSecA` and B at `(wR−rBw)/1000+startSecB` (minus ~1 s), scale each to 1200x750, `hstack` with a 6 px grey divider, then `finish_recording.py comp.mp4 0 out.mp4 --width 2406`. Embed at width=1280,height=399. Script: `build/obsolete-recheck-2026-10-19/sv11119/vr19-recording.mjs`.

## §AL — ACCOUNTINGHUB PLAID BANK CONNECT, end to end (proven 2026-10-08, SV-10878 on sv10360)

> Two sections used the name §AL. The other one is now **§AL-2** (ShopCoach: run every assistant + why the model can't be seen (proven 2026-10-21, SV-10673)). An older note saying "§AL" may mean either.
- **Reach it:** top-left module switcher (`module_selector_trigger`, reads "ShopHub") → `module_selector_row_accounting` ("AccountingHub") → BANKING > Transactions → `button_connect_accounting_bank_transactions` ("Connect a bank"). API host `sv<ticket>api…`, paths `/api/accounting/...`.
- **Plaid sandbox sign-in (QA branches only):** "Continue without phone number" → type `Platypus` → "First Platypus Bank" — pick the LAST exact-name match (the non-OAuth sub-bank) → `user_good` / `pass_good` → Submit → Continue → **"Finish without saving"** (an extra screen). 14 accounts come back. **Inside the Plaid iframe, click with a DOM `.click()` via `locator.evaluate`** — Playwright clicks time out at dpr 2. Helper: `build/sv10878-plaid-connect-2026-10-08/scripts/plaid.mjs` (`plaidLogin(s,{shot,bank})`).
- **Selection screen test-ids:** `checkbox_include_accounting_bank_connect_N` · `select_gl_mode_…_N` ("Create a chart account automatically" / "Use an existing chart account") · `select_existing_…_N` · `button_submit_accounting_bank_connect` (below the fold — scroll it into view first).
- **Keep the one-time sign-in for many API checks:** `page.route('**/plaid/exchange', r => { body = r.request().postData(); r.abort(); })`, click Connect, then POST `/api/accounting/banking/plaid/exchange {public_token,start_date,selections:[{plaid_account_id, account_id|null, new_account_number?, new_account_name?}]}` yourself. **A refused (422) request does not spend the token** — reuse it until one returns 200. The abort navigates the page, so make the calls from a SECOND tab (`s.ctx.newPage()`).
- **Chart accounts:** `POST /api/accounting/accounts {account_number,name,type:'asset',sub_type:'bank'}` → 201. Make inactive = the account page's "Make inactive" → `DELETE /api/accounting/accounts/{id}` (a `PUT is_active:false` is IGNORED). Bank accounts: `GET /api/accounting/bank-accounts?per_page=100`. There is NO endpoint that lists Plaid items (`/banking/plaid/items` → 404) — **but you CAN COUNT them: Transactions > `Sync now` (`button_sync_accounting_bank_transactions`, `POST /api/accounting/bank-accounts/sync`) shows "Sync started for N bank connection(s)" = the number of connected PlaidItems.** Read it before and after an action to prove a connection was or wasn't saved (SV-10878 check 11).
- **PRODUCTION cannot do a Plaid before-capture:** prod Plaid is LIVE (a "Confirm you're human" check, only "Third Q Platypus Bank" listed) — no sandbox sign-in. Also the prod Admin role lacks the AccountingHub banking permissions (`403 "Missing permission: banking.manage."`); add the `accounting*` fe-permissions with `PUT /api/roles/{id}` (snapshot first, restore and compare the 45 ids after).
- **Bank statement import (CSV) — use the screen or the upload path:** bank card ⋮ (`button_card_menu_accounting_bank_transactions_<bankId>`) → `button_card_import_…` "Import statement"; defaults are Date / Description / Amount, "One signed column", YYYY-MM-DD, deposits positive. The screen POSTs multipart to **`/api/accounting/upload/bank-accounts/{id}/import`**; a direct multipart POST to `/api/accounting/bank-accounts/{id}/import` arrives EMPTY (422 "file field is required") (SV-10902).
- **Bank transaction splits / customers (SV-10902):** list = `GET /api/accounting/bank-transactions?account_id=<CHART account id>&tab=for_review|categorized|excluded` (each row has `splits[]`, `party`, `party_summary.kind` blank/single/split, `mutation_version`). Split on screen: row ⋮ (`button_actions_…_<txnId>`) → `button_split_…` "Split"; dialog test-ids `select_split_account_N_accounting_bank_splits`, `input_split_amount_N_…`, `select_split_party_N_…`, `button_add_split_accounting_bank_splits` "+ Add split line", `button_save_accounting_bank_splits` "Save splits"; reopen a split row via "Split (n)" (`button_split_summary_…`). **On a first split every new line inherits the row's customer**; a line added later with its customer untouched stays blank. Rules: `button_new_accounting_bank_rules` → `input_name_…`, `input_pattern_…`, `radio_party_action_set_…` + `select_party_accounting_bank_rule`, `select_category_…` ("Set account"), `checkbox_apply_now_…` "Also apply to For review now", `button_save_…`; or the list row's `button_apply_accounting_bank_rules_<ruleId>` (no confirm dialog). An active rule also fires on every later import that matches it — delete test rules when done.
- **Bank row Edit dialog / conflicts / matching (SV-10903):** row ⋮ → `button_edit_accounting_bank_transactions_<id>` "Edit" → `select_category_accounting_bank_details` (Account), `select_location_…`, `input_payee_…`, `input_memo_…`, `button_save_…`; conflict banner `banner_error_accounting_bank_details` + `button_reload_…` / `button_dismiss_error_…`. Inline memo lives under the row: `button_expand_…_<id>` then `input_inline_memo_<id>_accounting_bank_transactions` (saves on blur). A refused inline save locks the row (`notice_party_…`, `button_reload_party_…`). Details save = `PUT /api/accounting/bank-transactions/{id}/details` with `mutation_version` (409 `stale_transaction` on a stale version; **422** for a matched row). Two tabs = `s.ctx.newPage()` — each tab keeps its own cache, so a change in one makes the other stale. **Make something to match:** `POST /api/accounting/journal-entries {entry_date, memo, lines:[{account_id,debit_amount,credit_amount}]}` hitting the bank chart account for the same amount within ±5 days → row ⋮ → `button_match_menu_…` "Match transaction" → `button_pick_entry_accounting_bank_match_<jeId>` "Select" → `button_confirm_dialog` "Match entry" (one click, no second confirm). **To open Edit while an inline save is in flight**, hold that one request with `page.route('**/bank-transactions/*/details', …)` (disclose it as an induced delay).
- **Testing the Edit dialog's Reload/error paths (proven 2026-10-08, SV-11026 on sv10360 `v26.40.8-e20f5ff`):** a stale 409 re-bases the form from the 409 body (Reload sends **no** request); fields typed in the dialog are kept, untouched ones take the latest row. Reload only refetches (`GET /api/accounting/bank-transactions?account_id=…&tab=for_review`) when the row is **grid-locked** — to get that with the dialog open, hold the row's inline memo `PUT …/details` with `page.route`, open Edit, click Save (it waits), then release the inline PUT against a row another tab already changed (409 → locked). Failing that GET (route → 500) proves "a failed Reload keeps banner + edits". Matched/excluded rows answer **422** `{"field":"transaction"}` → message in the dialog + `button_dismiss_error_accounting_bank_details` (closes the window), Save disabled. **For "other save errors" fulfil the PUT with a 500, never `route.abort()`** — on a QA branch a network drop redirects the whole page to `sleep.qa.shopview.com` (environment idle page). A 1,200-char memo is accepted (no length refusal).

### §AM — Part sales: finding one, editing its parts, and testing per role (proven 2026-10-13, SV-10628, sv10628 `v26.40.17-ec15c08` + production `v26.40.17-f5bf8f4`)
- **Where part sales live:** top menu **Parts** → left menu, under **SALES & SERVICE**, **Part Sales** (`parts_nav_part_sales`, `/parts/part-sales`). NOT Parts → Inventory (that is the page Parts opens on). The list opens filtered to **Estimate + Approved** only (`?status=estimate&status=approved`) — to see completed ones click the blue **Status: Estimate, +1** chip (`filter_chip_status`) → **Clear selection** → tick **Completed** (URL `?status=complete`). The list's own search is `page_search_toggle` → `page_search_input` ("Type to search").
- **Global search (QA lead's preferred route):** the header box `global_search_trigger` ("Search customers, work orders, parts..."), results window has tabs incl. **Part sales (n)**. ⚠️ **On per-ticket QA branches the search index shows newer part sales with the BRANCH prefix** — P2-209 is listed as **"P10628- 209"**, so searching "P2-209" finds nothing while **"209"** finds it; older ones (P2-206) keep their normal number. Search by the number part only, then open the **Part sales** tab. Clicking the result opens `/parts/part-sale/{id}/part-requests`.
- **Editing a part on a part sale:** only the Parts grid — inline `input_sell_price_{partRequestId}` (the test-id is ON the `<input>`; type, Enter → `POST /api/work-orders/parts/change`). The part's ⋮ (`button_part_request_menu_{id}`) offers only **Add Part Fee / Discount** — there is no edit dialog on part sales. Paid/invoiced part sales grey the input out.
- **Editing a part on a service work order:** Parts tab grid (`/workorders/{id}/part-requests`, same input ids), OR **Lines** tab → click the part (`part_number_{partRequestId}`) → **Edit Part** dialog (`input_workorder_part_sell_price`, `input_workorder_part_description`, `button_workorder_part_save` = **Save & Close**). ⚠️ An icon sits over the CENTRE of `part_number_*` — click with an offset (`click({position:{x:40,y:20}})`) or nothing opens. A role without "see financial data" gets the same dialog with only Part Number / Description / Quantity.
- **Testing a fix as a non-Admin role (production too):** reset the role to template FIRST (Standing Rule 105), assign it to a test user, log in AS that user — never impersonate with `switch-user` + hand-made localStorage (renders a blank app: `fe_permissions_wrapper` must be the `data` object of `/api/auth/me/fe-permissions`, and the user's location must be one they hold). Production test user for this: **bilal.muzamil+tech@shopview.com** (normally **Technician**; restore it, field-identical, after). On the branch the dev **Tech** quick-login user (`tech@shopview.com`, staff `d2cb20a6…`) is the one to re-role.
- **Roles that cannot be reset:** on the branch **Office User** and **Time Clock User** show a padlock (`lock_role_{id}`) and only `action_view_{id}` — locked, so always at template; `roles.mjs resetRole()` reports them as LOCKED instead of failing.
- **Permission atoms behind `parts/change`:** the gate is `ROLE_PART::CREATE_AND_EDIT` or `ROLE_WORK_ORDER::CREATE_AND_EDIT`. `seeFinancialData` alone carries the PART atom and EVERY view mode (`woFullViewMode` / `woTechViewMode`) carries the WORK_ORDER atom (`api/src/Auth/UI/Cli/OneOff/Mapping/FEPermissionMappings.php`) — so a custom role that can merely VIEW part sales still passes the server gate; the screen greys the field out (Rule 24 → PASS, API-only → Rule 94, ask). A role that can see a part sale at all cannot be built without one of the atoms.
- **Totals check:** after a price change the left **Financial Info** card (Parts / Subtotal / tax / Total / Balance) updates on reload; verify the Parts delta = (new − old) × quantity.
- **The browser bridge** (`node build/testing-tools/staging-bridge.mjs`) dies when started with `nohup … &` inside a normal shell call, and a `run_in_background` task is killed at the 2-hour limit — restart it as a background task and re-copy `port.txt` into every harness dir when browser launches fail with `ERR_PROXY_CONNECTION_FAILED`.

### §AN — "Missing required parameter" and other unreproducible save errors (proven 2026-10-13, SV-11243, production v26.40.17-f5bf8f4)
- **The red toast shows only the FIRST error message, never the field.** The server's reply names it: `{"errors":[{"<field>":"Missing required parameter"}]}`. Get the reply, not the toast.
- **Find what a save requires:** POST `{}` to it and read the list. `/api/work-orders/parts/change` (Edit Part on a PICKED part) requires `id, part_category_id, work_order_id, description, quantity, sell_price, discount, core_charge, status`; `/api/work-orders/part/change-request` (Edit Part Request) requires `id`; `/api/work-orders/part/make-request` requires `line, work_order, description, quantity, part_source_type`.
- **NULL ≠ empty string on this API:** `null` → "Missing required parameter"; `""` is ACCEPTED (201) and written — probing with `""` changes the record (a part with status `""` then disappears from the Lines view). Probe on your own test record only.
- **Edit Part dialog modes** (`app/src/components/ts/work-orders/PartDialog.vue`): `part_category === 'requested'` → "Edit Part Request" (Cancel Order, `change-request`); anything else → "Edit Part" (Return, `parts/change`). It sends `status` as the DISPLAY LABEL from the lines data, `part_category_id` = the part's own category or the org's `isDefault` category (none flagged → empty), `quantity` = the part's quantity (or the bin sum when the bin amounts were edited), `description` = description || name.
- **Swapping a requested part to Inventory** (pencil `button_edit_part_<id>` → `select_part` → pick the "Inventory Qty: n" option → `button_workorder_part_save`) keeps the request's quantity even when it exceeds stock; **Pick** (`button_part_request_action`) then picks the full quantity with no prompt and drives stock negative.
- **Inline Add Part row** on the Lines tab (`button_add_part`): `select_inline_part_number`, `input_inline_part_description`, `input_inline_part_quantity`, `select_inline_part_category`, `input_inline_part_cost`, `input_inline_part_sell_price`, `button_more_options_inline_part`, `button_save_inline_part` → `part/make-request`.
- **Customer-account capture:** `build/sv11243-missing-required-parameter-2026-10-13/client-console-script.js` — paste in the console on the work order page; reads `GET /api/work-orders/lines/{id}` (cookie auth, same as the screen), lists matching parts and any part with an empty required field, reports the default category, and hooks XMLHttpRequest to print the next part save's payload + server reply. Tested on production before handing over.

**§AN.1 — The SV-11243 trigger, confirmed 3+1 times on production (13 Oct 2026):** a part request first added from the **Catalog** option of a part number that also exists in **Inventory** → click its part number → *Edit Part Request* → Part Number → choose the **Inventory Qty** option of the same number → the title flips to **Edit Part** (picked-part mode) → any Amount (1 / 25 / blank) → **Save & Close** → `POST /api/work-orders/parts/change` with the Inventory part's data and **no `id`, no `status`** → 400 `{"errors":[{"id":"Missing required parameter"},{"status":"Missing required parameter"}]}`, toast "Missing required parameter. Please try to resolve this.", dialog stays open, nothing saved. A request first added under a **different** (generic) part number keeps the title "Edit Part Request" and saves fine — so "replace a generic part" (the ticket's summary) does NOT reproduce it. Inline Add Part row labels: *Part number · Description · Qty · Category · Cost · Sell price · More options · Save*. Ready data on production (Trucks Hill 2): **S2-968** (`/workorders/4b2e1143-122d-471f-a045-7fdf89e6a404/lines`), part **ZZ11243-920183**, four Auth To Order rows to start from. Rendered comment picture order is readable from `?expand=renderedBody` (`/rest/api/3/attachment/content/<id>` in order).

### §AO — Customer delete: blockers, messages and the paid-work-order server gap (proven 2026-10-14, SV-9055, sv9055 `v26.40.17-f88c11c` + production `v26.40.17-f5bf8f4`)
- **Delete a customer on screen:** customer page → pencil next to the name (`button_base`) → bottom of the Edit Customer pop-up **Delete** (`button_delete_customer`) → Confirmation pop-up **Delete** (`button_confirm_dialog`) → `POST /api/customers/delete {company_id}`.
- **What blocks it, and what the user is told** (branch): work order / part sale / contact / asset → Delete greyed out, hover tooltip *"This company cannot be deleted for the following reasons: …"* (same on production); open store credit only → refused, *"This customer has open credit. Reverse it from the location that issued it, then delete the customer."* (**production deletes it, credit and all**); note only → deletes; leftover payment/held deposit with no work order → *"You cant delete company with existing transactions"* (only reachable through the server gap below).
- **Seed each blocker:** store credit on screen = customer **Invoices** tab → **Issue Credit** (`button_issue_credit_customer`) → `input_credit_memo_amount`, `radio_credit_memo_outcome_hold`, `input_credit_memo_reason` → **Issue Credit** (`POST /api/credit-memos`). **New Payment** is greyed out on a customer with no invoices. Note: `POST /api/note/create {type:'customer', reference_id:<company_id>, content}` (`company` is rejected). Part sale: `POST /api/part-sales {company_id}` needs a contact on the customer first ("Customer not found" otherwise).
- **Assets/contacts of one customer:** `GET /api/customers/view/{id}` → `data.company.vehicles[]`, `contacts[]` — **not** `GET /api/vehicles?company_id=` (unfiltered).
- **Server gap (SV-11276):** an invoiced or paid work order shows no Delete in its ⋮ menu (`button_work_order_nav_bar_menu`: Audit Log / Timesheets / Print Work Order), and `GET /api/work-orders/view/{id}` reports `deletable:false`, `deletable_reason:"Paid work order cannot be deleted."` — but `POST /api/work-orders/delete {work_order_id}` returns 201 and removes it; the payment stays on the customer. **Never use that request to build a test state** (Standing Rule 106(b)).
- **Closing a ticket as Obsolete with a reason (SV-11276, 2026-10-14):** transition id `8` "Close" → OBSOLETE (resolution Done). A comment put in the transition body's `update.comment` was **silently dropped** (204, no comment) — post the comment separately (`POST /rest/api/2/issue/{key}/comment`) and read it back.

### §AP — Completion wizard: Resolve cores (proven 2026-10-14, SV-10841, sv10841 `v26.40.17-c177759` + production `v26.40.17-f5bf8f4`)
- **Open:** work order Lines tab → the line's green **Complete** (`button_action_complete_line_<lineId>`). Tech stories step: type in `input_tech_story_<lineId>` (a TEXTAREA) and press Tab — it saves (`lines/change-story`) and moves on.
- **Step pills** (`pill_step_tech-stories`, `pill_step_pick`…, `pill_step_resolve-cores`, `pill_step_receive`) can be clicked to jump ahead — e.g. decide cores before **Pick All** (`button_pick_all` → `pick-inventory-parts {partRequestIds}`).
- **Rows (branch build):** `list_cores_inventory` / `list_cores_special_order`, `row_resolve_core_<key>`, `text_core_subtitle_`, `text_core_charge_`, `text_core_charge_note_`, `button_resolve_core_ok_/not_ok_<key>`. **Production has none of these row ids** — click OK by text: `.q-dialog button:has-text("OK · Returned")`.
- **Buttons:** `button_complete_work_order` ("Complete All Lines" on the branch, "Finish Work Order" on production) → `handle-cores {cores:[{partId,isCoreOk}]}` + `simple-complete`; `button_resolve_cores_continue` = **"Save Core Decisions"** when a Receive parts step follows; `button_defer_cores` = "Continue Without Resolving" (completes the line with `lines/bulk-status`, does **not** save any core decision — same on production).
- **Mark Reviewed** on a work order with open cores reopens Resolve cores.
- **Give an inventory part a core:** `POST /api/inventory/parts/change {id, catalog_part_id, category_id, quantity, purchase_price, sell_price, vendor_id, min, max, tags, bins:[{id:<binLocationId>, quantity, isDefault}], core:true, core_charge}` — the list row's bins are `binLocations[].binLocationId` (sending `id` from the wrong key → 400 `[0][id] This field is missing`).
- **Auto-pick:** `POST /api/organizations/settings/change` with the full settings object and `autoPickInventoryParts:true` (diff before/after to prove only that key moved; put it back).
- **Screenshots:** a 1000-px-high viewport cuts off the third core row (the dialog scrolls) — use a taller viewport when a picture must show 3+ rows.

### §AQ — Inventory lists, Part History page and vendor returns by screen (proven 2026-10-14, SV-10072, staging `v26.40.17-ddb9ba1` + production `v26.40.17-f5bf8f4`)
- **Paging `GET /api/inventory/parts`:** `?pagination[rowsPerPage]=100&pagination[page]=N` (the response echoes `pagination.page`). `limit`/`page`/`rowsPerPage` are silently ignored → page 1 every time.
- **Part History page:** `/parts/history/{inventoryPartId}` (rows `tbody tr`; vendor-return rows read *"Returned qty 2 from WO # / Qty: 16 → 14 (-2)"*). Staging has `button_part_history_<id>` on the Inventory row; production's build has no id — open the address.
- **Inventory row ids:** `table_cell_name_<id>`, `stock_quantity_badge_<id>` ("16 Available"), search via `page_search_toggle`. A saved **Bin Location** filter chip (`filter_chip_clear_gridLocation`) can hide the part — clear it with a coordinate click (a span intercepts the normal click).
- **Vendor return by screen (manual):** `/parts/create-return` → `select_vendor` → `create_return_part_select` → `input_return_qty_0_0` → `button_save_manual_return` = `POST /api/part/manual-return-request/create` (stock comes off here; **no Part History entry is written** — staging and production). Then Parts → Returns tick `return_request_checkbox_<id>` → `button_receive_credit` → `/parts/confirm-return?id=<id>&isManualReturn=1` → `input_credit_memo_number` → `button_post_credit` = `POST /api/part/manual-return/{id}/create` → `{return_id}`.
- **add-item (API only, no screen):** `POST /api/inventory/returns/add-item {return_id, inventory_part_id, quantity, credits}` → 201 `{"data":[]}`; unknown keys and unknown part ids are accepted silently; `return_request_id` is stored but not looked up; quantity may exceed on-hand (stock goes negative).
- **Put staging stock back:** `POST /api/inventory/parts/change` with the list row's fields and `quantity` + `bins:[{id:<binLocationId>,quantity,isDefault:true}]` — logged as a *Cycle count* in Part History.

### §AR — Time-zone and date bugs: drive the browser's time zone and clock (proven 2026-10-15, SV-10795, sv10795 `v26.40.17-5d3a257` + production `v26.40.17-f5bf8f4`)
- **Browser time zone:** `open({..., tz:'America/New_York'})` in `build/testing-tools/qa-session.mjs` (Playwright `timezoneId`). A date-only value parsed as UTC shows one day early in any zone behind UTC — test at least one zone behind UTC (New York / Los Angeles / Honolulu), UTC, and one ahead (Karachi / Tokyo / Kiritimati). **Support impersonating from Pakistan cannot see a behind-UTC bug** — that is why "works for me" happens.
- **Time of day:** `await page.clock.install({time:new Date('2026-10-15T10:00:00-04:00')})` before the first navigation; cover a time when the local date equals the UTC date and one when it differs.
- **Work order notes:** Notes tab `link_notes_tab` → `button_new_note` → dialog `input_note_content` (textarea), `date_icon_reminder_date` (calendar; `date_today_button_reminder_date`), `date_input_reminder_date` (**read-only**), `button_save_note` → `POST /api/note/create {type:'work_order', reference_id, content, reminder_date:'Oct 15, 2026', …}`; stored as `reminderDate:'2026-10-15'`. Card `note_card_<id>` (reminder text + bell inside; red `rgb(229,57,53)` = due today/overdue, grey otherwise); menu `button_note_actions` (not unique — scope to the card) → `menu_item_edit_note` → `POST /api/note/update`.
- **Calendar (Quasar):** month/year buttons in `.q-date__navigation`, days `.q-date__calendar-item--in button`.
- **Opening a work order from the list:** click the number cell (the row itself does nothing). Lines → Notes via the tab mounts two New Note dialogs on one click (harmless; use `.q-dialog').last()`).

## §AS — Vendors: create, duplicate checks, list order (SV-11071, proven 2026-10-15)
- Screen: top menu **Parts** → left menu **Vendors** (`parts_nav_vendors`, under SUPPLY CHAIN) → `/parts/vendors`. Search: `page_search_toggle`.
- New vendor: `button_new_vendor` → dialog fields `input_vendor_name`, `input_vendor_address_1/2`, `input_vendor_city`, `input_vendor_postal_code` (upper-cased by the form), `select_vendor_state`, `select_vendor_country` (defaults Canada), `select_vendor_tax` (**required** — Save does nothing useful without it), save = `vendor_save_button` ("Save & Close"). Request: `POST /api/parts-catalogue/add-vendor`.
- Duplicates (fix branch sv11071): same name + same address → 400 "A vendor with this name and address already exists." (toast adds "Please try to resolve this."); same name, different address/country → 409 → **Confirmation** dialog `button_cancel_dialog` (Cancel) / `button_confirm_dialog` (Create).
- Edit: `/parts/vendor/{id}/contacts` → `button_edit_vendor` → `POST /api/parts-catalogue/change-vendor`; same-name warning "Another vendor named "…" already exists. Save anyway?".
- List: `GET /api/parts-catalogue/vendors?pagination[page]=N&pagination[rowsPerPage]=100&pagination[sortBy]=&pagination[descending]=false&search=<text>` → `.data.collection` (the `search` param works). Sort preference: `GET/PUT /api/users/me/preferences/parts-vendors {value:{sortBy,descending}}`; reset with `{value:{sortBy:null,descending:false}}` (`{value:null}` → 400).
- Gotcha: when a reproduction step creates a "new" record, pick a value the matrix never used — test runs may already have created it.

## §AT — Lines tab Labor rows, clock in/out, moving a time entry (SV-11398, proven 2026-10-16 on staging)
- **Read every Labor name on screen:** rows are `tr.wo-table-row` with class `line-row-<lineId>`; 4 cells in the admin view, **3 in the technician view**; first cell "Labor" on the first row and empty on extra rows. The name is the first `span` inside `div.row.items-center.no-wrap`. **`[data-test-id^="line_labor_name_"]` misses rows drawn without an id — e.g. "Deleted user".** Data: `GET /api/work-orders/lines/{woId}` → `.data.collection[].tasks[]` (`first_name`, `tech_exists`, `logged_time_decimal`); an empty row is `tech_assigned_id:null, tech_exists:false`.
- **Clock in/out on a line:** `button_clock_toggle_task_<lineId>` (Start clocks in the signed-in user, who takes the line's empty Unassigned row) → same button again (Stop) → dialog `input_tech_story` + `button_clock_out`.
- **Move a time entry:** `button_work_order_nav_bar_menu` → `menu_item_timesheets` ("Timesheets (n)") → page `/workorders/{id}/timesheets` → hover the row → `button_edit_timesheet` → *Edit Timesheet* (`select_timesheet_line`, options "1 Service - …", "2 Replace - …") → `button_save_timesheet` → `POST /api/technician-tasks/change` 201. Same dialog from Reports → Timesheet Activities (`/reports/punch-clock-activities`, row `button_edit_timesheet`).
- **A real technician on staging:** `open({quick:'tech'})` = **Tech ShopView** (role Technician). Don't use switch-user for screen checks.
- **Fresh WO with two approved lines:** `POST /api/work-orders/create` + `POST /api/work-orders/{id}/lines/create-from-canned-line {canned_line_id,status:'authorized'}` (Heavy Duty canned ids: Cabin air filter `17e46eee-…`, Suspension air bag `1f91a6d5-…`); the lines response `.data` is an object with `collection`, not an array.
- **(SV-11253, 2026-10-27) Move labour to line:** the LINE's right-click menu (right-click the line row, e.g. 250 px right of `line_number_<lineId>`) → `menu-item_move_labor` → dialog *Move labor to line:* (`select_technician` multi-select of the line's assigned technicians, `select_move_labour_target_line`, confirm `button_confirm_dialog` "Move to line") → `POST /api/work-orders/tasks/move {tasks:[<line task objects + name>], line_id:<target>, workOrderId}` 201. The item shows only when the role has `woMoveLabor` AND the line has `assigned_techs`. Edit labor (pick a technician on a line) = same menu `menu-item_edit_labor` → `select_technician` → `button_save_labour`. **If the item is missing, the role's toggle is OFF — switch it on (Standing Rule 114):** Settings → Roles & Permissions → pencil on the user's role → under the Work orders block, toggle **Move labor** (sits under *Receive later*) → Save → Edit Anyway → Confirm Permission Updates; re-read the role, log in again. **If the toggle will not stay on** (saves with no error, reads back off; QA lead's video on SV-11253 shows it on Admin and on a new role), the permission does not exist in that environment: per-ticket QA branches are built from a database template that never got `woMoveLabor` / `woReceivedLater` (production got them from one-off commands — Slavcho, SV-11253 comment 79552). Confirm by comparing `GET /api/fe-permissions` with production (QA 59 vs 61), then ask the developer to run those commands on the branch; afterwards log out and back in (permissions load at login) and switch it on.
  - **(2026-10-27, proven) Picking a technician in the Edit labor / Move labor `select_technician` multi-select:** clicking the option by coordinates does NOT register (the save then sends `assigned_techs:[]`). Click the box, TYPE the first name, then click the filtered `.q-menu .q-item` with a Playwright locator (`filter({hasText})`), then click `dialog_title` to close the list (not Escape — it can close the dialog). The box then reads the name.
  - **Work order timesheet editor:** the work order's top-right ⋮ (`button_work_order_nav_bar_menu`, just left of *New Line*) → `menu_item_timesheets` "Timesheets (n)" (route `/workorders/<id>/timesheets`); hover a row → edit icon at its right end (`button_edit_timesheet`) → *Edit Timesheet* (`select_timesheet_line`, Save) → `technician-tasks/change` + `technician-tasks/move` 201.
  - **Reports → Timesheet Activities → New** = *New Timesheet* (`select_timesheet_staff`, `select_timesheet_department`, `select_timesheet_work_order`, `select_timesheet_line`, dates typed as "Oct 26, 2026 08:10 AM", future refused) → `POST /api/technician-tasks/create {start_date:'DD/MM/YYYY HH:mm', end_date, tech_assigned_id, department_id | work_order_id+line_id, resolve_overlaps:true}` 201. Department clock-in `department-clock-in {department_id}` returns `technician_task_id`; clock-out from the header stop button → `department-clock-out {task_id:<that id>, description}` 201.
  - **`jira_post_qa.py` on a QA branch:** pass `--build-url https://svNNNN.qa.shopview.com/ --build-cookies /tmp/<cookies>.json` — without it the gate reads STAGING's build marker (it stopped SV-11253's post with staging's `f2d183d`).
- **(SV-11565) Timesheet edit request shape:** Edit Timesheet (`select_timesheet_department` / `select_timesheet_work_order` / `select_timesheet_line`, `button_save_timesheet`, Save disabled until something changes; overlap → *Confirm Overwrite* `button_confirm_overwrite_confirmation`) sends `POST /api/technician-tasks/change {id, start_date:'DD/MM/YYYY HH:mm', end_date, tech_assigned_id:<staff id>, description, department_id | work_order_id+line_id}` then `POST /api/technician-tasks/move {id, department_id | line_id+work_order_id}`. Without `tech_assigned_id`/`description` the change 500s. Department create `POST /api/organization/department/create {name, enable_time_clock, display_on_schedule, department_id:null}`; delete `POST /api/organization/department/delete {id}`; line delete (screen) `POST /api/work-orders/lines/delete {line_id}` (refused while the line has clocked time). Entries list: `GET /api/technician-tasks/list?pagination[page]=N&pagination[rowsPerPage]=100` (staff filter ignored).
- **(SV-11402) Tech View pins + header drag:** `button_tech_view_pin_<id>` (icon `pin` → `pin-off` when pinned); **at most 3 pinned per user — with 3 pinned every other pin button is disabled**. Header drag = `tech_view_group_drag_handle_<id>` (name `tech_view_group_name_<id>` drags too); the app draws a blue drop line. Id from `button_tech_view_group_toggle_<id>` = `slice(30)` (the prefix is 30 chars). Prefs keys touched: `pinnedTechnicianIds`, `technicianOrder`, `collapsedGroups` — snapshot `GET /api/users/me/preferences/work-orders-list` and restore with `PUT` `{value:{...current, <keys>:snapshot}}` (the shared admin is used by other sessions at the same time; restore only your keys).
- **(SV-11394) Board View cards:** `display_option_board_view` (third icon, aria-label "Board View"; others `display_option_list` "List", `display_option_tech_view` "Tech View"); cards `board_card_<uuid>` inside `board_column_<id>`. **Don't `waitForSelector('[data-test-id^="board_card_"]')`** — the first match (`board_card_number` etc. in a hidden template) is not visible and it times out; poll for a `board_card_<uuid>` whose rect is on screen. Hover check = real `mouse.move` then `getComputedStyle(card).boxShadow`; cards carry Quasar `no-shadow` (`box-shadow:none !important`), which defeats the `.board-card:hover` shadow.

### Jira: re-open an Obsolete ticket and walk it to Done (proven 19 Oct 2026)
- `python3 build/testing-tools/jira_to_status.py SV-xxxx --label board-tech-view --to Done` adds an EXISTING label and walks the workflow.
- **Story Defect:** OBSOLETE → (Reopen) Open → Ready to Fix → In Progress → Code Review → Ready for QA → TESTING QA → QA Complete → Done.
- **Bug:** OBSOLETE offers only Blocked / Close → so OBSOLETE → Blocked → Ready to Fix → In Progress → Code Review → TESTING QA → QA Complete → Ready for Production → Done.
- Edit an already-posted QA comment and add new pictures in one go: `jira_post_qa.py KEY comment.txt <new files> --edit <commentId>` (it refuses without an "Updated on" note).

### Staging: a work order cannot be created with a lead from the API (19 Oct 2026)
- `POST /api/work-orders/create` silently ignores `tech_assigned_id`, `lead_technician_id`, `technician_id`, `techAssignedId` (201, no lead). A work order "created with its lead" comes only from a split or a Schedule slot.
- A fresh technician for an ordering test: `POST /api/iam/create` (snake_case) then `POST /api/staff/{staff_id}/change` with `clockable:true` (iam/create makes them clockable:false, so they do not get a Board column until Time Clock is on).

### Staging: make a work order WITH its lead set at creation (19 Oct 2026)
- **Schedule** → click an empty cell in a technician's row → menu `menu_schedule_assign_work_order` / `menu_schedule_create_event` / **`menu_schedule_new_work_order`** → dialog *New Work Order* (`select_customer_select`, `select_company_vehicle_select`, `checkbox_is_vehicle_here`, `button_save_work_order`). Save sends `POST /api/work-orders/create` with `assigned_staff_id` = that technician's staff id and the work order comes back with that technician as **lead**. A cell that already holds a shift opens the shift instead — click further along the row.
- TestRail: `add_case` always appends to the end of the section; there is no API to set the position, and a scripted drag on the section page sent no reorder request. Positioning is a manual drag.


## §AK-FF — FIREFOX CHECKS ON STAGING (proven 2026-10-19, SV-11466)
- Install once per container: `PLAYWRIGHT_BROWSERS_PATH=/tmp/pwff node /opt/node22/lib/node_modules/playwright/cli.js install firefox` (→ /tmp/pwff/firefox-1495, Firefox 142).
- Launch: `firefox.launch({executablePath:'/tmp/pwff/firefox-1495/firefox/firefox', headless:false, proxy:{server:'http://127.0.0.1:'+bridgePort}, firefoxUserPrefs:{'widget.gtk.overlay-scrollbars.enabled':false,'ui.useOverlayScrollbars':0}})`, context `{viewport:null, ignoreHTTPSErrors:true}`, run under `xvfb-run -a -s "-screen 0 1600x1200x24"`. Add the staging cookies on `.shopview.com`, open /login and click `button_quick_login_admin`.
- **A fixed `viewport` (or headless) makes Playwright Firefox hide every scrollbar** — computed `scrollbar-width: none` even on a plain div. With `viewport:null` headed, the real bar shows (12 px). Always test a plain `overflow:scroll` div first.
- Script: build/sv11466-11467-11422-2026-10-19/sv11466/s466ff.mjs.


## §AK-VIS — IS THE FOCUSED ITEM ACTUALLY VISIBLE? (proven 2026-10-19, SV-11422)
`document.activeElement` being the right row does NOT mean the user can see it. Sticky headings (Tech View `tech_view_sticky_group`) can sit on top of a row the app scrolled into view. After any focus move that scrolls, sample `document.elementFromPoint(x,y)` at the row's top, middle and bottom (y = rect.top+3 / middle / bottom-3; two x values) and require `row.contains(hit)` for every point. If a sticky element is hit, the focus ring is hidden: screenshot it and report the case. Script: `build/sv11466-11467-11422-2026-10-19/sv11422/z22p.mjs` (`probe()`).

**Addendum (19 Oct 2026): restore DENSITY too.** The x22/z22-derived scripts restore only `display`, `collapsedGroups` and `tab` in `/api/users/me/preferences/work-orders-list`. Any script that changes density must add `density` to that list, or the shared Admin user is left on the wrong density. Read the starting density from the row height if unsure (Compact 36, Regular 48, Comfortable 64 px).

### Staging Board/Tech View — Technician filter, locked cards, two-tab tests (proven 20 Oct 2026, v26.40.20-0509710)
- **Technician filter:** chip `filter_chip_lead_technician` (Tech + Board only). Menu: search `filter_search_lead_technician`, options `filter_option_lead_technician_unassigned` / `filter_option_lead_technician_<staffId>` (role=checkbox, read `aria-checked`, click to toggle), warning `filter_selection_over_max_lead_technician`, `filter_clear_selection_lead_technician`. State lives in the URL (`?lead_technician=<id>&lead_technician=unassigned`) and in prefs `filters.lead_technician`. Other chips: `filter_chip_assigned_to_me`, `filter_chip_vehicleHere` → `filter_option_vehicleHere_1` (Yes) / `_0` (No).
- **Server cross-check for a filter:** `GET /api/work-orders?pagination[rowsPerPage]=1000&pagination[page]=1&search=&showMyWorkOrders=0|1&filters[0][field]=tech_assigned_id&filters[0][value]=<staffId>&filters[1][field]=vehicleHere&filters[1][value]=1` → `data.work_orders[].techAssignedId/vehicleHere`.
- **Board data:** `GET /api/work-orders/board?...` → `data.groups[{key, technician:{staffId,firstName,lastName,active,eligibleInLocation,enrolledInLocation}, count, items[{number,techAssignedId,lineTechnicians[{staffId}],vehicleHere,status}]}]`. Deactivated technicians with work keep a group (`active:false`).
- **Tech View only draws groups near the screen:** to read every group heading, click `button_tech_view_collapse_all` until its aria-label says "Expand all". To reach a far-down group, step `.q-table__middle`.scrollTop by 600 until `tech_view_group_name_<id>` exists.
- **Line technician without changing the lead:** `PUT /api/work-orders/lines/{lineId}/technicians {staffIds:[...]}` → 200.
- **Locked-card menu by keyboard:** card (div `board_card_<id>` / tr `tech_view_row_<id>`) → Tab → `button_work_order_more_actions` → Enter → ArrowDown moves between `menu_item_reassign_lead_technician` / `menu_item_unassign_lead_technician` (both `aria-disabled=true`); the note is a `.q-tooltip`.
- **"Another tab" status change while page A stays open:** do it through the API in the same session (page A is not reloaded): `change-mileage` → `lines/change-story` → `lines/change-status complete` (the work order auto-completes) → `POST /api/invoices/create {work_order_id}`; for Paid, `customer-account/list-unpaid-transaction` + `create-customer-payment` (§T.5). Then drag in page A.
- **Seeding a fresh WO for a customer:** read `company_id`, `customer_id`, `vehicle_id` from `GET /api/work-orders/view/<an existing WO of that customer>`; `GET /api/vehicles?company_id=` is NOT filtered by company (returned another customer's vehicle). Lines: `create-from-canned-line` (lines/create still 400s).

## Production: test what a sent invoice/estimate EMAIL actually contains (proven 20 Oct 2026, SV-6915)
- **Inbox you can read:** with the QA lead's yes, send to `bilal.muzamil+<tag>@shopview.com` (plus-addressing is delivered) and read it through the **Gmail connector** (`search_threads` `from:reply@shopview.com "<WO number>"`, then `get_message FULL_CONTENT` for the HTML). Never email a real customer contact: make your own customer + contact.
- **Seed:** `POST /api/customers/create {name}` → company_id · `POST /api/contacts/create {company_id, first_name, last_name, email}` (email is accepted here) · `POST /api/vehicles/create {company_id, customer_id:<contact>, unit}` · `POST /api/work-orders/create {company_id, customer_id, vehicle_id, workplace_id, start_date, is_vehicle_here:true}` · `POST /api/work-orders/change-contact {work_order_id, vehicle_id, contact_id, update_vehicle:true}` · canned line (`create-from-canned-line`) — it can auto-add a vendor part request that blocks Complete ("All vendor parts must be received…"): `GET /api/work-orders/{id}/parts/list-requests-by-line` → `POST /api/work-orders/part/remove-request/{id}` · `lines/change-status {line_id, work_order_id, status:'complete'}` · `change-status {id, status:'complete'}` · `POST /api/invoices/create {work_order_id}` → 201.
- **Send dialog (Finance tab → envelope `button_send_email`):** title `Sending invoice` (or estimate before invoicing) · `checkbox_include_customer_attachments` · contacts list (ticked contacts with email) · `input_optional_emails` · `input_email_content` (the note) · `toggle_include_bcc` (BCC = signed-in user's email) · dialog `button_send_email` (two buttons share the id — the dialog one is the LAST). Request `POST /api/work-order/invoice/send-email` 201; toast `Successfully sent invoice to email.`
- **For Customer attachment:** Notes tab → `button_attach_files` (file chooser) creates a note (`POST /api/note/create` content `_files_` + `note/add-attachments`); tick `checkbox_attachment_for_customer_<id>` → `POST /api/note/update-attachment {id, forCustomer:true}`.
- **Gotcha:** the note is put into the email HTML unescaped — text like `<word>` disappears in the received email (SV-6915 comment 79140).
- **Charge Account (SV-12299, 9 Nov 2026):** a customer on a Net term (e.g. Net 30) gets payment method `Charge Account` pre-selected in the New Customer Payment dialog after Create Invoice; `button_charge_account` sends NO request (it closes the dialog; WO badge Invoiced, invoice stays pending on the account). Set the term on screen: Customers → customer → pencil (`edit_note` icon) → `select_customer_credit_term` → option by text "Net 30" (no option test id on prod) → `button_save_customer`. A partial `POST /api/customers/change` body returns 500 — use the dialog.
- **Which PDF the envelope sends:** browser fetches `POST /api/work-orders/invoices/estimate` (no invoice yet) or `GET /api/invoices/preview?invoice_id=…&type=pdf` (invoiced) and uploads it; save it from the response body (`r.body()` starts with `%PDF`) — `postDataBuffer()` on the multipart send returns null. Script: `build/sv12299-envelope-statement-2026-11-09/scripts/send.mjs`. The only statement email is the customer page Transactions "Send Email".
- **Schedule "Shift deleted." Undo (proven 2026-11-09, SV-12267):** the toast is NOT a `.q-notification`; find the button with `page.getByRole('button',{name:'Undo',exact:true})`. Undo sends `POST /api/schedule/shifts/restore {shifts:[…]}` — count `shifts` to see how many days it restores. Delete scope dialog test-ids: `button_delete_scope_{shift|following|series}`. A series over 56 days needs `acknowledgeLongSeries:true` on `POST /api/schedule/shifts` (409 otherwise). Read the board in windows of ~45 days; a 100-day `from/to` range came back empty. Mini calendar next month = the first button with text `chevron_right`. Scripts: `build/sv12267-schedule-undo-series-2026-11-09/scripts/` (undo.mjs, weekshot.mjs, reseries.mjs, prodseed.mjs).
- **Customer statements (proven 2026-11-09, SV-12299):** sent/downloaded from **Customers → customer → Invoices tab**: the three square icon buttons right of "Open only" (`aria-label` Download / Send Email / Print, no text). Send Email opens "Sending statement"; email subject "Statement for <customer>", file "<customer> Statement.pdf" (download uses the same name). PDF title "Customer Statement". The work-order Finance envelope attaches `invoice-for-order-<n>.pdf` PLUS every WO note file marked For Customer (original file name) when "Include 'For Customer' Attachments" is ticked — so a statement uploaded to the WO notes goes out with the invoice (SV-12299 80542). The tab is named **Invoices** on screen (component UnpaidTransactionsTable).
- **Deleting a Jira comment (2026-11-09):** the Atlassian connector can add/edit comments but has NO delete action, and we hold no Jira login. Ask the QA lead to delete it in Jira (comment → Delete), or get his Atlassian password + emailed code for a browser login.
- `api()` helper in qa-session needs `{method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(b)}` — a raw object body gives 400 "Could not decode request body."

### §AL-2 — ShopCoach: run every assistant + why the model can't be seen (proven 2026-10-21, SV-10673)
- Every ShopCoach feature is `POST /api/shopcoach/run-assistant {"assistant":"<name>","parameters":{...}}` (an empty body
  returns 400 naming `assistant`). Names + parameters: `app/src/api/shopcoach/ShopCoachModel.ts` — estimate / parts /
  analyze-line {workOrderId, lineId}; line-builder-v2 {vehicleId, content}; recommend-work {vehicleId};
  vehicle-history {vehicleId, techQuery?}; improve-story {workOrderId, lineId, content}; suggest-story {..., content?};
  summary {content}; estimate-new-line {workOrderId, lineName, lineDescription}. Answer text is in
  `data.responseData.text`, status in `data.responseMeta.messageCode` (`assistant.completed`).
- The model is set in the external ShopCoach service (`SHOPCOACH_API_BASE_URL`, ShopCoachClient.php) — no response,
  header or screen names it, so a "which model" ticket needs the developer to confirm; QA can only check behaviour.
- On screen: the line's grey "Add tech story for this line" opens the Tech Story window; its ShopCoach button reads
  SUGGEST STORY when the box is empty and IMPROVE STORY when it has text, and shows the result above "Save Story".
- Production repeats identical requests from a cache (~0.5 s), so timing is not a model signal.
- **ShopCoach admin access — WHAT TO ASK THE QA LEAD FOR (QA-lead instruction 2026-10-21, SV-10673).** The ShopCoach
  admin (e.g. `https://feature.shopcoach.shopview.com/admin/features/<feature>`; the per-feature page shows the model)
  is a SEPARATE app from staging/production/QA branches: it signs in only with "Sign in with Google" (@shopview.com),
  so the usual `.qa.shopview.com` cookies do NOT work and a Google sign-in can't be done from the container. Ask, in one
  message, for these **five cookies from that site** (DevTools → Application → Cookies → feature.shopcoach.shopview.com,
  copy each from the "Cookie Value" box): **`Pr8K50KaVcu0D7yep3y1BhnWPZi0CqshKVvw2BYT`** (the login, ~1100 size),
  **`remember_web_59ba36addc2b2f9401580f014c7f58ea4e30989d`** (~601), **`shopview-shopcoach-session`** (~368),
  **`XSRF-TOKEN`** (~352) and **`cf_clearance`** (~438). The session + XSRF + cf_clearance alone still bounce to /login
  — the `Pr8K50…` and `remember_web_…` cookies are what sign you in. Check each pasted value's length against the Size
  column (Size = name length + value length) to catch truncation. Keep them in `/tmp` only.
- **Reading the ShopCoach model (once signed in):** `GET https://feature.shopcoach.shopview.com/admin/assistant/<name>/config`
  → `{provider, model, temperature, systemMessage}`; `GET /api/audit-logs?type=assistant&name=<name>&limit=50&page=1` → each
  run's `operations[]` (the AI step has `input.provider` + `input.model`), with organization/workplace from the token, so a
  run can be tied to the QA branch's data. On screen: `/admin/features/<name>/history` → click a run → "LLM Call" shows
  Provider, Model, System Message and Response. The systemMessage is also where "always add X" wording lives (e.g. Improve
  Story ends every story with "Job complete.") — read it before calling an output an invented fact.

### §AL.2 Staff name split (SV-11577, 2026-10-21)
- `GET /api/technicians` names a person by the **staff record**; `GET /api/staff` list by the **login account**. Where they
  differ (staging: Debra Garcia / Lindsay Perez, staff 069b545f…) one person can show under two names.
- The split **cannot be created from screens**: Edit Profile (`POST /api/iam/change-name {first_name,last_name}`) and the
  staff edit (`POST /api/staff/{id}/change`) both change BOTH names.
- ⚠️ `POST /api/staff/{id}/change` **resets fields you don't send** — omitting `clockable` turned it off
  (`clockableChanged:true`). Echo the LIST record's `clockable, billable, salary_type, salary, is_sales_rep` too; the
  `/view` record lacks them.

### §AL.3 Work Orders view preferences (SV-11499, 2026-10-21)
- Saved per user at `GET/PUT/PATCH /api/users/me/preferences/work-orders-list` → `{value:{tab,filters,columns{},sortBy,descending,display,density,techViewColumns{},boardFields{}}}`.
  Snapshot `data.value` and `PUT {value:<snapshot>}` to restore (read back equal).
- Column buttons: List `button_column_selection`, Tech View `button_tech_view_column_selection`, density `button_density`.
- Two-window test: open Work Orders in tab A first, change a column in tab B, then make an edit in A, then read a fresh tab C.

### §AL.4 Page wider than the screen — finding the real cause (SV-11636 follow-ups, 2026-10-22)
- Measure `documentElement.scrollWidth` vs `clientWidth`. Then **hide each suspect on its own** and re-read the width; a bisection
  that hides a parent container proves only that something inside it is the cause.
- Overflowing **text** is a text node: an element-rect scan misses it. Scan leaf text with `Range.selectNodeContents(el)` +
  `getBoundingClientRect().right`.
- Check the **data** before comparing builds: on staging the phone Work Orders page is 810 px wide because of the ZZBREAK test customer
  ("…Superlongunbrokencustomername…" with no spaces); hiding those names brings it back to 390/768. The mobile filter chip row is NOT the
  cause (hiding it leaves 810). Production has no such customer, so production at the same width is not a fair comparison.
- To show it on screen: `page.mouse.wheel(500,0)` over the list = a sideways swipe; `window.scrollX` reads 420 at 390 px.
- Header at tablet width: at 1024 px the profile button `profile_menu_button` sits at x 1021–1061 (cut off, still clickable on the 3 px
  sliver); from 1100 px it fits. Filed as SV-11661. A screenshot of something cut by the window edge: pad it with a striped strip.

### §AL.5 Pointer (cursor) checks — Board View / Tech View (SV-11588, 2026-10-22)
- Read every element whose `cursor` differs from its parent (that is where it is set); key by data-test-id with ids stripped; compare
  production vs branch both ways. Scripts: `build/sv11588-outlined-hand-cursor-2026-10-22/scripts/` (c588 all pages, q588 header internals).
- Hover points: `elementFromPoint` on a grid inside each card/header/row, read `getComputedStyle(t).cursor`.
- Drag: `mouse.down` → 8 `mouse.move` steps → read the cursor under the pointer each step → move back to the start → `mouse.up`
  (no move request is sent).
- Custom cursor value = `url("data:image/svg+xml,…") 16 16, grab`: URL-decode the SVG, check size / fill / stroke, render it with
  Playwright (`omitBackground`) to measure pixels.
- Screenshots never include the pointer: composite the page's own cursor image at the mouse position (hotspot 16,16) and label the
  picture "comparison only".
- Board View hover over a card is `pointer` (not a hand) on both production and the branch; the grab hand lives on column headers,
  Tech View row grips and Tech View technician headers.
- Tech View technician headers only appear after collapsing Unassigned (`button_tech_view_group_toggle_unassigned`) — that saves
  `collapsedGroups` in the user's work-orders preferences: restore it on production.

## AU. Parts Catalog, manufacturers, inventory import and a SECOND ORGANIZATION on a QA branch (SV-11669, 2026-10-27, proven)
- **Catalog:** Parts > Catalog = `/parts/parts-catalogue`; new part `button_new_catalog_part` -> *New Catalog Part* (`input_catalogue_part_name`, `input_catalogue_part_number`, `select_catalogue_part_category`, `select_catalogue_part_measurement`, **`select_catalogue_part_manufacturer` = the INPUT itself (type into it directly)**, `button_confirm_dialog` Save) -> `POST /api/parts-catalogue/add-catalogue-part {..., manufacturer_id:<id OR the typed text>}`. A part's page is **`/parts-catalogue/<id>`** (NOT under /parts); Edit = `button_edit_catalogue_part` -> same dialog -> `change-catalogue-part`. Manufacturer list `GET /api/parts-catalogue/manufacturers` -> `{data:[{value,label}]}` (label can be null = a blank manufacturer). A brand-new typed name is never offered as a list entry ("No results"); Tab/click-away keeps it.
- **Manufacturer filter:** `filter_chip_manufacturer` -> options `filter_option_manufacturer_<id>`, `filter_select_all_manufacturer`. **The list scrolls in an inner box** (scrollIntoView moves the wrong element): find the option's nearest ancestor with `overflow-y:auto|scroll` and set its `scrollTop`; judge visibility against that box. The filter choice is saved per user - click "All manufacturers" to reset it after a check.
- **Inventory import:** `/administration/inventory-import` -> set the file on `input[type=file]` -> `button_submit_file` (preview) -> button "Import Inventory" -> `POST /api/data-import/import-inventory` (multipart `inventory`) 201 `{warnings:[]}`. Capture the sent file in-page (wrap fetch/XHR) to prove padding survived. Inventory rows: `GET /api/inventory/parts?search=<pn>`; bins `GET /api/inventory/bin-locations`; vendors `GET /api/parts-catalogue/vendors`.
- **Second organization on a QA branch:** `/register` ("Register your organization here") -> `POST /api/register {adminEmail, companyName, adminFirstName, adminLastName, workOrderStartNumber}` (an existing email -> 400 "User already exists"). Use a plus-address of the QA lead's inbox (`bilal.muzamil+<tag>@shopview.com`), read the "...has invited you to join them" email with the Gmail connector, take the **Accept Invitation** href (keep it in /tmp), open it -> "Set credentials" (`input_password`, `input_repeat_password`, `button_login`). Afterwards sign in through the normal form (`login_email_input`, `login_password_input`, `login_submit_button`) - cookies alone give API access but the screen stays on /login. A new org has **no location and an empty Country list** in New Location, so create one by API: `POST /api/workplaces/create {name, shop_id, address_1, city, state_or_province:'AB', postal_code, telephone, timezone:'America/Edmonton', country_code:'CA'}` 201.
- **Open API page** (`settings .../open-api`) is gated by the org feature `openapi`; not on by default on QA branches and no feature-flag screen exists in these builds.
- **Jira search (2026-10-27):** `GET /rest/api/2/search` returns no results on this site now — use `GET /rest/api/3/search/jql?jql=...&fields=...&maxResults=...` (cookie auth works the same).

## AV. Retesting a FAILED / PARTIALLY PASSED ticket quickly (proven 2026-10-28, SV-11631)

1. Re-read the ticket live (status, newest comments) and the branch build marker. A moved marker = re-check layers 1–3 only (Rule 60).
2. Open the ticket's findings folder: the saved scripts ARE the test. Re-run them **one after another** (they share one bridge
   dir; starting them in parallel makes each start its own bridge and they crash).
3. Diff the new output against the saved `data/*.json` (SV-11631 `scripts/diff_meas.py`: match rows by a key such as part
   number, never by position — row order changes between builds).
4. Write new scripts only for what is new or changed; make saved row-finders skip a missing row.
5. Wait on process exit (`until ! pgrep …`), never on an expected line of output.
6. Before calling a changed behaviour a regression, read the deployed code for both environments (SV-11631 `scripts/bundle.mjs`:
   loads the page, fetches its own JS chunks, prints the code around a test id) — that settled the Return button in one step.
7. Post a NEW comment (Rule 112) with before/after pictures of what got fixed and the steps for what still fails.

### Part fee / discount on a part line — add and remove on screen (proven 2026-10-28, SV-11631)
- Add: Parts tab row `button_part_request_menu_<id>` → `menu_item_add_part_adjustment_<partId>` "Add Part Fee / Discount" → dialog
  `input_adjustment_name`, `select_adjustment_type` (Fee / Discount), `select_adjustment_calc_type` (default "% Of Parts Total"),
  `input_adjustment_percent`, preview `adjustment_preview` → `button_add_adjustment` ("Add Fee") → toast "Fee added". Sends
  `POST /api/work-orders/adjustments/add {kind, calculationType:"pct_parts", scope:"part_line", targetId:<partId>, ...}`. Needs no
  QuickBooks item when QuickBooks is off for the organisation (with QuickBooks on but no fee item mapped it is refused).
- Remove: scroll to the Fees & Discounts column, click the fee (`cell_part_adjustments_<partId>`) → "Fees & Discounts" window →
  bin `button_remove_part_adjustment_<adjId>` → `button_confirm_remove_adjustment` "Remove" (one confirmation only).

### Annotating a screenshot that has no saved element geometry (proven 2026-10-28, SV-10928)
When the capture script didn't record `getBoundingClientRect()`, place boxes from the pixels instead of guessing:
- text: `tesseract shot.png - --psm 11 tsv` gives each word's left/top/width/height (1× CSS px for a dpr:1 capture) — `build/sv10928-raw-ids-2026-10-28/scripts/ocrfind.py`. OCR can split or mis-read a long ID (`78ee…` read as `7Bee…`), so match on a middle fragment and widen the box by hand if the value is truncated with "…".
- ShopView's red warning pop-up: mask `r>170, g<60, b<70`, take rows with >150 red pixels, split into runs, the first run is the top pop-up (`build_exhibits.py` `red_box`).
- Check the screenshot actually holds the pop-up before relying on it — a capture taken after the toast faded has none (the tax two-tab shots).

### §V.0 addendum (2026-10-28) — Jira images through the Atlassian MCP when no Jira cookies are held
Proven on SV-11869 (comments 79700/79701). `executeWrite name=uploadAttachmentToJiraIssue {issueIdOrKey, filePath}` returns a curl
`uploadCommand` with a short-lived media token (~20 min) for collection `upload-user-collection-<n>`. That **same token uploads more
files** into the same collection — change only `name=` and `--data-binary @path`; each response gives `data.id`. Then post with
`addOrEditJiraIssueComment contentFormat:"html"` and place each image where it belongs:
`<figure data-type="media-single" data-layout="center" data-width="60" data-width-type="percentage"><div data-type="media" data-media-type="file" data-id="<id>" data-collection="<collection>" data-alt="<file>.png"></div></figure>`
(always pair `data-width` with `data-width-type="percentage"`, or the image renders tiny). Do NOT also run phase 2 — the inline embed attaches the file.
Panels: `<div data-type="panel-success|warning|error">`. Read back with `listJiraIssueComments` (the stored body drops `data-collection` — expected).
Never commit the token.
**Download a ticket's existing picture without Jira cookies (proven 2026-11-12, SV-12547):** `executeRead name=downloadJiraIssueAttachment {attachmentId, outputPath}` (attachment ids from `getJiraIssue fields:["attachment"]`) returns a short-lived `downloadCommand` (curl to api.media.atlassian.com) — run it at once. Use it to take the reporter's "before" picture for a before/after exhibit.
**`{{label}}` in an HTML body is shown literally** (it is wiki markup) — for on-screen labels use `<strong>` or `<code>` (SV-12405 comment 80719, 2026-11-10). **Mentions in an HTML body (proven 2026-11-10, SV-12520):** `<span data-type="mention" data-user-id="<AAID>">@Name</span>` (Milos `712020:1f21c3b6-c183-4d46-9561-7b79f0e197ab`, Chris `712020:aa00b8d6-a71f-4259-8919-82a304227c20`). A read-back shows them as `<custom data-type="mention" data-id="id-0">` (anonymised) — so NEVER round-trip an HTML body that holds mentions; regenerate it from the script with the real ids. createJiraIssue/editJiraIssue accept markdown or html only (no ADF). Create the ticket first with a short html body, upload, then editJiraIssue with the full body + figures.

## AW. IMPORTED INVOICES — where they are after an Invoices import (proven 2026-10-28, SV-11870; first known 2026-08-28 SV-8504, 2026-10-21 SV-9818)
- **Imported invoices are NOT ordinary work orders.** They do not appear in the top-bar search, the normal status tabs,
  or the customer's Work Orders count. **Find them here:** **Work Orders → `All` tab → `Status` filter → tick `Imported`**
  (URL `/workorders?status=imported`, data from `/api/work-orders-imported`). With Imported selected the other filters
  grey out ("Not available while Imported is selected.") and the list shows Invoice Number, Customer, Invoiced Date.
- **One imported invoice opens at `/imported-work-orders/{id}`** (not `/workorders/{id}`).
- **Import itself:** Settings → Imports → Invoices (`/administration/invoices-import`) → `Select CSV File` → `Import
  Invoices` → `POST /api/imports/work-order-historical`; a success answers `{"duplicatedInvoices":[]}` and the rows land
  in the Imported list straight away (no background queue). Script: `build/sv11869-11870-staging-2026-10-28/scripts/imp.mjs`;
  list check: `.../scripts/imported.mjs`.
- **Production rejects the NEW template headers** ("Invalid file headers provided!") until the What/Why rename ships —
  use the old headers (`*Line Title - What are you doing`, `Line Description - Why are you doing it`) there.
- **A leftover "Status: Imported" filter persists per user** (SV-11576) — clear it with "Clear all filters" before other list work.
- **In BOARD view the `Imported` box in the Status filter is DISABLED** (proven 2026-11-10, SV-12520, production). Click the list-view button first (`data-test-id="display_option_list"`, three lines with dots, right of the filters), then Status → Imported. Put the view back with `display_option_board_view` on a shared account.
- **Imported invoice PDF:** `GET /api/imported-work-orders/{id}/pdf` (the Download button on the invoice). Labor/Sublet quantities are stored in minutes (`timeEstimate`), screen shows hours, PDF prints minutes — SV-12520.

## AX. PAYMENTS SPLIT OVER SEVERAL INVOICES — what to read, and production session limits (proven 2026-10-29, SV-11744 / SV-11960)

> Two sections used the name §AX. The other one is now **§AX-2** (Locations: what can and cannot cross a location (proven 2 Nov 2026, SV-10579, branch v26.4). An older note saying "§AX" may mean either.
- **Read each invoice itself:** work order → `/workorders/{woId}/finance` shows the invoice with a **Payments** section
  (`Oct 29, 2026 - Cash $85.95`, `(Credit) … - CM-4405 $29.95`, `(Deposit) … - CASH $182.00`) and **Balance**. Read it while
  the payment stands and after a reversal. **Payment lines + Balance must equal Total** — `scripts/invview.mjs` in
  `build/sv11744-reversal-credit-share-2026-10-28/` prints `SUM CHECK` per invoice.
- **Known printing bug (SV-11960, Open):** a leftover deposit (not tied to a work order) split by one payment prints its
  FULL amount on every invoice it touched. Expect it until fixed.
- **Make a leftover deposit:** open WO → `POST /api/deposits {work_order_id, amount, payment_method:'CASH', deposit_date}`
  bigger than the WO total → invoice the WO → the rest becomes `DEP2-nnnn` (type deposit, unapplied). New Payment then
  offers it automatically as a row "Deposit DEP2-nnnn … Fully consumed -$x"; the dialog's Payment amount becomes the cash part.
- **New Payment dialog:** `input_payment_amount` is the FIRST INVOICE ROW's amount field, not the cash box. For cash + credit,
  leave the rows alone and let the dialog compute the cash.
- **Production allows ONE session per login.** A second sign-in with the same user expires the first (`session_expired`).
  For parallel work use the second admin login `bilal.muzamil+serviceadvisornoreports@shopview.com` (password in
  `/tmp/sv-prod-pw2.txt`, never committed); `qa-session.mjs` `open({user, pw})`.

## §AX-2 Locations: what can and cannot cross a location (proven 2 Nov 2026, SV-10579, branch v26.43.5-e516d33)
- **Screen location vs API location are separate.** Pick it on screen: `profile_menu_button` → `select_location` → option whose
  last text line contains the name (e.g. "Staging Lethbridge - 4310"). `POST /api/iam/change-location` moves only the server session.
- **Work order view, order detail and the list are location-scoped** (`work-orders/view/{id}` / `inventory/orders/{id}` → 400
  "not found" from another location). Use that 200/400 to tell which location a record belongs to (production order detail has no
  `workplace_id` field).
- **Move a requested part to another line/work order (screen):** Lines tab → the part's ⋮ `button_requested_part_context_menu_<prId>_line_<lineId>`
  → `menu_item_move_requested_part` → dialog "Move part to line:" (`select_work_order_select`, `select_move_part_target_line`,
  `button_move_part_action` "Move To Line"). **The target list offers only work orders at the current location.**
- **Line technicians** (board field) = the line's assigned list: `GET /api/work-orders/{id}/line-technicians` (source, derivedFromLeadTech,
  hasLoggedLabor); set with `PUT /api/work-orders/lines/{lineId}/technicians {staffIds}`; lead technician
  `POST /api/work-orders/change-lead-technician {work_order_id, tech_assigned_id}`. A clock-in adds the technician; a timesheet
  entry never does; a technician with logged labor cannot be removed.
- **Cannot be made cross-location (every route refused or kept the location):** clock-in on another location's line ("Cannot clock in
  to selected line", task made at either location) · clock-out or record edit (`technician-tasks/change`) from another location ·
  `part-sales/move` ("Part request not found.") · `part-request/move-to-line` (500) · `work-orders/split` from another location ·
  `work-orders/change-required-data {workplace_id}` (201 but the work order keeps its location) · `inventory/orders/create` naming
  another location's work order (unlinked order).
- **Can be made cross-location:** a timesheet entry — `POST /api/technician-tasks/create {start_date:'DD/MM/YYYY HH:mm', end_date,
  tech_assigned_id, work_order_id, line_id, resolve_overlaps:true}` made at location B for a location-A work order (record workplace = B;
  no end date = open = "Clocked In"). Admin only (technician 403). Times are in the location's time zone; list dates are UTC.
- Time entries cannot be deleted; move one with `technician-tasks/move {id, line_id, work_order_id}`.

## §AY Phone checks: use a named device preset, and say which gesture (2026-11-03, SV-11904)

> Two sections used the name §AY. The other one is now **§AY-2** (AGING REPORTS - as-of date, timezone and day boundary (proven 2026-11-14, SV-12545, stagin). An older note saying "§AY" may mean either.
- `qa-session.mjs` `open({..., device:'iPhone 12 Pro'})` (or 'Pixel 7', 'iPhone SE', 'iPhone 14 Pro Max') applies Playwright's
  preset = viewport, pixel ratio, touch, isMobile AND the phone userAgent — the same set-up a developer gets from a Chrome DevTools
  device preset. `touch:true` alone keeps the desktop userAgent: say so if it is used.
- Gestures through CDP so the duration is exact: `cdp=await page.context().newCDPSession(page)`;
  quick tap = `Input.dispatchTouchEvent {type:'touchStart',touchPoints:[{x,y}]}`, wait ~80 ms, `{type:'touchEnd',touchPoints:[]}`;
  press-and-hold = same with ~800 ms between. Script: `build/sv11904-part-sale-fee-name-hover-2026-11-03/scripts/devtap.mjs`.
- **Evidence folders (2026-11-03, SV-11904):** write each run's output into a folder named after the build it ran on
  (e.g. `ev/dev-<build>/`, or set `OUT=` — `devtap.mjs`, `meas.mjs`, `viewer.mjs` take it), and record the **positions
  and text** of what you check (tooltip box, dialog box, values, timings), not only pass/fail. A later before/after
  picture needs the old positions; without them they must be measured back out of the pixels.
- **After a fix lands:** re-run the whole earlier checklist on the new build (all set-ups × gestures plus every row of
  the passed comment) before a green PASSED.


## §AZ Invoices: $0 invoice, delete a payment, reverse an invoice (proven 3 Nov 2026, SV-11986 sv11986 + production)
- **Reverse an invoice (screen):** WO → Finance tab → `button_wo_invoice_menu` (⋮ beside the settings cog) → `menu_item_reverse`
  ("Reverse"; also `menu_item_issue_credit`). If paid: dialog "This invoice has been paid, please delete payment before reversing."
  (`button_close_invoice_warning`). Otherwise: "This action will re-open and undo the invoice." → `button_confirm_reverse_invoice`
  → `POST /api/invoices/reverse-invoice` 200 → WO back to Complete, `invoice_id` empty.
- **Delete a payment (screen):** Customer → Payments tab → row bin `button_remove_payment_<paymentId>` → dialog "This action will
  reverse the payment for all invoices associated with it. The payment record is preserved for audit history." → Reverse
  (`button_confirm_dialog`) → `POST /api/customer-account/reverse-customer-payment` 201. Row disappears from the list.
- **Read payments:** `GET /api/customer-payment/list?accountId=<customer_account_id>&pagination[rowsPerPage]=1000…` →
  `collection[].payment_statements[].work_order_id` ties a payment to a WO. `customer_account_id` comes back from `invoices/create`.
- **Make a $0 invoice:** a WO needs ≥1 completed line ("A work order must have at least one completed line…"). Use a 0-hour no-parts
  canned line (branch "HD Misc Buffer" 68d59b05…), or New Line dialog with Labor Rate "General Labor" + 0 h, or Labor Rate
  "Fixed Line Total" with `input_fixed_line_total` 0.00. Labor type is required in the dialog. A $0 invoice is created already Paid
  with a $0.00 "Payment for invoice .." row. Watch for customer default fees (production ZZAUTOTEST Aabridge Freight adds $50) —
  remove with `adjustments/remove` first.
- **COD customers:** Finance → Create Invoice opens "New Customer Payment" (`button_make_payment`, `button_close_payment_dialog`);
  closing it leaves NO invoice. Pay on screen: `button_new_payment` → `select_payment_method` → Make Payment.
- **A discount needs a mapped QuickBooks discount item** ("Connect a QuickBooks item for discounts before adding a discount.");
  per-ticket branches have no QuickBooks company, so a 100%-discount $0 invoice cannot be built there (see the three-signal check above).

## §BA Production checks of released tickets — navigation facts (proven 3 Nov 2026, prod v26.45.0-8e138e1)
- **Send to Portal** (`button_send_to_portal`, icon how_to_reg) shows on the WO **Lines** tab, part sale **Finance** tab, ONLY when the customer has a
  contact with **Customer Portal Access** (Customer → Contacts → `button_edit_contact_<id>` → `input_email` + `input_checkbox_has_portal_access` → Save).
  Dialog "Request Customer Approval" → `button_confirm_dialog` "Send To Portal". API: `POST /api/work-orders/approvals/check-approval-request-exists`,
  `.../create-approval-request`. A WO created by API has NO contact (Finance tab bounces to Lines); assign with `work-orders/change-contact`
  (`vehicle_id` = `work_order.vehicle.id`, not `vehicle_id`).
- **Error toasts fade in ~3 s** — read them with a MutationObserver armed before the click, not by reading `.q-notification` afterwards.
- **Part sale Return Core**: `button_return_core_<id>` appears on the "Core for …" row only after the part is **Picked** (row button "Pick").
  Dialog `button_confirm_dialog` "Return Core" → `POST /api/part-sales/{id}/cores/{coreId}/return`; a stale second confirm → 409.
- **Edit Line** opens from the line's `line_title` cell (not `line_labor_name_*`); the WO kebab has Audit Log (`menu_item_audit_log`).
- **Invoices import** on production: `/administration/invoices-import`, `button_download_template` triggers a real download (`invoices_template.csv`).
- Roles page route is `/administration/roles-permissions`.
- **Add Deposit payment method (proven 4 Nov 2026, staging v26.45.0-f417d48):** open `select_create_deposit_payment_method`, then click
  `[data-test-id="option_create_deposit_payment_method_<CODE>"]` (CASH, EFT, VISA, CHECK, DEBIT_CARD …). Matching the option by its text fails:
  each item's text starts with a hidden "check" icon word ("check Cash").
- **A staging location's time zone can be changed under you** (DVI Test was Toronto in SV-12161, Pacific/Fiji on 4 Nov). Read
  `/api/workplaces` before a time-zone test and restore the snapshot after (`prodloc.mjs` with ENV=staging, LOCID).

## §BB Work-order part requests + Clocked In counter (proven 4 Nov 2026, SV-12039 / SV-12112)
**Request part dialog:** right-click the line title `[data-test-id="line_title"]` -> `menu-item_request_part_<lineId>` (the line kebab is a different menu).
Part box `select_part`; options `select_option_workorder_part_<invId>-inventory_part` / `-catalogue_part`; bin qty `input_bin_quantity_<binId>`;
source `select_workorder_part_source`; Save & Close `button_workorder_part_save`. Inline row on the Parts tab: `button_add_part` ->
`select_inline_part_number`, `input_inline_part_quantity`, `button_save_inline_part`. Pick: `button_part_request_action`
(-> POST /api/work-orders/part/perform-request-status-action). Search: /api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts?search=.
**Line-break gotcha (SV-12039):** a part number holding a hidden line break used to "detach" into a Vendor new part when focus left Part Number;
the fix strips \r\n before comparing. To reproduce, seed the part number with a line break by API (the parts screen box is one-line).
**Seed parts:** catalog POST /api/parts-catalogue/add-catalogue-part {name,part_number,size,category,measurement,manufacturer_id,tags,category_id};
inventory POST /api/inventory/parts/create {catalog_part_id,category_id,quantity,cost,purchase_price,sell_price,tags,workplace_id,min,max,bins:[{id,quantity,isDefault}]}.
Line from canned line: POST /api/work-orders/{id}/lines/create-from-canned-line {canned_line_id,status:'authorized'}.
**Clocked In column (SV-12112):** list sorts by pagination[sortBy]=clockedInTechnicians; row fields clockedInTechnicians (names) + clockedInTechniciansCount.
Count recomputes ONLY on line check-in/out: POST /api/work-orders/tasks/create {staff_id?,line_id,work_order_id} -> POST /api/technician-tasks/check-in
{task_id,line_id,work_order_id,refresh_lines:true}; check-out POST /api/technician-tasks/check-out {task_id:<record id>,tech_story,complete_line:false,work_order_id}.
Hand-added open entry: Reports > Timesheet Activities (/reports/punch-clock-activities) > `button_new_timesheet` -> `select_timesheet_staff`,
`select_timesheet_work_order`, `select_timesheet_line`, `input_timesheet_start_date` ("Nov 4, 2026 07:45 AM"), `button_save_timesheet` (API: POST /api/technician-tasks/create
{start_date:'DD/MM/YYYY HH:mm',tech_assigned_id,work_order_id,line_id,resolve_overlaps:true}) — does NOT refresh the counter. Records:
/api/technician-tasks/list?filters[0][field]=work_order&filters[0][value]=<id>. List view controls: `tab_all`, `page_search_toggle`, `display_option_list`,
`filter_chip_assigned_to_me`; saved view = GET/PATCH /api/users/me/preferences/work-orders-list (restore on production).
**REPEATED MISTAKE:** a new WO is created at the SESSION's location — POST /api/iam/change-location to the intended location before work-orders/create.

## §BC Spell check, PO receive, Schedule drop dialog (proven 5 Nov 2026, SV-12003 / SV-11006 / SV-12048)
- **Spell check renders ONLY in a headed browser.** Run the script under `xvfb-run -a` with `HEADED=1` (qa-session.mjs `open({headed:true})`); Chrome downloads its dictionary itself. Check three states per box (typing / click the dialog title / click back in) and count red pixels (r>190,g<90,b<90) with `build/sv12003-spell-check-2026-11-05/scripts/redcount.py` (run with `python3.12` — the system python3 PIL is broken). Run one xvfb browser at a time; `pkill -f` on a node script also kills a parallel run.
- Spell-check box ids: Tech Story `input_tech_story`; Edit Customer `input_customer_notes` (customer page edit icon = `button_base`, the lines-with-pencil icon right of the name); Edit Asset `input_notes` (asset page `button_edit_vehicle`); WO left column links `link_customer_card_name`, `vehicle_card_title_link`. The customer on a seeded WO is NOT the parts vendor — read the name off the screen.
- **PO receive (SV-11006):** Parts > Purchase Orders row `button_receive` → `/order/{po}?receive=1`; fields `input_cost_<item>`, `input_qty_<item>`, `input_invoice_<po>`, `button_receive_po_<po>`; back `button_back_to_purchase_orders` with leave prompt `button_cancel_leave_receive` / `button_confirm_leave_receive`. Bulk: `button_receive_selected` → `/bulk-receive?ids=`, expand `button_toggle_expand_<vendorId>`, `button_receive_all`. WO modal: right-click line title → `menu-item_receive_parts_<line>`. "Received later" needs permission `woReceivedLater` (absent on the sv11006 template).
- **Schedule drop dialog (SV-12048):** `tab_drop_whole_order`, `tab_drop_choose_lines`, `button_drop_confirm`, `button_drop_cancel`, `text_drop_plan_summary`; board read `GET /api/schedule/board?from=…Z&to=…Z` (shift `coverage` whole_work_order / chosen_lines + `lines[]`).
- **(SV-11006, 5 Nov 2026) Lines-tab bulk bar after ticking a line:** `button_bulk_complete_lines`, `button_bulk_receive` ("Receive (N)"), `button_bulk_more` → "Split work order" (click the item twice). The old `button_line_bulk_action` id is gone.
- **Split keeps a part on the ORIGINAL PO only after a partial receive:** a plain line split moves the part onto its own new PO under the new work order. Receive 1 of 2 first (set `input_qty_<item>` to 1), then split the line → the outstanding part stays on the original PO while its line sits on the new work order.
- **A work order completes itself when its last line is completed** (`change-status complete` on the WO then returns 400 "Complete work order cannot change its status again") — go straight to `POST /api/invoices/create {work_order_id}`.
- **Pay on screen:** WO Finance tab → `New Payment` → `select_payment_method` (pick the option by its index in the list; a text-filter locator misses it) → `button_make_payment` → WO badge reads Paid.

## §BD — Powertools QA test plans (proven 2026-11-05)
- A ticket's plan link is in Jira field **QA Test Plan = `customfield_10419`** (e.g. `https://powertools.shopview.com/qa/test-plans/<uuid>`); QA Branch = `customfield_10318`, QA Assignee = `customfield_10385`.
- Read it WITHOUT Google sign-in: `curl -H "Authorization: Bearer $(cat /tmp/powertools/key)" https://powertools.shopview.com/api/v1/test-plans/<uuid>` → `{data:{title, markdown, progress, jira_issue:{issue_key}}}`. The key lives in /tmp only (user-supplied, never commit). Helper `/tmp/powertools/pt.sh <uuid>` (recreate: curl + print keys).
- QA-lead rule 2026-11-05: read the Powertools page for every ticket that has one, before testing.
- ShopView line menu = RIGHT-CLICK the line title (`line_title`): Decline (`menu-item_decline`), Authorization required, Delete line (→ dialog `button_confirm_dialog` "Delete"), Edit labor ("Max 5 selections"). Bulk: tick `line_checkbox_<id>` (force click) → `button_bulk_approve` "Approve (N)" → POST /api/work-orders/{wo}/lines/bulk-status.
- Schedule cell menu ids: `menu_schedule_assign_work_order`, `menu_schedule_create_event`, `menu_schedule_new_work_order` (dialog: `select_customer_select`, `select_company_vehicle_select`, `button_save_work_order`).
- **Jira comment via Atlassian MCP `addOrEditJiraIssueComment`: the text parameter is `commentBody` (NOT `body`).** Sending `body` + `inlineFileId` silently posts a comment holding ONLY the images (the text is ignored, no error). Embed `<figure data-type="media-single">…data-id=<fileId>…</figure>` inside `commentBody` and do NOT also pass `inlineFileId` (it rejects ids already in the body). Read the comment back after every post (2026-11-05, SV-12048 80261/80262, fixed in place).
- **A sleeping QA branch back end (quick-login → 302 to `sleep.qa.shopview.com/api/quick-login?api=svNNNN`, curl -L → 403 AccessDenied XML): WAKE IT YOURSELF.** `curl -X POST https://fz4hhptxi8.execute-api.ca-central-1.amazonaws.com/default/toggleQaEnv -H 'content-type: application/json' -d '{"action":"wake","env":"svNNNN"}'` → "svNNNN is waking up." Then poll `https://svNNNNapi.qa.shopview.com/` (302 → 503 while starting → 200 in ~1.5 min). This is exactly what the sleep page's "Wake Up" button sends (`https://sleep.qa.shopview.com/?api=svNNNN`). Proven 2026-11-05 on sv11116 + sv12003.
- **Customer credits & Sales Tax report (proven 2026-11-05, SV-11116):** report `GET /api/reporting/sales-tax-report?...&dateRange=this_month&search=` lists **Paid / Partially Paid only** (filter `filter_chip_statuses` → `filter_option_statuses_paid|partially_paid`); screen `/reports/sales-tax/invoices`, `export_sales_tax_report` downloads CSV directly, `button_see_all_tax_rates` → `/reports/sales-tax/all-tax-rates`; row ids `text_sales_tax_row_tax_<rowId>`, `icon_sales_tax_row_credit_info_<rowId>`, `link_sales_tax_invoice_<woId>` (opens `/workorders/{id}/finance` in a NEW TAB). Customer > Invoices tab: **"Open only" toggle hides paid invoices**; Issue Credit with no row ticked = plain-amount credit (`input_credit_memo_amount`; pick `radio_credit_memo_outcome_hold` — button reads "Issue Refund" until you do); with a row ticked untick `checkbox_credit_memo_type_parts` (focus + Space) for a goodwill credit; refund needs `select_credit_memo_payment_method`. Apply a credit: tick invoice + credit rows → `button_new_payment` → set `input_payment_amount` (one per invoice row, in table order) so "Payment amount" is $0.00 → `button_make_payment` (needs `select_payment_method` when cash > 0). Cash Out = `button_cash_out_credit_<id>`; Void = `button_delete_credit_<id>` → "Reverse Credit" → `button_confirm_remove_credit`. Reverse a payment: Payments tab `button_remove_payment_*` → Reverse. Customer default tax: Edit Customer (`button_base`) → `select_tax` → `button_save_customer`. Deposits only before completion (`POST /api/deposits`). Tax profiles: `POST /api/taxes {name,isEnabledLabor,isEnabledParts,isEnabledShopSupplies,rates:[{name,percentage}]}`.

### New Inventory Part needs a catalog part that has no inventory yet (proven 2026-11-05, SV-12182)
- The **Catalog Part** picker in Parts > Inventory > New Inventory Part shows a ✓ icon on options (its innerText starts "check"); that icon does NOT mean "already in inventory". Saving a part that already has inventory at this location returns 400 "An inventory part with this part number already exists at this workplace."
- When every option is taken, make a fresh one: Parts > Catalog > `button_new_catalog_part` → `input_catalogue_part_name`, `input_catalogue_part_number`, first option in `select_catalogue_part_category` / `select_catalogue_part_measurement` → `button_confirm_dialog` → `POST /api/parts-catalogue/add-catalogue-part` 201. Script: `build/sv12182-part-unbounded-qty-cost-2026-11-05/scripts/mkcat.mjs`.
- Part limits on branches carrying SV-12182: quantity / bin quantity −99,999,999.99…99,999,999.99, cost ≤ 21,474,836.47 (400 with a field message). Production (v26.45.1) has no limit and silently clamps on save.

## Note attachments: upload endpoints, and testing failures on a QA branch (proven 2026-11-06, SV-7898)
- Notes tab paperclip = `POST /api/note/create` (content "_files_") then `POST /api/note/add-attachments`; ⋯ > Add Attachment (`button_note_actions` -> `menu_item_attach_files`) and the New Note window (`button_new_note` -> `button_note_attach_files` -> `button_save_note`) use add-attachments. Notes list: `GET /api/notes?reference_ids[0]=<woId>&pagination[sortBy]=created_at&pagination[descending]=true` -> `data.notes[].attachments`.
- The file input has no `capture` attribute, so on a phone iOS offers Take Photo itself; in Playwright use `waitForEvent('filechooser')` + `setFiles(jpeg)`.
- **On QA branches any axios "Network Error" triggers a "QA env is sleeping" toast and a redirect to sleep.qa.shopview.com after a timer** (bundle: `ef==="qa"` -> `setTimeout(()=>window.location.href=v)`). To read failure screens, suppress only that timer with an init script that drops setTimeout callbacks whose source contains `location.href`; disclose it in the comment. Production/staging do not have it.
- Failure tools: `page.route(url, r=>r.abort('internetdisconnected'))` (network error), `r.fulfill({status:503})`, hold the route (no-progress stall), CDP `Network.emulateNetworkConditions` (slow upload or 150 s latency = all bytes sent but no answer), `context.setOffline(true)`. Under high latency `page.screenshot` can hang on fonts — fall back to CDP `Page.captureScreenshot`.

## Vendor bills, vendor payments and the remittance slip (proven 2026-11-06, SV-12146 on sv11839 + production)
- **Make a vendor bill fast:** `POST /api/parts-catalogue/add-vendor {name, credit_term:'COD', credit_limit:0, tax_id:<a 0% tax id from GET /api/taxes>}` → 201 `data.vendor_id` · `POST /api/inventory/orders/create {vendor_id, items:[{id:<inventory part id>, is_core:false, part_number, quantity:1, price:<bill amount>, description}]}` → 201 `data.order_id` · receive on screen `/accept-delivery/{order_id}`: type the **Invoice Number** and click **Receive** (`button_receive_delivery`; it lands on `/parts/orders`). The received delivery is the vendor's unpaid bill.
- **Vendor page** `/parts/vendor/{id}/unpaid-invoices`: rows in `table-unpaid-transactions` (tick the row's `.q-checkbox`), **New Credit** (`button_new_credit_vendor` → `input_credit_amount`, `input_credit_memo`, `button_save_credit` → `POST /api/parts-catalogue/vendor/credit/create`), **New Payment** (`button_new_payment`, greyed until a row is ticked).
- **New Payment window:** `select_payment_method` (bank accounts / Cash), per-bill `input_payment_amount`, **Amount to credit** = `input_manually_entered_credit` (an overpayment that should become a new credit; on 6 Nov 2026 it is dropped on both prod and the branch), `button_make_payment` → `POST /api/parts-catalogue/vendor/payment/create {account_id, payment_date, payment_method, transactions[], applied_credits[], new_credit, new_deposit, payment_amount}`. To APPLY an existing credit, tick its row on Unpaid Invoices together with the bill — the window then shows "Applies $X · $Y remaining".
- **Read back:** `GET /api/parts-catalogue/vendor/{id}` (`balance`, `vendor_account_id`) · `GET /api/parts-catalogue/vendor/transactions/list-unpaid-by-vendor-account?accountId=` · `GET /api/parts-catalogue/vendor/payment/list-by-vendor-account?accountId=`.
- **Payments tab** `/parts/vendor/{id}/payments`: open a payment with `button_toggle_payment_expansion_<paymentId>`; slip = `button_download_remittance_<paymentId>` (a download) → `GET /api/vendor-payments/{paymentId}/remittance-pdf`; read it with `pdftotext -layout`.

## Location switcher on the page vs the server (proven 2026-11-06, SV-11822)
- The SPA's active location lives in **`localStorage.location`** (a quoted workplace id). `POST /api/iam/change-location` changes the SERVER session only — after a reload the page still shows its own stored location. To test anything that depends on the page's location, switch **on screen**: `profile_menu_button` → `select_location` chip → click the option in `.limit-select-options .q-item` (fixed build adds `.location-selector__menu`), then read back `localStorage.location`.
- **Recreating "options render late"** (for menus that stay unplaced): an init script that wraps `requestAnimationFrame` so callbacks are deferred by N ms only after a flag is set just before the click (`scripts/loc.mjs`, `RAF=`). Disclose as comparison only.
- **Spell-check underlines** need a headed browser (`xvfb-run -a`, `HEADED=1`); count red pixels per field crop (`sv12003…/scripts/redcount.py`). A plain test page (`page.setContent`) gives the Chrome-native control for "is this browser behaviour?" claims.

### Locations through the API (proven 2026-11-06, sv11249)
- Create: `POST /api/workplaces/create {name, shop_id, address_1, city, state_or_province, postal_code, telephone, timezone, country_code[, color]}` → 201 `{data:{workplace_id}}`. Omitting `color` saves it null and then breaks WO create + `GET /api/workplaces` org-wide (SV-12269).
- Edit: `POST /api/workplaces/change` needs the whole object (id, workplace_id, name, address fields, timezone, color, shop_id, remit_to(_type), shop-supplies fields, shopSupplyPercentageEnabled, tax {id,name}, another:false) → 201. When `GET /api/workplaces` is 500, read the objects from `GET /api/staff/my-workplaces`.

### Customers: edit dialog + duplicate-name toast (proven 2026-11-06, SV-12185)
- New Customer: `button_new_customer` → `input_customer_name` … `button_save_customer` (POST /api/customers/create). Edit: customer page → pencil next to the name = `button_base` → same field ids, POST /api/customers/change.
- On QA branches the Edit Customer dialog's Save does nothing for the first ~3 s after opening (the Google geocode search never runs there; production runs it in ~0.7 s). Wait ~4 s before clicking Save, or you will record a false "Save does nothing".
- QA orgs have `requireMileage: true` (GET /api/organizations/settings); production test org false — the "Mileage is a required field" text in a WO's left panel on QA branches is that setting.

### Work order inline Add Part row — Enter handling (proven 2026-11-06, SV-12187)
- Row ids: `button_add_part` (nth per line) → `select_inline_part_number` · `input_inline_part_description` · `input_inline_part_quantity` · `select_inline_part_category` · `input_inline_part_cost` · `input_inline_part_sell_price` · `button_save_inline_part`. Enter = save & next row (POST /api/work-orders/part/make-request, toast "Part added", new row with focus in Part number).
- Part-number suggestions come from GET /api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts.
- Code: chunk WorkOrderLineParts.*.js; the row's onKeydown enter handler is gated by a flag set by the part-number typeahead's onPopupShow/onPopupHide.
- Line in "Needs Approval": create from canned line WITHOUT a status (`{canned_line_id}`) → status authorization_required. 'pending'/'estimate'/'needs_approval' are rejected ("Wrong status name").

### Tech story completion wizard + Tech story gate window (proven 2026-11-06, SV-12003)
- **Completion wizard:** line `Complete` button `button_action_complete_line_<lineId>` → "Tech stories" step with `input_tech_story_<lineId>` (only when org setting `requireTechStories` is true and the line has no story). Clicking out of the box SAVES the story to the line.
- **Tech story gate window:** work order in **Review** (`ready_for_review`) → `button_mark_reviewed` → if `requireTechStories` and any non-declined line has no story, the "Tech story" window opens (`section_tech_story_gate`, `input_tech_story`, `button_tech_story_next`, "Line 1 of N"). Find such a WO: `GET /api/work-orders?pagination[page]=1&pagination[rowsPerPage]=200&pagination[sortBy]=status&pagination[descending]=true&search=&showMyWorkOrders=0` then `GET /api/work-orders/lines/{id}` and look for empty `tech_story`.

### QuickBooks tickets: where to test (proven 2026-11-06, SV-12203)
- The ticket's **QA Branch field (`customfield_10318`)** names the front end. QuickBooks tickets use **qb / qb1 / qb2** (`https://qb.qa.shopview.com` etc.), whose front end is re-pointed at the ticket's back end (`sv####api`); the ticket's own `sv####.qa.shopview.com` has no front end. Check: grep the qb front-end JS for `sv####api`.
- Connect QuickBooks from that front end: location → QuickBooks settings → Connect → pick **QA US** (US location) or **QA CA** (Canadian). qb1 = QA 1 US/CA, qb2 = QA 2 US/CA. Never check QuickBooks data in another env's company.
- QuickBooks sandbox login: https://sandbox.qbo.intuit.com/ — the QA lead gave us this login on 6 Nov 2026 (Intuit account bilal.muzamil@shopview.com). The password is kept ONLY in /tmp/intuit/ (user, pw) and is never committed; on a fresh container ask the QA lead for it again. After signing in, switch to company QA US or QA CA. Source: Confluence 924123137 v3.

### Jira: setting QA Assignee (proven 2026-11-06, SV-12214)
- Field `customfield_10385` is a multi-user (people) field: write `{"customfield_10385": [{"accountId": "712020:6d590212-5c9b-4135-ae11-277f3826110e"}]}`. A single object (no array) returns HTTP 400 "data was not an array".

### Core OK / Not OK + part reorder on a WO line (SV-12143, 2026-11-06)
- Picking a cored inventory part adds a "Core for X" row with `Ok` / `Not Ok` buttons. `Ok` sends
  `POST /api/work-orders/parts/handle-core {part_id, is_core_ok:true, work_order_id}` and the row shows **Returned**;
  `Not Ok` sends `is_core_ok:false` and the core is charged (core_charge). No confirm dialog.
- Cored parts: production 1238214 (Trucks Hill 2); staging-heavy-duty branches S31S-950 (11 in stock), MT47HH5.
  Look up an inventory part by `GET /api/inventory/parts?...&search=<PN>` - page 1 of the full list does NOT contain every part.
- Reorder = `POST /api/work-orders/lines/{L}/part-order {parts:[{part_request_id,part_order}]}` (drag handle
  `button_drag_part_<id>` needs Playwright `locator.dragTo`; also Move up/Move down in the part's three-dot menu).
  Before the SV-12143 fix, a line holding a **Returned** core rejected every reorder with 409 "The parts submitted for
  reordering no longer match this line."
- Jira MCP gotcha: `addOrEditJiraIssueComment` takes the text in **`commentBody`**. A call with `body` plus
  `inlineFileId` succeeds and posts the image ONLY. Always read the comment back.

## §BF Other browsers (Firefox + Safari's engine) in this container (proven 2026-11-09, SV-12214)
- Install once per container (not in git, ~250 MB): `PLAYWRIGHT_BROWSERS_PATH=/tmp/pw-extra node /opt/node-tools/node_modules/playwright/cli.js install firefox webkit`, then `... install-deps webkit` (run the two as separate commands).
- `build/testing-tools/qa-session.mjs` → `open({..., engine:'firefox'|'webkit'})` (paths /tmp/pw-extra/firefox-1543/firefox/firefox and /tmp/pw-extra/webkit-2359/pw_run.sh; override with SV_FIREFOX / SV_WEBKIT). Firefox/WebKit get `proxy:{server:'http://127.0.0.1:<bridge port>'}` instead of Chromium's args. Use a separate bridge dir per engine.
- WebKit = Safari's engine (not Safari itself) — say "Safari's engine (WebKit)" in reports.
- Trap: scripts that toggle list filter chips (e.g. a roles probe clicking "Assigned to me"/"From maintenance") leave them ON in the user's saved Work Orders list preference; every later board/density measurement then finds no rows. Click "Clear all filters" (scripts/clearf.mjs) before measuring, and never toggle a chip without toggling it back.

## §BG Payment methods (proven 2026-11-09, SV-12038 on sv12038)
- List: `GET /api/organizations/finance/payment-methods?pagination[page]=1&pagination[rowsPerPage]=200&type=1` (1 = Customer Payments, 2 = Vendor Payments) → `data.collection[]` with `name`, `code`, `id`. Screen: Settings > FINANCE > Payment Methods (`/administration/payment-methods`).
- Create: `POST .../payment-methods/create {name, type}`; delete: `POST .../payment-methods/delete {id}` (200 `{"data":[]}`).
- Duplicates are judged by CODE per type (Cheque → CHEQUE = Check). After SV-12038 the database refuses a second (org, type, code) row; race-test by sending the same create 3× with `Promise.all` (expect 1×201, 2×400 "Payment method already exist").
- Export: `GET /api/reporting/export/customer_payment?report=customer_payment&range=this_month` → CSV in `data[0]`.
- Find a fix's code first: `git ls-remote origin 'refs/heads/*<TICKET>*'`, `git fetch --depth 5 origin <branch>`, `git diff --stat origin/develop...FETCH_HEAD` in a blobless clone of ShopView/shopview (`/tmp/svsrc`).

- **Jira comment tool parameter (10 Nov 2026, SV-12223):** `addOrEditJiraIssueComment` takes the text as **`commentBody`** (not `body`). Sent as `body`, the call still succeeds and saves ONLY the inline pictures from `inlineFileId` — always read the comment back. Preferred: put the `<figure … data-id … data-collection>` nodes in `commentBody` and do not pass `inlineFileId`.
- **Inventory count sheet (10 Nov 2026, SV-12223):** Parts > Inventory > ⋮ (find the `more_vert` button; prod menu items have no test id, match text "Cycle count") > Cycle count > Print (`button[aria-label="Print"]`) -> `GET /api/inventory/count-sheet-pdf?sortBy=&descending=false&search=&supplyFilter=all[&filters[0][field]=gridLocation&filters[0][value]=…]`. Lines = part x bin rows; search covers part name, part number, bin name, quantity, min, max. Add bin lines fast: `POST /api/inventory/parts/{partId}/bin-locations {binLocationId|binLocationName, quantity:0, isDefault:false}` (a name can be created once; reuse its id). Production has no 30 s PDF cut-off (4,098 lines printed in 46–77 s). Scripts: build/sv12223-count-sheet-too-large-2026-11-09/scripts.

## AY-2. AGING REPORTS - as-of date, timezone and day boundary (proven 2026-11-14, SV-12545, staging v26.45.4-f3d3d2d)
- Data: `GET /api/reporting/reports/{ar-aging-summary|ap-aging-summary|ar-aging-detail|ap-aging-detail|ar-aging-collection|ap-unpaid-invoices}?asOfDate=YYYY-MM-DD&timezone=<IANA>&pagination[...]` (asOfDate is REQUIRED - empty gives 400 "Missing required parameter"); exports add `/export` + `format=pdf|csv`.
- The screen sends the BROWSER's timezone (`timezone=Asia/Karachi` from a Karachi browser). Compare screen figures with the server only using that same timezone.
- Today's report is read "as of this moment" (D20); any other day (earlier or later) to the end of that day. A document dated today but timed later shows up on today's report only once that time passes.
- Playwright's Chromium tz data puts America/Edmonton at UTC-7; this machine and the server use UTC-6. Around local midnight the chip and the server disagree by a day - pick a browser timezone with the server's offset for boundary checks.
- Test-ids: `filter_chip_asOfDate`, calendar `filter_single_date_asOfDate` (day buttons have aria-label "31 December 2026", arrows "Next month"/"Next year"), `filter_chip_pastDue` + `filter_option_pastDue_1-30`, `filter_chip_locationIds` + `filter_clear_selection_locationIds` + `filter_option_locationIds_<id>`, `filter_chip_clear_locationIds`, empty state `empty_state_clear_filters`, export `btn_dropdown_arsum_export` -> `action_arsum_export_pdf|csv`, drill-down `link_arsum_party_<customerId>` / `link_apsum_party_<vendorId>`, location switch `profile_menu_button` -> `select_location`.

## §BH SIGN-IN QUICK GUIDE + QUICKBOOKS SANDBOX MAP — QA sites, Staging, ShopView and QuickBooks (given by the QA lead 2026-12-09; proven live by another session that day)

QA lead, 9 Dec 2026: *"I want you to be fully equipped about staging sign in and QA sign in whenever needed … so that the next time we do not have to waste time."* **Facts only (Standing Rule 98).**

> **The scripts named below were copied onto this branch on 9 Dec 2026** from `claude/test-execution-defects-cdrjsq`. Where they live and how to refresh them: **§T.12**.

### 0 · The two checks to run first (when the scripts are available)
- `node build/testing-tools/signin_check.mjs /tmp/qa-cookies/<x>-sso.txt` — shows which ShopView sign-ins work right now: Staging, qb, qb1 and qb2. Set `EXTRA=sv12345` to add a branch. Exit 0 means the Staging admin sign-in works.
- `node build/testing-tools/qb_link_map.mjs /tmp/qa-cookies/<x>-sso.txt` — for every location: its country, whether it is linked to QuickBooks, its newest invoices, and which company it uses under the QA lead's rule.
- `<x>-sso.txt` holds one line, `sv_sso_session=…`. Keep it in `/tmp` only with `chmod 600`, and never commit it.

### 1 · ShopView sign-in — ONE cookie opens everything
- **Any live `sv_sso_session` cookie opens Staging AND every `*.qa.shopview.com` site** through the dev quick-login. A cookie exported from a QA site works on Staging, and one exported from Staging works on the QA sites. Measured 9 Dec: Staging admin had 62 permissions and tech 6; qb, qb1 and qb2 admin had 43 and tech 6.
- **No `PHPSESSID` or `cf_clearance` is needed.** With no cookie at all, the answer is 401.
- **The cookie lives under ~2.5 days.** A 7 Dec 03:44 export was dead (401) on 9 Dec, while the 9 Dec 08:20 export was still alive at 19:30.
- **When the cookie dies, ask the QA lead for a fresh export of just the `sv_sso_session` value.** Give him the address to export from: https://app.staging.shopview.com/login or https://qb1.qa.shopview.com/login.
- **Script (API) sign-in:** `POST https://<api>/api/quick-login {"key":"admin"|"tech"}` with `Cookie: sv_sso_session=…` → a `PHPSESSID` comes back in Set-Cookie. Send both cookies on every later call. For Staging, `build/testing-tools/staging-admin.mjs` does this (`login()`, `changeLocation()`, `api()`).
- **Browser (UI) sign-in:** seed the cookie(s), then navigate (the boot2 pattern). A sleeping QA site can take ~2 minutes to wake (qb took 123 s); that is not a failure.
- **A QA hostname serves whichever branch is currently deployed on it, and its API host is `sv<branch>api.qa.shopview.com`** (no dot before `api`).
  - On 9 Dec: **qb → sv13884api · qb1 → sv12289api · qb2 → sv13102api**.
  - Always read this fresh; never trust it from memory.
  - A branch numbers its new invoices **S<branch>-… / P<branch>-…**, so an invoice prefix in QuickBooks tells you which branch sent it.
- **QA sites are copies of Staging data with renamed locations, but the location IDs are the same.**
  - `b3c8c820` = Staging "Heavy Duty - 9919" = "South Dallas Service Center" on the QA sites.
  - `f8a8b802` = Staging "Lethbridge - 4310" = "Fort Worth Fleet Center" on the QA sites.
  - Their old invoices (S2-…, S3-…) carry Staging's numbers.
- **Judge which role you are signed in as by `template_slug` plus the permission count, never by `role.name`** (§A).

### 2 · QuickBooks sign-in — two hosts, one Intuit login (the QA lead's)

| Host | Companies his login reaches | Used by |
|---|---|---|
| **`sandbox.qbo.intuit.com`** (sandbox) | QA 1 CA · QA 1 US · QA 2 CA · QA 2 US · Sandbox Company US f5a8 · **STAGING Canada** | **QA sites AND Staging** |
| `qbo.intuit.com` (regular) | CAN Staging · US staging | **Not Staging today.** Their invoices (S333-, SV01-, S747-, PV01-, S1-2xxx, P1-…) exist on no Staging location (all 9 were paged on 9 Dec), so they belong to some other ShopView environment. Not needed for QA or Staging testing. |

- **Staging uses the SANDBOX, measured 9 Dec.** Staging Heavy Duty's invoices are in the sandbox company "STAGING Canada", not in either regular company.
- **Session:** the QA lead's exported cookies (`/tmp/intuit/*.json`, `chmod 600`). Never type a password, never retry an Intuit password, and never bypass a CAPTCHA.
- **Always start from the NEWEST saved session** (`ls -t /tmp/intuit/*.json | head -1`). Using a company moves his session on, so an older file lands on "Let's get you in to QuickBooks". The newest file works for both hosts.
- **To switch company:** open `https://<host>/login?deeplinkcompanyid=1` (a deliberately invalid id). It shows "Choose your company"; click the name. The sandbox gear menu has no "Switch company", and `/app/switchCompany` answers "not authorized".
- **Customers list:** use the list's own search box, `input[placeholder="Search"]` (the last visible one). The search in the top bar does not filter the list.
- **QuickBooks pages show the QA lead's name and email.** Never commit their screenshots or raw text (this repo is public); redact `Welcome, …!` and email addresses.

### 3 · Which QuickBooks company each location uses (9 Dec 2026)

**The QA lead's rule (9 Dec 2026): apply it first, then prove it.**
- **QA sites:** `qb` → QA US / QA CA · `qb1` → QA 1 US / QA 1 CA · `qb2` → QA 2 US / QA 2 CA.
  - US or CA is chosen by the location's real country: `country_code` from `/api/staff/my-workplaces`.
  - **The location name misleads**: "Fort Worth" and "South Dallas" are **CA**.
- **Never assume a ticket's own QA branch has QuickBooks.** Use the QuickBooks-enabled hostname named in the handoff.
- **Staging:** Heavy Duty - 9919 → STAGING Canada. For any other Staging location, confirm first; never assume.
- **If the wrong company is open, switch.** If the company isn't listed, report the access gap; never substitute another company.
- **"Connected" proves a connection exists, not which company it is.**
- **If unsure, match an ALREADY-exported record (number + date + amount).**
  - Never disconnect, reconnect or export a new record just to find out.
  - Customer names alone are weak evidence, because Intuit sample names repeat across companies.
- **Before running any case, report:** hostname · location · QuickBooks company · whether that company is documented or independently verified.

| Site · location (id) | Country | Linked? | QuickBooks company | How sure |
|---|---|---|---|---|
| **qb1** · Fort Worth Fleet Center (`f8a8b802`) | CA | yes | **QA 1 CA** (9341457601009222) | Rule + data: its distinctive customers (A & J Truck & Trailer Repair, Aberdeen Diesel Services LLC) have invoices S11401-17580…83 in QA 1 CA, from an earlier qb1 branch. **No current qb1 invoice has been exported yet**; the first QuickBooks sync test will prove it. |
| qb1 · South Dallas Service Center (`b3c8c820`) | CA | no | — | |
| **qb2** · US 2 Location (`14af58f0`) | US | yes | **QA 2 US** (9341457600987037) | **Proved:** P13102-436 $100.00 and S13102-19852 $135.00 are in QA 2 US |
| **qb2** · South Dallas Service Center (`b3c8c820`) | CA | yes | **QA 2 CA** (9341457601005884) | **Proved:** S13102-17727 $1,956.21 is in QA 2 CA |
| qb2 · US Location (`a04fc593`) | US | no (it was linked before: P13102-435 $22.22 is in QA 2 US) | — | |
| qb2 · Fort Worth Fleet Center | CA | no | — | |
| qb · both locations | CA | **no** — nothing was linked on qb (branch sv13884) on 9 Dec | — | |
| **Staging** · Heavy Duty - 9919 (`b3c8c820`) | CA | yes (1,207 customers) | **STAGING Canada** (sandbox, 9341456794918254) | **Proved:** S2-42835 $316.05 (SBR E2E CO-MX3AXACBP19) and P2-2515 $105.00 match |
| Staging · QB Location (`25a0d576`) | CA | yes (51) | **not found** in any of the 8 companies (its invoices are SMQ123-…) | Unproved; a company his login doesn't reach |
| Staging · US Location (`41369a91`) | US | yes (35, Intuit US sample names) | **not found**: the current S4-43189… is in no company; STAGING Canada holds only the old S4-6, S4-28 and P4-7 | Unproved |
| Staging · Las Goku (`de7760ad`) | US | yes (42) | probably **QA 2 US** (same distinctive customers: +ZZAUTOTEST QA11839 Plus, =1+1, 4 Star Truck Repair); no invoices to match | Names only |
| Staging · Lethbridge - 4310, DVI Test, ZZAUTOTEST locations | — | no | — | |
| QuickBooks "Sandbox Company US f5a8" (9341457694439760) | — | — | Linked to nothing seen (no invoices); his developer sandbox | |

**Re-measure before relying on any row older than a week.** Branches get redeployed onto the QA hostnames, and links change.

### §BI. Production invoice Print / Download on a phone-sized browser (SV-14250, proven 17 Dec 2026)
- Prod work-order list API: `GET /api/work-orders?pagination[page]=1&pagination[rowsPerPage]=30&filters[0][field]=status&filters[0][value]=complete` → `data.work_orders[].id` (the phone layout has no `/workorders/<id>` links to scrape).
- Finance tab: `/workorders/<id>/finance`. Print = `[data-test-id="button_print_invoice"]` (opens a new window: "Preparing preview…" then a `blob:` PDF). Download = `[data-test-id="button_download_invoice"]` (Playwright `download` event, real `%PDF-`).
- Linux WebKit (`engine:'webkit'`) has no PDF viewer: the blob PDF becomes a download ("Frame load interrupted") and the window stays on "Preparing preview…" — that is the test browser, not ShopView. Use Chromium to see the PDF load.
- `qa-session.mjs` `dir` must exist before `open()` (else ENOENT on port.txt); `s.go()` can race the post-login redirect — wait 3 s or catch and retry.
- Script: `build/sv14250-iphone-print-2026-12-17/` (findings) — prod login reads credentials from `/tmp/prod/creds`.

### §BJ. Staging: a completed work order with a discount bigger than its subtotal (SV-14445, proven 18 Dec 2026)
- **Discount needs a QuickBooks discount item for the location you are SWITCHED TO** (`AdjustmentQbMappingGuard` reads the current workplace). On staging only **US Location `41369a91-00f8-4cef-95e3-cd0fe3cdaea3`** (America/Los_Angeles) has both fee and discount items mapped; check with `GET /api/bookkeeping/adjustment-item-mapping-status` after `POST /api/iam/change-location`.
- Browser: after change-location also set localStorage `location` / `timezone` / `country_code` before opening the WO, or the SPA bounces to the list.
- Seed script: `build/sv14445-billto-discount-race-2026-12-18/scripts/seed.mjs` (create WO → contact → fixed-price line `lines/create {fixed_line_total, is_diagnosis, is_authorized_to_repair, is_parts_required_are_authorized, line_name}` → `adjustments/add` discount → `lines/change-story` → line complete → WO auto-completes).
- Header **Create Invoice** (`button_create_invoice_header`) is disabled until the WO has a contact: `POST /api/contacts/create {company_id, first_name}` → `POST /api/work-orders/change-contact {work_order_id, contact_id}`.
- Over-discount warning: title "Discount exceeds subtotal", buttons `button_confirm_over_discount` (Continue) / `button_cancel_over_discount`. Bill To picker: `select_bill_to`; current value `text_bill_to_selected`; save = `POST /api/work-orders/change-bill-to {work_order_id, bill_to_company_id}`.

### §BK. Receive screens: clearing the invoice date + where each receive screen lives (SV-14000, proven 18 Dec 2026)
- WO **Parts** tab route = `/workorders/{id}/part-requests` (`/workorders/{id}/parts` is the 404 page). Its per-part **Receive** button opens the "Receive parts" window (`dialog_receive_parts`): `input_invoice_number_<key>`, `date_input_invoice_date_<key>` / `date_icon_invoice_date_<key>`, tick `checkbox_receive_part_<orderItemId>`, submit `button_receive_vendor_<key>`. On production (108db2b) the Receive button sits right of 1440 px — use a 1900 px window.
- PO receive page `/order/{PO}?receive=1&workOrderId={WO}`: `input_invoice_{PO}`, `date_input_invoice_date_{PO}`, `button_receive_po_{PO}`; two vendors on one PO → two vendor groups with the SAME test ids.
- Bulk receive `/bulk-receive?ids={PO,...}` ("Receive vendor parts"): rows start collapsed + unticked → `button_toggle_po_{PO}` then `checkbox_po_{PO}`; submit `button_receive_po_{PO}` / `button_receive_all`.
- Clear a date the way users hit the bug: open the calendar, pick a day, reopen, click the SAME day again (deselect → null).
- Two vendor parts on the same WO land on ONE purchase order (multi-vendor PO). Vendor invoice numbers must be unique per vendor ("There is already invoice with number: …" 400).
- Seed script: `build/sv14000-receive-date-cleared-2026-12-18/scripts/seed_po.mjs staging|prod <nVendors>`.


### §BL. Exact screenshot annotation — measured boxes, tool-checked, reviewed full size (Rule 131, 18 Dec 2026)
- Capture: `open({... dpr:2})`, then `import {shotWithRects} from 'build/testing-tools/mark_rects.mjs'`; `await shotWithRects(page, OUT+'/03.png', {btn:{sel:'[data-test-id="..."]'}, total:{text:/^\$\d/, within:'tr *'}, row:{text:'S1-2035', closest:'tr'}}, 2)` writes `03.json` with each element's exact box in picture pixels. `text` picks the smallest visible element whose own text matches; `closest` climbs to a container; `within` limits the search.
- For a table value, measure the TEXT, not the cell: a Range over the text node (`range.selectNodeContents(node).getBoundingClientRect()`) — see `sv13947-po-deadlock-2026-12-18/scripts/cap2x.mjs`.
- Draw: `from annotate_exact import *`; `s=Shot('03.png','03.json'); s.box('total',n=1); s.render(); s.review(dir)`; `crop_safe(s, rect)` (refuses to cut a mark or slice text at an edge); `caption_band(img, [(text,bold,color),...])`; `header()`, `frame()`, `vstack()`/`hstack()`, `title_band()`. Canonical generator: `sv13947-po-deadlock-2026-12-18/scripts/exhibit2x.py`.
- If `box()` raises "no padding gives a box line on blank pixels", the target rect is wrong (too wide, or includes a neighbour) — measure a tighter element; never force it.
- Crop to whole rows: use the row's own top/bottom +- one row height so no row is half cut.
- Lay BEFORE above AFTER (vertical) for wide screens so text stays readable when Jira shows the picture at about 1100 px wide.
- Checker lessons proven the same day (all now built into `annotate_exact.py`): (1) two fields 16 CSS px apart need small padding or their boxes touch, so the tool shrinks the padding automatically and refuses if boxes would cross; (2) a position measured on the TEXT of a pill/button gives a box inside the pill, so `ink='outline'` grows the box to the surrounding shape; (3) a box line may not run ALONG a light fill or border, only cross one; (4) letter strokes are thin, so a crop edge may hold NO dark pixel at all, and only thin light borders may cross it; (5) a darkened backdrop (open dialog) leaves no blank crop line, so use the full screenshot (its own edges are not cuts). Each was caught by looking at the full-size crops, then turned into a check, so the eye-check is still required.

### §BM — Purchase-order lines, part links and receiving (proven 18 Dec 2026, SV-13949)
- **Create a PO whose line is LINKED to an inventory part:** `POST /api/inventory/orders/create {vendor_id, items:[{id:<partId>, part_id:<partId>, is_core:false, part_number, quantity, price, description}]}`. **`part_id` is what links it** — `items[].id` alone gives a typed (unlinked) line, which receives correctly on every build and hides part-link bugs. The screen's **Add Order Item** sends `part_id` when you pick an Inventory option.
- **Edit Order Item** (pencil in Actions, `button_edit_order_item_<itemId>`, Save = `button_save_order_item`) posts `POST /api/inventory/orders/change-item` **with no `part_id`** — the line keeps its old part link even when you pick another part. Picking a part sets the line Cost to that part's cost; set **Cost** after picking (dialog `.q-field` index 3, Core = 4; Add dialog also needs `input_order_item_quantity`).
- **Receive a stock PO on screen:** order page `/order/{id}` → **Receive** (`button_receive_order`) → `/order/{id}?receive=1&returnTo=Order` → type **Vendor Invoice #** (`input_invoice_<orderId>`) → **Receive Parts (n)** (`button_receive_po_<orderId>`, below the fold: scroll it into view first) → `POST /api/inventory/orders/accept` 201 → lands on `/parts/delivery/{deliveryId}`. Cost is locked on this screen (`currency_text_cost_<itemId>`).
- **Create inventory part by API:** `POST /api/inventory/parts/create {part_number, description, category_id, quantity, cost, purchase_price, sell_price, tags:[], bins:[{id,quantity,isDefault}], core_charge?}`; bin ids from `GET /api/inventory/bin-locations` → `data.binLocations`. A `core_charge > 0` creates the core part automatically (`core_part_id`); a part's own record `GET /api/inventory/parts/{id}` gives qty/cost (works for the core too).
- **Delete an inventory part on screen:** Inventory row (click ~260 px right of `button_part_history_<id>`) → **Delete Part** (`button_delete_part`) → `POST /api/inventory/parts/delete` 201. Blocked only by work-order parts or open returns (tooltip says so), not by open purchase orders.
- **The PO Part Number picker never offers a core part** — only the part (Inventory) and its Part Library entry.
- **Keep test part numbers ≤ 10 characters and descriptions starting with the distinguishing word** ("Part A …"): the Inventory list truncates Part Number and Description, and long names make two rows look identical in a picture.

### §BN — Bill To race testing on a QA branch, offline states, and clean toast pictures (proven 18 Dec 2026, SV-14445)
- **Branch seed for an invoiceable WO:** customers list `GET /api/customers/only-with-contacts?...` returns `{value,label}` (not id/name); contacts `GET /api/customers/{id}/contacts`; WO create + `change-contact` + line create + **`POST /api/work-orders/change-mileage {work_order_id, mileage:'12345'}`** (branches refuse line complete without mileage: "Add the mileage to the work order before completing it.") + discount + story + line complete + WO `change-status complete`. Script: build/sv14445-fix-qa-2026-12-18/scripts/seed.mjs (N work orders per run).
- **Bill To options list:** the first entry can be the WO's own customer, labelled "… (this customer)" — exclude it or no save happens. `GET /api/customers/bill-to-options?search=` for named ones.
- **The race:** hold `**/api/work-orders/change-bill-to` (6 s) and the `OverDiscountWarningDialog*.js` chunk (3 s, fetch the body first and fulfil from memory so it also loads offline); click Create Invoice, open Bill To in the ~2 s gap before the warning, pick, Continue. Script: race.mjs (modes gap/normal/fail/failbefore/cancel/offline1/offline2/pickfirst).
- **Offline states (comparison only):** `page.context().setOffline(true)` before picking → "The Bill To change is waiting for a connection."; offline right after the save response → "The connection was lost before the work order could be reloaded."
- **Invoice payer proof:** `GET /api/invoices/preview?invoice_id=<id>&type=pdf`; render with `pdftoppm -r 192`, word boxes from `pdftotext -bbox-layout` × (192/72) = measured marks for annotate_exact.
- **Toast pictures:** wait until the toast's cumulative opacity is 1 and its bottom is inside the window, and use a WIDE window (2800 css) so bottom-right toasts sit over blank margin — at 1600 they overlap the invoice preview and every crop cuts page text.
- **Dimmed page under a dialog:** no box can be drawn on the dark backdrop and no crop edge can sit on it — crop to the inside of the dialog card and box only what is inside it.

### §BO — A second staging organization, Customer Portal sign-in, and Task transitions (proven 18 Dec 2026, SV-14179)
- **Make a new organization on staging (no second login needed):** as the staging admin `POST /api/register {adminEmail, adminFirstName, adminLastName, companyName, workOrderStartNumber}` → 200. Use a `+alias` of the QA lead's ShopView address so the invitation arrives in his Gmail (read it with the Gmail tools: subject "… has invited you to join them on ShopView"). The testing invitation-link endpoint (`/api/testing/invitation-link`) does NOT exist on staging. Confirm: `POST /api/confirm-invitation?<the link's query, verbatim>` `{password, repeat_password}` → then `POST /api/login {username,password}`. **Every staging API call needs the `sv_sso_session` cookie** or it answers 401 `sso_required`. Password in /tmp only.
- **Organization logo:** `POST /api/organization/organization-details/upload-logo` (multipart `logo`) → 201 logo revision. On screen: profile menu → Settings → Organization tab → pencil on the logo.
- **Customer Portal sign-in by script:** app `POST /api/token` (body `{}`) → `data.accessToken`; `POST https://staging.portal.shopview.com/sso-login` with `Authorization: Bearer <token>` and `{"returnJson":true,"portalType":"customer"}` → 200 + portal cookies; load them into the browser for `staging.portal.shopview.com`. Production: `api.shopview.com/api/token` → `portal.shopview.com/sso-login`. Menu label in the app: **"Customer Portal New"**.
- **What the portal fetches from ShopView:** the header logo at every sign-in (`GET /organizations/{id}/logo`, stored, skipped if unchanged, old one kept on failure) — so prove a logo route by UPLOADING A NEW LOGO first and pixel-comparing the portal's `/logo` bytes. The org profile at sign-in comes from ShopView's database; `GET /organizations/{id}` is used only by the portal command `client:sync-info`. Portal code: ShopView/shopview-portal (attach with add_repo).
- **Jira Task workflow:** from TESTING STAGE, **Ready for Production = transition 5** (transition 9 is "TESTING STAGE" itself). Bugs use 9. Always list transitions first.

### §BP. QuickBooks: make a payment reverse FAIL on purpose, then retry it (SV-14155, proven 18 Dec 2026)
- Staging Heavy Duty → STAGING Canada sandbox. QuickBooks session = the QA lead's exported cookies → `/tmp/intuit/qb-stgcan.json` `{company, companyId, host, cookies:{name:value}}` (chmod 600, never committed); open with `build/credit-terms/run66/qblib.mjs` `qbStart(OUT,'stgcan')`. Remove `#onetrust-consent-sdk` before clicking (the cookie banner blocks Save buttons). QuickBooks pages show the QA lead's name — keep their screenshots in the scratchpad.
- A cash payment with "Amount to credit" leaves an excess deposit that ShopView posts as a QuickBooks **Sales Receipt DEP-xxxx** with Deposit to = **Chequing** (so it is NOT in Undeposited Funds).
- To make the reverse fail: QuickBooks → that Sales Receipt (customer page → row → View/Edit, `/app/salesreceipt?txnId=`) → Deposit to = Undeposited Funds → Save and close; then `/app/deposit` (list is paginated 50/page; newest on the LAST page) → tick the receipt (scroll it into view, click the checkbox by coordinates) → **Save and new**. QuickBooks then refuses to void it.
- Reverse the payment in ShopView → Reports → **QB Unexported** (`/reports/unexported-items`) shows a "Payment Reverse" row with "This transaction has been deposited. If you want to change or delete it, you must edit the deposit it appears on and remove it first." (`GET /api/bookkeeping/unexported-items` type `customer_payment_reverse`).
- Fix: QuickBooks → the Deposit (customer page row "Deposit") → More → Delete → **Delete transaction**. Retry in ShopView = the row's **Export** button (`button_export_unexported_item_<id>` → `POST /api/bookkeeping/unexported-items/{id}/retry`). The row disappears and the receipt shows "Voided".
- Switching the "customer payment reverse" sync OFF does NOT make a retryable row (it is skipped). "reconcile"/"closed period" QuickBooks messages are routed to an offset journal entry, not a failure row.
- IBS batches only list invoices whose customer had an IBS number when the invoice was made (Edit Customer → `input_customer_ibs`). A credit can only join a batch when the batch is created (tick the credit row on Ready To Send). Reversed IBS batch payments drop off the Payments tab by design (SV-8376).
- A second staging company for cross-company checks: `/tmp/orgb/cookie` (PHPSESSID) + the staging `sv_sso_session`.
- **Spent credits are still on the Invoices tab:** switch off `Open only` (`toggle_filter_open_invoices`) and applied credits appear with their number (`CM1-xxxx`). The Payments tab row opens with `button_toggle_payment_expansion_<paymentId>` and lists the credit it used (`CM-xxxx`). (SV-14463, 18 Dec 2026)
- **annotate_exact.py on a grey table row:** the payment window's credit/deposit rows have a grey background, so no box line can sit on blank pixels and the tool refuses. Show such a row as a crop of its measured `closest:'tr'` rect with no box.
- **New Payment with a $0 total:** the Payment Method select is disabled when credits cover the whole balance.

### §BQ — Portal deposit checkout, Stripe frames, and two-part credit seeding on production (proven 21 Dec 2026, Bill To regression watch)
- **Portal Collect Deposit is two steps:** Deposits → `Collect Deposit` → pick the work order (picker has its own `Search...` input) → amount → `Continue online` → **"Choose a payment method"** (Card / bank, fee shown) → `Continue to checkout` → `POST /work-orders/{woId}/deposits/checkout-session` (this is where the Bill To deposit check runs) → Stripe Sandbox checkout.
- **Stripe hosted checkout fields live in a frame** `js.stripe.com/v3/elements-inner-*`: `input[autocomplete="cc-number"]`, `cc-exp`, `name="cvc"`, `cc-name`, `name="postalCode"`. Fill them via `page.frames()`. In our headless browser a mouse click on **Pay** does nothing: focus it and press **Enter** (§BU, 24 Dec 2026).
- **Production `part/make-request` rejects `core_charge:0`** ("This value should be greater than 0.") — omit the field. Line id from `GET /api/work-orders/lines/{wo}` is **`line_id`**, not `id`; a new line starts `authorization_required` — authorize it before adding parts.
- **Production invoicing needs a contact** (tooltip "Contact must be selected for this work order before invoicing") → `POST /api/work-orders/change-contact`; contacts from `GET /api/customers/view/{companyId}?`. Then the Finance button is `button_create_invoice` (not `_header`). Leave the payment window OPEN (§S.1) or the invoice rolls back.
- **Pre-existing on BOTH prod and staging (21 Dec):** after Issue Credit on one of two parts, the invoice's PARTS list drops the credited part but Line total / Parts / Total keep the invoiced figures — not a Bill To regression.
- **Work order part entry has TWO screens with different limits (proven 22 Dec 2026, SV-14728):** Lines tab → `button_add_part` opens the quick inline row (`input_inline_part_cost` keeps 2 decimals: 1.005 → 1.00). Its `button_more_options_inline_part` opens the full **New Part Request** dialog (`input_part_cost` accepts 3+ decimals, shows "1.00500", previews Sell Price; save = `button_workorder_part_save`). Test both whenever a ticket is about part cost/price entry.
- **Role checks on screen need a REAL login, not switch-user (proven 22 Dec 2026, TP item 4):** admin `POST /api/switch-user` leaves the SPA on the admin's cached permissions (admin layout over the other user's data) on Production, and lands on /access-denied on Staging. Production fresh staff: `POST /api/iam/create {email, first_name, last_name, role_id, departments:[deptId], work_place_id, workplace_id}` → 201; departments list is `GET /api/departments` after `change-location` to that workplace; the invite email ("…has invited you to join them on ShopView") carries `/api/iam/confirm-invitation/redirect?...` → page with `input_email`, `input_password`, `input_repeat_password`, `button_login`. Change the role with `POST /api/staff/{staff_id}/change`; keep the default workplace one the staff belongs to (else login 403 "Access denied."). Roles list is paged: `GET /api/organizations/{org}/roles?pagination[rowsPerPage]=500`. Create a custom role: `POST /api/roles {name, description, fe_permissions:[ids], organization:<orgId>, cross_toggles:{seeFinancialData, seeApArData, viewHistoryLogs}}` → 201; delete `DELETE /api/roles/{id}` → 204 (only with 0 users).
- **Sales By Customer invoice links:** `button_sbc_expand_all` then each `button_sbc_expand_asset_*`; invoice cells are `link_sbc_invoice_<id>` (a link) or `text_sbc_invoice_<id>` (plain). Staging (TP build): service link needs See Financial Data + Invoicing view, part-sale link needs See Financial Data + Part Sales view.
- **Open API (public) reads, proven 22 Dec 2026:** make a key on Settings > Open API (`button_create_api_key` → `input_credential_name` → `checkbox_all_scopes` → `button_confirm_dialog`; key shown once — keep in /tmp). Call `GET /api/v1/part-categories?limit=50&updated_since=<ISO>` with `Authorization: Bearer <key>`. **Paging is by CURSOR** (`pagination.cursor`, `has_more`, `total`); a `page=` parameter is ignored and silently returns page 1 again.
- **"Old tab after a deploy" can be shown without a deploy (comparison only):** open the old screen on Production and use `page.route` to answer its save request with the new build's real response (captured from Staging); this shows exactly what the old code displays. Label it as a simulation; nothing reaches the server.
- **Production pricing (pre-Tiered-Pricing) guards:** the default matrix's only rule has `button_delete_rule_0` disabled and `button_delete_matrix_<id>` is disabled ("Default matrix cannot be deleted"); Staging's General Matrix shows `button_remove_range_work_order_<n>` only on middle ranges.

### §BR. Impersonation (switch into another account) and its audit record (SV-11171 / SV-12943, read from code 23 Dec 2026, NOT run live by us)

- **How a switch starts on screen:** Team Tools → Staff → **Impersonate User** opens `https://app.shopview.com/impersonate-user/<user id>` (route name ImpersonateUser). It sends `POST /api/switch-user {user_id}`. The orange bar reads "Account Access Mode: <name> in <organization>." with an **Exit** button (`button_exit_impersonation`).
- **Who may:** a @shopview.com account holding the built-in Admin role (a custom role named "Admin" doesn't count). Anyone else gets 403.
- **The audit record is not visible anywhere in ShopView.** It goes to Engineering's separate audit database (`audit_log`, action `impersonation_started`, operator + target user + target organization). Staging and QA sites have no such database, so it can only be checked on Production, with Engineering reading the row. Refused switches write no row.
- **Ask Engineering first:** the table in `infrastructure/services/audit-worker/worker.py` shows `action VARCHAR(10)`; the text is 21 characters.
- For checking what a role sees on screen, never use this: use a real login as that role (§T notes and LESSONS 22 Dec 2026).

### §BS. Is what we learned still findable? The two commands (added 24 Dec 2026)

- `build/testing-tools/recall.sh <words>` — best match first, separate lists for lessons, playbook, rules and findings. Run it at the START of every ticket (feature + action + error text) and before any "not found".
- `python3 build/testing-tools/knowledge_check.py` — run at session start and after saving a lesson. It asks 25+ saved questions and fails if a lesson no longer comes back, if two sections share a name, or if a pointer leads nowhere; it also lists recent findings folders no book mentions.
- **When saving a lesson, add one line to `build/testing-tools/recall-selftest.tsv`** in the words a person would search with, then run the check.
- Recent passes worth opening before similar work: `build/billto-regression-watch-2026-12-21/` (Bill To: 12 release checks, what each needed and which can't be built on screen), `build/screenshot-audit-2026-12-18/` (how to re-check pictures already posted on Jira), `build/qa-onboarding-answers-2026-12-09/` (66 "how does ShopView work" questions with answers page).

### §BT. Post to Jira under Bilal's own name: use the saved token, not the Claude connector (2026-12-24)

- The "Shop View" environment holds a network secret for `shopview.atlassian.net` ("ShopView Jira email and API token"). The network adds it to every request to that host, so a plain `curl https://shopview.atlassian.net/rest/api/3/...` is already signed in as Bilal Muzamil. No cookies, no login, no value in the container.
- Check first: `curl -s https://shopview.atlassian.net/rest/api/3/myself` must return 200 and "Bilal Muzamil" (read 24 Dec; add/edit comments, attachments, edit ticket and move status all allowed on SV).
- For every Jira WRITE (comment, edit, attachment, label, status, new ticket) use this route: `build/testing-tools/jira_post_qa.py`, `jira_edit_comment.py`, `jira_to_status.py`, or curl. They work without `/tmp/atlassian/cookies.txt`.
- Use the `mcp__Atlassian_MCP__*` connector for reading only. QA lead, 24 Dec: Jira comments must go under his name, not Claude's.
- If it returns 401, the token expired or was removed: ask for it with the secure form (`request_credential`, host `shopview.atlassian.net`, type basic: Atlassian email + API token). Never in chat.

### §BU. Customer Portal with real customer logins and completed Stripe test payments (SV-12577, proven 24 Dec 2026)

- **Pressing Pay on Stripe's test checkout:** a scripted mouse click on **Pay** does nothing (no request, no error). Focus the button and press **Enter**: `await btn.focus(); await page.keyboard.press('Enter')`. This replaces the 21 Dec note "treat completing a Stripe charge as not available". Card fields sit in the frame `js.stripe.com/v3/elements-inner-*`; country United States + ZIP 94107.
- **Browser:** launch Chromium with `proxy: HTTPS_PROXY` + `--ignore-certificate-errors`; no bridge needed for the portal or Stripe.
- **A customer login:** `POST /api/contacts/create {company_id, first_name, last_name, email}` then `POST /api/contacts/change {id, contact_id, company_id, ..., has_portal_access:true}`. The invitation mail arrives in seconds; open `/invite/<token>`, **Accept Invitation**, type the password twice, press Enter. A second company for the same person: open its link while signed in and accept.
- **A new shop admin:** `POST /api/iam/create` (Admin role) → mail link → `POST /api/confirm-invitation?<query>` → `/api/login` → `/api/token` → portal `/sso-login`; accept a contact invitation with the same email to make that admin a contact too.
- **An opened but unpaid checkout blocks the invoice** ("A payment is already in progress") until **Cancel Payment**. Never open a checkout you won't finish on an invoice you need.
- **Picking who a payment is for:** the "Select customer" list is plain `div[tabindex="0"]` rows, not options.
- **Leak check for any login:** open `/payments/<id>/receipt` for every payment id as every login; 200 = can open, 404 = can't. Scripts: `build/sv12577-portal-wrong-login-2026-12-24/scripts/`.
- **Invoices by API:** `POST /api/work-orders/{id}/lines/create-from-canned-line`, `change-mileage` (text value), `lines/change-story`, `lines/change-status`, `change-status`, `invoices/create` (`scripts/inv.py`, about 5 s each, 5 at a time). `curl` needs `-g` when the address has `[ ]`.
- **Card reader in test mode:** Settings: Point of Sale → location → **Register Simulate** → code `simulated-wpe`. Then invoice → **Pay at Terminal** → Continue → pick the reader → **Send to Terminal** (the card is presented by itself). Stripe's test mode DECLINES amounts ending in .05, so use another invoice before calling it a failure.
- **Portal deposit:** Deposits → Collect Deposit → pick the work order → amount → Continue online → Continue to checkout. The work order must not be invoiced yet.

### §BV. Portal extras: refunds need balance, several invoices, portal staff access, ShopView staff on production (SV-12577, proven 24 Dec 2026)
- **Refund button greyed out in the portal:** the Payments page shows "Available balance for refunds: $0.00". Pay an invoice with test card `4000 0000 0000 0077` (money is available at once), then refund: row icon **Issue Refund** -> Continue -> **Confirm Refund**.
- **Pay several invoices together (staff):** the check boxes only appear after filtering to one customer: `/invoices?customerId[0]=<company id>`; tick, then Pay Online / Pay at Terminal.
- **Leave an unpaid checkout:** Cancel Payment -> **Expire Checkout**.
- **Who sees a payment:** open `/payments/<id>/receipt` for every id on every login (200 opens, 404 refused). Also test with another customer's email typed on the Stripe page.
- **Portal staff access is only added at sign-in and never removed** (SV-14855): deactivating or deleting staff in ShopView leaves it.
- **New staff member by API:** `POST /api/iam/create {email, first_name, last_name, role_id, departments:[id], workplace_id}`; department ids from `GET /api/departments?workplace_id=`. An empty department gives 500. The invitation link is only in the mail's HTML. Find the person with `GET /api/staff?search=`.
- **Deactivate on screen:** Settings -> Staff -> pencil at the row's end -> **Deactivate Account** (no second question for a plain user). **Delete** is refused once the person has task history.
- One admin login at a time on production: a browser sign-in ends the API session (`session_expired`).

### §BW — Portal payments on STAGING (proven 24 Dec 2026, SV-12577)
- Sign-in needs only a fresh `sv_sso_session`; then `quick-login` admin. A new staff admin: §BU/§BV steps with cookie domain `.staging.shopview.com`.
- Staging Heavy Duty is on Stripe test mode (one shared Canadian account, bank payments off). Service lines: `GET /api/work-orders/canned-lines?limit=100` (pick `total_parts` 0).
- **Every payment and refund there also mails the shop's notification list, which holds colleagues' addresses** (portal: Settings: Payments > Payment Notifications). Keep test payments few and tell the QA lead.
- After a card reader payment the invoice says Unpaid for a few seconds, then Paid: re-read before calling it a fault.
- After a contact's email changes, the old login's first page can still show the old list for a moment: reload before judging.
- Jira picture: always give `width` AND `height` in `!file.png|width=W,height=H!`; with width alone it was stored 183 high and squashed.
- **Own US shop for bank payments (ACH) or Stripe per location** (the shared shop is Canadian, bank payments are blocked for it, and the per-location switch is permanent): §BO register → `/api/confirm-invitation` → `/api/workplaces/create` (country US) → **`/api/workplaces/change` with a `tax` object** (without it work order create and `/api/workplaces` give 500) → feature ShopPay: `POST /api/organization/feature-flags` with `Authorization: Bearer <POST /api/token>` of the staging admin (cookie alone = 404; send the shop's own full list) → portal picks it up within 10 minutes → Settings: Payments → Enable payments. **Stripe's test form has a human check: ask a person.** Per-location switch: STAGING portal Team Tools is `https://staging.teamtools.portal.shopview.com/` (Google sign-in, pre-authorized accounts); the link in Confluence 887521306 has no "staging" in it, treat it as live. Connect the first Stripe account and test ACH before switching.
- Priced line without a service line: `POST /api/work-orders/lines/create {work_order_id, line_name, lineName, name, is_diagnosis:false, is_authorized_to_repair:true, is_parts_required_are_authorized:true, labour_type_id, time_estimate:<minutes>, tech_time, status:'authorized'}`.
- **Pay by bank (ACH) on the portal:** in the pay dialog click **Bank**, then on Stripe fill the name, pick **Test (Non-OAuth)** → Agree → *Success* is already ticked (don't click it) → Connect account → Finish without saving → Continue to ShopView Inc sandbox → Pay. Clears in about a minute. Script: `build/sv12577-portal-wrong-login-2026-12-24/scripts/ach.mjs`. A checkout left open blocks the invoice ("A payment is already in progress"): use a fresh invoice for each try.
- **Portal location for the shop's login follows ShopView:** change location in ShopView (`/api/iam/change-location`), then sign in to the portal again. The portal's own menu lists only the current one.
- **Is the invoice Paid in ShopView after a portal payment:** check `status: paid` in `GET /api/work-orders`.

### §BX — Portal saved cards, and Bill To test jobs on staging and production (proven 28 Dec 2026, SV-14883 / SV-14735)
- **Portal customer login after the session ends:** plain email + password on `/login` works, no staging cookie needed (`li.mjs`). The shop's own login needs a fresh `sv_sso_session`, then `/api/login`, `/api/iam/change-location`, `/api/token`, portal `/sso-login`. Keep one saved session per location so both can be open at once (`us14.py`).
- **Shop picks a contact on Payment Methods:** click **Select Contact**, type the first name, click the exact name.
- **Which saved cards an invoice offers:** on Stripe's page click **See more**. Put a card brand at only one location (Amex 3782 822463 10005, Discover 6011 1111 1111 1117) so a wrong location is obvious.
- **Declined card on the save form:** 4000 0000 0000 0002.
- **Portal log (payments and cards):** Team Tools > **Audit Logs**; ask the developer, we have no access.
- **An empty work order opens New Line by itself, an empty part sale opens Add Part.** Add a line by API first, or close it with `button_close_dialog` (Escape doesn't close it).
- **Bill To by API:** `POST /api/work-orders/change-bill-to {work_order_id, bill_to_company_id|null}`; customer default `POST /api/customers/{id}/default-bill-to {default_bill_to_company_id}`; search `GET /api/customers/bill-to-options?search=`; one-off Ship To `POST /api/work-orders/{id}/ship-to {mode:'one_off', name, address_1, city, state_or_province, postal_code, country_code, company_id}`.
- **Invoiced part sale with no parts:** `POST /api/part-sales` → status approved → complete → `invoices/create` works (ends as Paid at $0). Reverse: `POST /api/invoices/reverse-invoice {id}`.
- **Same jobs on staging and production in under a minute:** `build/sv14735-bill-to-capitals-2026-12-28/scripts/seed.py staging|prod`.
- **Film a small field:** record at 1280x800, crop to 800x500 with ffmpeg and scale back, then `finish_recording.py`; move the caption into the crop.
- **Post to Jira with the saved token:** `build/testing-tools/jira_post_token.py <KEY> <comment.txt> <staging build> <files...>` (build check, uploads, posts, reads back).
- **Powertools test plans:** the key is an environment network secret, so plain `curl https://powertools.shopview.com/api/v1/test-plans/<uuid>` works with no header. Deposit on a work order by API: `POST /api/deposits {work_order_id, amount, payment_method:'CASH', deposit_date}` (locks Bill To).

### §BY — New ShopCoach chat: open it, send, change the plan, Add, and test it as other people (proven 28 Dec 2026, staging) [SHOPCOACH SKILL ONLY]
- Open: `/workorders/{id}/lines?chat={id}` or `button_shopcoach_chat`. Message box `input_shopcoach_composer_text` (Enter sends); an empty Lines tab has its own box behind the chat, so pick the VISIBLE one inside `shopcoach_chat_page`. Building carries on if you leave.
- Plan ids: `shopcoach_plan_line_{n}_name|_tick|_hours|_tech_time|_approve_on_add|_remove`, `shopcoach_plan_add`, `shopcoach_plan_bar`. Hours and quantities are buttons that turn into boxes when clicked.
- After Add, "Show on the work order" needs 4-8 s before parts and total hours show. Wait before calling anything missing.
- Who has what: quick-login Tech can write but sees no prices (use for price checks). Sales Rep, Office and Time Clock lack the permission. Feature switches: `ShopCoach`, `ShopCoachStory`, `ShopCoachWOReview`, `ShopCoachLineBuilderChat` (list per shop: `GET /api/organization/feature-flags?organization_id=`).
- Sign in on staging as a real person: `qa-session.mjs` `open({env:'staging', user, pw, cookies WITHOUT PHPSESSID})`. New user: `iam/create` + `forgot-password` + link from the plus-alias mailbox. Find a new role with `pagination[rowsPerPage]=1000` (the default list stops at 100).
- Never `git grep origin/develop` on the ShopView clone: it downloads every file one by one. Use `git ls-tree` then `git show` one file.
- **Slack as the QA lead, without the connector:** plain `curl` to `https://slack.com/api/` works with no header (network secret); `auth.test` must say `bilalmuzamil`. Read a thread: `conversations.replies?channel=&ts=`; reply: `chat.postMessage {channel, thread_ts, text}`. Read the thread before posting.


**ShopCoach chat, more (28 Dec 2026).** Known problems not to file: SV-13804 comment 83976. Switched-off extras: SV-13883. V1 requirements: Confluence 1098055683. File a bug with `build/testing-tools/shopcoach_bug.py bug.json` (list duplicates first, then `--go`; it posts only the link). Ids: guess chip `shopcoach_assumed_{line}_q1`, its choices `_option_0`, `_other`, `_other_text`; question `shopcoach_question_answer_0`, `_best_guess`, `_dont_build`; part `shopcoach_part_add_{n}`, `input_shopcoach_part_name_{n}`, `input_shopcoach_part_add_quantity_{n}`; review window opens by clicking the hours in `shopcoach_plan_bar`. The plan as data: `GET /api/shopcoach/work-orders/{id}/thread`; saved lines: `GET /api/work-orders/lines/{id}` (`time_estimate`, `tech_time` in minutes, `part_number`). Work order status: `POST /api/work-orders/change-status {id, status}`. Customer labor rate: customer page, pencil beside the name, *Default Labor Rate*.

**Get into another shop on staging (Test 001, AB, any), 28 Dec 2026:** Team Tools (staging.teamtools.shopview.com/nova) > Clients > the shop > Staff > Impersonate User. By script: `GET /nova-api/clients?search=`, `GET /nova-api/staff?viaResource=clients&viaResourceId=<id>&viaRelationship=users&relationshipType=hasMany`, then `POST /nova-api/staff/action?action=impersonate-user` (field `resources`, header X-XSRF-TOKEN) returns `https://app.staging.shopview.com/impersonate-user/<user id>`. Open that in a browser signed in with its own quick login as Admin; the orange "Account Access Mode" bar shows. Needs the Team Tools cookies (/tmp only). ShopCoach switches are shown on the client page.
**Change the truck or customer on a work order:** the two-arrows icon shows on hover (`vehicle_card_change_action`, `customer_card_change_action`), then `change_asset_vehicle_select` / `change_customer_customer_select`, `button_confirm_dialog`; request `POST /api/work-orders/{id}/vehicle-switch {vehicleId}`.
**"Live updates don't work": prove it isn't the test browser, 28 Dec 2026:** the app listens to `https://mercure.staging.shopview.com/.well-known/mercure?topic=...&authorization=...` (one per area). Copy that request, open it with `curl -N` while another screen makes a change, and also send header `Last-Event-ID: earliest` to get stored past events. Compare with the notifications topic, which always has some. No events on one topic only = the server isn't sending them. `build/atlassian-login/bridge.mjs` held back all live streams until 28 Dec 2026; now fixed. Restart old bridges, then confirm any live event reaches the page (wrap `EventSource` in an init script and log messages).
**ShopCoach checks that need set-up:** history only counts when the past line is *complete*; age time bands are under 5 / 5-9 / 10-24 / 25+ years = 0 / 15 / 25 / 30 % (set the vehicle year); inspection path = line three dots > Add inspection > Not OK + note > Submit & Generate Report > Build lines > This work order > Add Lines (`/api/inspections/<id>/build/draft`, `/build/commit`).

### §BZ — Production sign-in page, one standing browser, and Staging against Production side by side (proven 28 Dec 2026)
- **Production sign-in changed about 28 Dec 2026:** the boxes are now `login_email_input`, `login_password_input`, button `login_submit_button`. Scripts using the old ids just hang. `qa-session.mjs` tries both.
- **One standing browser per site instead of signing in for every check:** `build/testing-tools/standing_browser.mjs staging 7101` / `prod 7102` (needs the session helpers `rg.mjs`, `cl.mjs`, copies in `build/shopcoach-chat-staging-2026-12-28/scripts/`). Send it JavaScript with curl; the helper `x.sh s|p|b` sends to Staging, Production or both and prints them together. A check drops from about 30 s to about 5 s.
- **Useful ids:** tabs `link_lines_tab`, `link_part_requests_tab` (Parts tab address is `/part-requests`), `link_notes_tab`; line checkbox shows only on hover (`line_checkbox_*`), then `button_bulk_more` > Split work order; Save buttons in New Line: `button_save_close`, `button_save_add_line`, `button_save_add_part`; role editor `/administration/roles-permissions/{id}/edit`, pencil in the row, `reset_template_edit`, `wosetting_shopcoachlinebuilder`.
- **Part status:** `PATCH /api/inventory/parts/status {partIds or part_ids:[...], status:"inactive"|"active"}`.
- **Order and receive from the Parts tab:** fill `input_part_number_*`, `input_cost_*`, `select_vendor_*`, approve the line, `button_part_request_action` (Order, then Receive), tick Select All, `input_invoice_number_*`, `button_receive_vendor_*`.
- **Production opens New Line by itself on an empty work order;** Staging shows the ShopCoach start card there.
- **Find where a merge can break old behaviour:** `git diff --diff-filter=MD <merge>^1 <merge>` and read only the removed lines of existing screens first.

### §CA — ShopCoach full-coverage helpers (proven 28 Dec 2026, Staging) [SHOPCOACH SKILL ONLY]
Scripts are in `build/shopcoach-chat-staging-2026-12-28/scripts/`.
- **Many chats at once, no browser:** `say.py '[[k,"message 1","message 2"],…]'` sends messages by API to several orders in parallel; `sh.py k…` prints chat and plan. Keep a run to 4 chats of 1–2 messages (about a minute).
- **Read a plan:** `GET /api/shopcoach/work-orders/{id}/thread` → `plans[].proposal.lines[]` (name, `description` = what the customer reads, estimate, `tech_time_hours`, `parts[].selected`) and `plans[].added.lines[]` (plan line → saved `line_id`, number). `cmpr3.py` compares every added line and part with the work order.
- **Internal / no-charge order:** `POST /api/work-orders/create` with an internal customer gives an internal order; `no_charge:true, no_charge_category_key:'goodwill'` gives a no-charge one. Categories: `GET /api/internal-work-orders/categories/options?list=internal|no_charge`. $0.00 on these is normal.
- **Past job for history checks:** create the line, `change-status` authorized → `change-story` → `change-status` complete, then a new order on the same truck (`hx.py`).
- **Approval off for the shop:** organization setting `autoApproveLines`; send the whole settings object, put it back in a `finally` (`aa.py`).
- **Act as another user:** `/impersonate-user/<user_id>`; on Production press Exit first, and only one sign-in per user works at a time (a script sign-in throws the browser out).
- **Printed estimate as text:** `POST /api/work-orders/invoices/estimate {work_order_id, type:'html', isEstimate:1, includeDeclined:0, issueDate, dueDate, historyEvent:null}`. Read it after Add: descriptions are printed there.
- **Mention bell:** type `@Adm` slowly in a note, wait for the list, Enter.
- **Payment method list:** items are not `.q-item`; click by position.
- **Is the ShopCoach events secret set?** Signed in, `POST /api/shopcoach/events {}`: 503 = missing, 401 "Invalid signature" = set. Then `lis.py` listens to one chat (`GET /api/shopcoach/work-orders/{id}/live` gives the address), `ctl.py` is the control, `lv.mjs <order> tech|adv` is the two-person check (make `/tmp/qaL<who>` first).

### §CB — Customer Portal: two shops, staff on/off, estimates and requests by script (proven 28 Dec 2026, Staging)
Helpers: `build/sv14855-portal-staff-access-2026-12-28/scripts/` (`kit.py` signs in to ShopView and the portal; `act.py` staff on/off/delete; `role.py` portal permission; `acc.py` a contact's portal access; `sweep.py` staff-only addresses).
- **Open the portal as staff:** ShopView `POST /api/token {}`, then portal `POST /sso-login` with that Bearer token. Permission on the role = `customerPortalPageAccess`.
- **Read a portal page's data:** `<script data-page="app" type="application/json">`. **Switch shop:** `POST /clients/select {client_id}`.
- **Join from an invite:** `POST /register {token,email,password,password_confirmation}`; a second shop's invite while signed in: `POST /invite/accept {token}`.
- **Staff on/off:** `POST /api/iam/change-status {id: user_id}` (a toggle, read the state after). Delete: `DELETE /api/staff/{staff_id}`. New department: `POST /api/organization/department/create {name, workplace_id, enable_time_clock:false, display_on_schedule:false}`.
- **Send an estimate to the portal:** line status `authorization_required` (not "pending"), then `POST /api/work-orders/approvals/create-approval-request {workOrderId, approvalRequestLines:[{lineId,cost}]}`.
- **New service request on screen:** the date box is a calendar (`#serviceDate`, then `.flatpickr-day`); draw the signature in the middle of the box.
- **Is the fix on this site?** the page list `/build/manifest.json` names every page (SV-14903 = `WrongShop`).
- **The portal has its own Team Tools:** staging.teamtools.portal.shopview.com, separate Google sign-in from staging.teamtools.shopview.com. Impersonating a portal user is only there, and needs the permission "Can Impersonate" on your user (Nemanja Djuric and Viktoria Videnovic can grant it). Ask for the sign-in AND the permission at the START.
- After a sign-out test, wait: it takes about 1.5 s after the click.
- **Production roles page:** `/administration/roles-permissions`; staff `/administration/staff` (row pencil, Role, Save & Close). Production and Staging sign a person out at the first click after their role changes.

### §CC — Can't reach a screen? Run the real code on a test copy (proven 29 Dec 2026, Customer Portal)
For a check behind a permission or sign-in nobody can give right now. It is a second-best: say in the ticket that it wasn't done on Staging.
1. `git archive HEAD | tar x` into scratch, never inside the cloned repo. Portal: PHP 8.5 from the ondrej PPA (Launchpad is reachable), `composer install --no-scripts` after removing `laravel/nova` from composer.json and composer.lock.
2. Paid package missing: preload `nova_stub.php` (`php8.5 -d auto_prepend_file=...`), drop its provider from bootstrap/providers.php, add a migration for its `action_events` table. Files: `build/sv14855-portal-staff-access-2026-12-28/local-run/`.
3. Run the project's own tests for the area with `vendor/bin/pest`, then an own test that prints what a person would see at each step.
4. **Always run the same own test on the code before the fix.** If it doesn't fail there, it proves nothing.
5. CI results of a commit: `gh api repos/<owner>/<repo>/commits/<sha>/check-runs`.
Never copy the private code into this public repository.

### §CD — Re-checking ShopCoach fixes on a QA site against Staging (proven 29 Dec 2026) [SHOPCOACH SKILL ONLY]
- One tool drives both sites: `build/shopcoach-chat-staging-2026-12-28/recheck-2026-12-29/scripts/qs.py <qa|st>` makes orders and chats, `st.py` prints each plan (hours, ticked, waits), `ans3.mjs <site> <tag> <0|1> <keys>` clicks the answer on screen (`shopcoach_question_answer_N`), `guess.mjs` types hours then changes a guess.
- The QA site sleeps mid-run. If a screen check finds nothing, look at the screenshot first (it may show "Environment Sleeping"); wake it with the toggleQaEnv call and run again. Open one page at a time after the chats finish; wait up to 25 s for the button.
- A failed message: answer the send request with status 500 in the browser (`route.fulfill`), as a follow-up in an existing chat. Say in the comment that it was done on purpose.
- Same request, several work orders: ShopCoach asks or doesn't ask at random, and one wording can fail while others pass. Try at least 3 different jobs, 3 times each, before saying a ShopCoach fix works.

### §CE — Taxes, Ship To and "can this tax be deleted" by API (proven 29 Dec 2026, Staging)
- All taxes: `GET /api/taxes?pagination[rowsPerPage]=5000` (any other paging key silently stops at 100). `isDeletable` = the trash icon in Settings > Taxes.
- Work order tax: `POST /api/work-orders/{id}/tax {"tax":{"id":<taxId>}}`; `{}` clears. A body without `tax` answers 200 and changes nothing.
- Ship To: `POST /api/work-orders/{id}/ship-to {mode:'saved', ship_to_address_id}` · `{mode:'customer'}` · one-off with `tax_id`. Saved address: `POST /api/customers/{id}/ship-to-addresses` and `/{addr}/change` (`update_open_document_ids:[..]` = "Update All"). Default: `POST /api/customers/{id}/default-ship-to {default_ship_to_address_id}`.
- Customer tax: `customers/change` with `tax:{id}` or null. Vendor: `POST /api/parts-catalogue/change-vendor {vendor_id, tax_id, credit_term, credit_limit, name}` (sends to QuickBooks, 1.5 s extra on Staging). Change customer: `POST /api/work-orders/change-customer {work_order_id, company_id, customer_id}`.
- Tax dates: public API `GET /api/v1/taxes/{id}` -> `updated_at`; customer tax `PATCH /api/v1/customers/{id} {tax_id}`.
- Moving a default tax: do it in the second Staging test company, never in the shared one.
- Film captions: `window.__qaCaption('')` before a page change (the text is remembered across pages); set `transform:none` to move the box off the field being shown; wait 3 s before closing or the end is missing.

### §CF — ShopCoach: check for duplicates over the full ticket texts, and batch real advisor messages (proven 29 Dec 2026) [SHOPCOACH SKILL ONLY]
- **Duplicate check:** `build/shopcoach-chat-staging-2026-12-28/round7/pull.py` saves the text and comments of every ShopCoach ticket (about 250) to `/tmp/coach/dup/all.txt`; `dup.sh "word|other word"` lists the tickets that contain it with the matching line. Search by the symptom in several wordings, run `pull.py` again just before filing (other testers file every hour), then `shopcoach_bug.py x.json` without `--go`.
- **Many messages at once:** `go.py batch.json` = `{"name":{"m":["first message","follow-up"]}}`, one new truck and work order each, 6 to 8 at a time (about a minute). It stops if a name was used before: a reused name sends the message into the old chat and the result is worthless. `qn.py name…` prints lines, descriptions and parts; `sv2.py name…` prints what was saved after Add.
- **Always read `description`:** the plan on screen doesn't show it, only Details does, and the customer reads it on the estimate (Finance tab). SV-15190 and SV-15195 were both found there.
- **The builder's own rules** are in ShopView/shopview-shopcoach, `app/Services/Assistants/LineBuilderV2Assistant.php` around line 4607 (names, descriptions, actions): quote them as the expected result.
- **Past job with a cored part:** make-request with `inventory_part_id` and `core_charge`, `authorized`, pick, `change-story`, `complete`; then ask for the same job on a new order for the same truck.
- **Fastest way to find ShopCoach bugs: run its word rules here, then confirm on Staging.** `git -C <clone> archive origin/develop app | tar -x -C /tmp/coach/src`, then `require 'round7/rule-harness.php'` (stub classes; `call($object,$reflection,'method',…)` runs a private method). Feed everyday sentences to one rule (counts, names, matching, answers), send the suspects on new work orders, and file only what happens there. Found SV-15200, 15203, 15204, 15208, 15210, 15211 this way. Never copy ShopView code into this repository.
- **Lines typed by hand first, then a chat:** `round7/gol.py`; **a completed past job on the truck:** `round7/goh.py` (a line needs a tech story before it can be completed).
- **Check the arithmetic of every changed hour** (before, asked for, after) and open Details: SV-15213 showed only there why 7 h + 25% became 10.25 h.

### §CG. Create a truck by API with everything filled in (29 Dec 2026)
`POST /api/vehicles/create {company_id, customer_id, unit, year, maker_name, model_name, engine, mileage, vin}`. Unknown fields such as `make` and `model` are ignored without an error. Read back `GET /api/work-orders/view/<id>` → `work_order.vehicle` (`maker_name`, `model_name`, `engine`).

## §CH Verifying fixes: stocked parts, technicians, search box, Jira fields (proven 30 Dec 2026)
- **Create a stocked part by API:** `POST /api/inventory/parts/create {part_number, description, category_id, quantity, cost, sell_price, tags:["ZZTAGA"], bins:[{id,quantity,isDefault}]}` (the old add-catalogue-part route is gone). Library-only at one location = stock it at another location. More than 6 at once can answer 401: list what exists and fill the gaps.
- **List parts by page with curl:** write `pagination%5BrowsPerPage%5D=100&pagination%5Bpage%5D=2`; plain square brackets make curl return nothing.
- **Work order line by API:** `POST /api/work-orders/lines/create {work_order_id, lineName, is_diagnosis, is_authorized_to_repair, is_parts_required_are_authorized, status, labour_type_id, time_estimate, tech_time (minutes), assigned_techs, tech_assigned_id}`. With technicians, send `tech_assigned_id` (the first one) too, as the New Line window does.
- **Complete a line on screen:** Complete, tech story, Next, Mileage, "Complete All Lines".
- **Staff:** Administration > Staff, `page_search_toggle`, `staff_edit_button`, `toggle_time_clock` then `toggle_technician`, `button_save_staff`, `button_delete_staff` (second confirm `button_confirm_dialog`).
- **Add Part list:** `button_add_part`, `select_inline_part_number`, list `.part-select__popup`, rows `select_option_workorder_part_*`, line under the list `text_part_select_more_results`.
- **Top search box:** Ctrl+K, results are `.q-dialog [role=option]`, highlighted text is `mark`.
- **Jira:** QA Assignee (`customfield_10385`) is a LIST: `[{"accountId": "..."}]`; one wrong field makes the whole update fail, the label too. From Open: Ready to Fix > In Progress > Code Review > Ready for QA > TESTING QA > QA Complete > Ready for Production > Done.
- **Boxing a pale badge or chip:** pass `{'ink':False}` for that mark and crop inside the list or window, not across the lines behind it.

### §CI — Test technicians on a shared line, and deleting one (proven on Production 30 Dec 2026)
- Customer by API: `POST /api/customers/create {name}` → `company_id` (`/api/companies/create` does not exist).
- Technician: `POST /api/iam/create` (example.com address), then `POST /api/staff/{staff_id}/change` with `technician:true, clockable:true`. Compare the role with its template first.
- Two technicians on a line on screen: New Line → `select_line_canned_line` type a title, Tab → `select_line_roster_add_technician` type the name, pick, repeat → `button_save_close`.
- Delete: Staff → `page_search_toggle` → pencil `staff_edit_button` → `button_delete_staff` + confirm. A technician with clocked or finished work can't be deleted.
- The Lines tab writes "Deleted user" only when the line has more than one labor row; alone it says "Unassigned". Scripts: build/verify-fixes-2026-12-30/follow-ups/.

## §CI. The purchase order PDF (SV-8736 / SV-15359, 30 Dec 2026)
Parts → Purchase Orders → click the order's row → next to the vendor name three small blue icons: **download** (`data-test-id="button_download_purchase_order_pdf"`), email, print. The PDF downloads as `Order___<shop>.pdf`; read it with `pdftotext -layout`. A half-received order's PDF lists only the parts still to receive.
