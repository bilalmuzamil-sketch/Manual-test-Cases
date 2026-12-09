<!--
SHARED BY THE QA LEAD ON 2026-12-09, saved VERBATIM below the line (his text, not edited).
Read it as FACTS about sign-in and QuickBooks (Rule 114: facts may be shared, rules may not).
Notes added by this session (2026-12-09), outside his text:
  * The four tools it names (signin_check.mjs, qb_link_map.mjs, build/bill-to/b05_qb_pick.mjs,
    build/bill-to/b14_qb_host_invoices.mjs) and their helper build/credit-terms/run66/qblib.mjs were
    COPIED into this branch on 2026-12-09 from claude/test-execution-defects-cdrjsq (commit 7c5df9e4).
    How to fetch them again: build/APP-ACTIONS-PLAYBOOK.md §T.
  * IN THIS COPY: build/testing-tools/qa-branch-boot.mjs (bootOrigin), staging-admin.mjs, ensure_bridge.sh.
  * "Rule 138", "L0758", "L0746" below are another copy's numbering. The instructions in this note come
    from the QA lead himself, and are followed as his instructions, not as that copy's rules.
  * Every value here is dated 9 Dec 2026; QA hostnames get redeployed, so re-measure before relying on a row.
-->

## QUICKBOOKS — the QA lead's sandbox companies and which ShopView site each one serves (proven 2026-12-09)

# SIGN-IN QUICK GUIDE — QA sites and Staging, ShopView and QuickBooks (all proven live 9 Dec 2026)

QA lead, 9 Dec 2026: *"I want you to be fully equipped about staging sign in and QA sign in whenever needed … so that the next time we do not have to waste time."* **Start here; nothing below needs re-discovering.**

### 0 · The two commands (run these first, ~1–3 minutes)

```
node build/testing-tools/signin_check.mjs /tmp/qa-cookies/<x>-sso.txt      # which ShopView sign-ins work now (Staging, qb, qb1, qb2; EXTRA=sv12345 adds a branch)
node build/testing-tools/qb_link_map.mjs  /tmp/qa-cookies/<x>-sso.txt      # every location: country · linked to QuickBooks? · newest invoices · company by the QA lead's rule
```
`<x>-sso.txt` holds one line `sv_sso_session=…` (in `/tmp` only, `chmod 600`, never committed). Exit 0 from `signin_check` = Staging admin sign-in works.

### 1 · ShopView sign-in — ONE cookie opens everything

- **Any live `sv_sso_session` opens Staging AND every `*.qa.shopview.com` site** through the dev quick-login — a QA-site export works on Staging and a Staging export works on QA (proved 9 Dec: Staging admin 62 perms / tech 6; qb, qb1, qb2 admin 43 / tech 6). No `PHPSESSID`, no `cf_clearance` needed; with no cookie at all the answer is 401.
- **Lifetime: under ~2.5 days.** The 7 Dec 03:44 export was dead (401) on 9 Dec; the 9 Dec 08:20 one was alive at 19:30. When `signin_check` fails, ask the QA lead for a fresh export (Rule 138 — give him the address: https://app.staging.shopview.com/login or https://qb1.qa.shopview.com/login) with just the `sv_sso_session` value.
- **Browser (UI) sign-in:** `bootOrigin({ app, apiHost, ssoFile, route, key })` from `build/testing-tools/qa-branch-boot.mjs` — works for Staging (`app: https://app.staging.shopview.com`, `apiHost: api.staging.shopview.com`) and any QA site. Needs the bridge first: `source build/testing-tools/ensure_bridge.sh`. ~15 s; a sleeping QA site can take ~2 minutes to wake (qb did, 123 s) — not a failure.
- **Script (API) sign-in:** POST `https://<api>/api/quick-login` `{"key":"admin"|"tech"}` with `Cookie: sv_sso_session=…` → `PHPSESSID` in Set-Cookie; then call with both cookies. Staging helper `build/testing-tools/staging-admin.mjs` (`login()`, `changeLocation()`, `api()`; reads `/tmp/cln/cookies.json`).
- **A QA hostname serves whichever branch is deployed; its API host is `sv<branch>api.qa.shopview.com`** (no dot before `api`). On 9 Dec: **qb → sv13884api · qb1 → sv12289api · qb2 → sv13102api**. Read it fresh (`signin_check` does), never from memory. New invoices on a branch are numbered **S<branch>-… / P<branch>-…**, so an invoice prefix in QuickBooks tells you which branch sent it.
- **QA sites are copies of Staging data with renamed locations — the location IDs are the same:** `b3c8c820` = Staging Heavy Duty - 9919 = "South Dallas Service Center" on the QA sites; `f8a8b802` = Staging Lethbridge - 4310 = "Fort Worth Fleet Center". Their old invoices (S2-…, S3-…) are Staging's numbers.
- Judge identity by `template_slug` + permission count, never `role.name` (playbook §A).

### 2 · QuickBooks sign-in — two hosts, one Intuit login (the QA lead's)

| Host | Companies his login reaches | Used by |
|---|---|---|
| **`sandbox.qbo.intuit.com`** (sandbox) | QA 1 CA · QA 1 US · QA 2 CA · QA 2 US · Sandbox Company US f5a8 · **STAGING Canada** | **QA sites AND Staging** |
| `qbo.intuit.com` (regular) | **CAN Staging** (9341453626401695) · **US staging** (9341454571970178) | **NOT Staging today** — they hold invoices S333-, SV01-, S747-, PV01- / S1-2xxx, P1-… that exist on no Staging location (all 9 Staging locations paged, 9 Dec). Some other ShopView environment; not needed for QA or Staging testing |

- **Answer to the QA lead's "Staging uses regular qbo.intuit.com" (9 Dec): measured — Staging Heavy Duty's invoices are in the SANDBOX "STAGING Canada"**, not in either regular company. Use the sandbox host for Staging.
- **Session:** his cookie export (`/tmp/intuit/*.json`, `chmod 600`). No password is ever typed; never retry an Intuit password, never bypass a CAPTCHA (L0758).
- **Switching company:** `https://<host>/login?deeplinkcompanyid=1` (an invalid id) shows **"Choose your company"** → click the name. Scripts: `build/bill-to/b05_qb_pick.mjs` (customers) and `build/bill-to/b14_qb_host_invoices.mjs` (`HOST=qbo|sandbox`, `PICK=`, `WHICH=`, `PFX=` invoice prefixes → numbers + amounts). The sandbox gear menu has no "Switch company" and `/app/switchCompany` answers "not authorized".
- **Always start from the NEWEST saved session** (`ls -t /tmp/intuit/qb-billto-*.json | head -1`): using a company moves his session on, and an older file then lands on "Let's get you in to QuickBooks". The newest file works for both hosts.
- Customers list: its own search box is `input[placeholder="Search"]` (last visible); the top bar search does not filter it.
- QuickBooks pages show his name ("Welcome, …") and email — never commit their screenshots or raw text (public repo). Scripts redact `Welcome, …!` and emails.

### 3 · Which QuickBooks company each location uses (9 Dec 2026)

**🟥 QA lead's rule (9 Dec 2026) — apply first, then prove:**
- QA sites: `qb` → QA US / QA CA · `qb1` → QA 1 US / QA 1 CA · `qb2` → QA 2 US / QA 2 CA, **chosen by the location's real country** (`country_code` from `/api/staff/my-workplaces`) — the name misleads ("Fort Worth", "South Dallas" are **CA**).
- Never assume a ticket-specific QA branch has QuickBooks — use the QB-enabled hostname from the handoff.
- Staging: Heavy Duty - 9919 → STAGING Canada; any other Staging location → confirm first, never assume.
- Wrong company open ⇒ switch; company not listed ⇒ report the access gap, never substitute.
- "Connected" proves a connection, not which company.
- Uncertain ⇒ match an **already-exported** record (number + date + amount). **Never disconnect, reconnect or export a new record just to identify.** Customer names alone are weak (Intuit sample names repeat, L0746).
- **Before running any case, report: hostname · location · QuickBooks company · documented or independently verified.**

| Site · location (id) | Country | Linked? | QuickBooks company | How sure |
|---|---|---|---|---|
| **qb1** · Fort Worth Fleet Center (`f8a8b802`) | CA | yes | **QA 1 CA** (9341457601009222) | Rule + data: its distinctive customers (A & J Truck & Trailer Repair, Aberdeen Diesel Services LLC) have invoices S11401-17580…83 in QA 1 CA (an earlier qb1 branch). **No current qb1 invoice exported yet** — first QuickBooks sync test proves it |
| qb1 · South Dallas Service Center (`b3c8c820`) | CA | no | — | |
| **qb2** · US 2 Location (`14af58f0`) | US | yes | **QA 2 US** (9341457600987037) | **Proved:** P13102-436 $100.00 and S13102-19852 $135.00 in QA 2 US |
| **qb2** · South Dallas Service Center (`b3c8c820`) | CA | yes | **QA 2 CA** (9341457601005884) | **Proved:** S13102-17727 $1,956.21 in QA 2 CA |
| qb2 · US Location (`a04fc593`) | US | no (was linked before: P13102-435 $22.22 is in QA 2 US) | — | |
| qb2 · Fort Worth Fleet Center | CA | no | — | |
| qb · both locations | CA | **no** — nothing linked on qb (branch sv13884) on 9 Dec | — | |
| **Staging** · Staging Heavy Duty - 9919 (`b3c8c820`) | CA | yes (1,207 customers) | **STAGING Canada** (sandbox, 9341456794918254) | **Proved:** S2-42835 $316.05 (SBR E2E CO-MX3AXACBP19) and P2-2515 $105.00 match |
| Staging · QB Location (`25a0d576`) | CA | yes (51) | **not found** in any of the 8 companies (its invoices are SMQ123-…) | unproved — a company his login does not reach |
| Staging · US Location (`41369a91`) | US | yes (35, Intuit US sample names) | **not found** — current S4-43189… not in any company; STAGING Canada holds only old S4-6, S4-28, P4-7 | unproved |
| Staging · Las Goku (`de7760ad`) | US | yes (42) | probably **QA 2 US** — same distinctive customers (+ZZAUTOTEST QA11839 Plus, =1+1, 4 Star Truck Repair); no invoices to match | names only |
| Staging · Lethbridge - 4310, DVI Test, ZZAUTOTEST locations | — | no | — | |
| QuickBooks "Sandbox Company US f5a8" (9341457694439760) | — | — | linked to nothing seen (no invoices) — his developer sandbox | |

Re-measure with `qb_link_map.mjs` before relying on a row older than a week — branches are redeployed onto the QA hostnames and links change.
