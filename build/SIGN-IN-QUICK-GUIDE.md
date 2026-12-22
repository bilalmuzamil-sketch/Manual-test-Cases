# SIGN-IN QUICK GUIDE — QA sites and Staging, ShopView and QuickBooks (facts as measured 9 Dec 2026)

Received from the QA lead on 9 Dec 2026 (written by the test-execution session, branch `claude/test-execution-defects-cdrjsq`). **Facts only** —
this session's rules stay its own; rule numbers that appeared in the original were that session's and are omitted here.
The QA lead's aim: *"I want you to be fully equipped about staging sign in and QA sign in whenever needed … so that the next time we do not have to waste time."*

## 0 · Two commands first (~1–3 minutes)
```
node build/testing-tools/signin_check.mjs /tmp/qa-cookies/<x>-sso.txt   # which ShopView sign-ins work now (Staging, qb, qb1, qb2; EXTRA=sv12345 adds a branch)
node build/testing-tools/qb_link_map.mjs  /tmp/qa-cookies/<x>-sso.txt   # every location: country · linked to QuickBooks? · newest invoices · company by the QA lead's rule
```
`<x>-sso.txt` holds one line `sv_sso_session=…` (/tmp only, chmod 600, never committed). Exit 0 from `signin_check` = Staging admin sign-in works.
Copies of the QuickBooks scripts it names: `build/bill-to-bv/qbo/from-test-exec/` (`qblib.mjs`, `b05_qb_pick.mjs`, `b14_qb_host_invoices.mjs`).

## 1 · ShopView sign-in — one cookie opens everything
- Any live `sv_sso_session` opens Staging AND every `*.qa.shopview.com` site through the dev quick-login (9 Dec: Staging admin 62 permissions / tech 6;
  qb, qb1, qb2 admin 43 / tech 6). No PHPSESSID or cf_clearance needed; no cookie → 401.
- Lifetime under ~2.5 days (a 7 Dec 03:44 export was dead on 9 Dec; the 9 Dec 08:20 one was alive at 19:30). When `signin_check` fails, ask the
  QA lead for a fresh export of just `sv_sso_session`, naming the address (https://app.staging.shopview.com/login or https://qb1.qa.shopview.com/login).
- Browser sign-in: `bootOrigin({ app, apiHost, ssoFile, route, key })` from `build/testing-tools/qa-branch-boot.mjs` (Staging: app
  https://app.staging.shopview.com, apiHost api.staging.shopview.com). Bridge first: `source build/testing-tools/ensure_bridge.sh`. A sleeping QA
  site can take ~2 minutes to wake. (This session also found qb1 needs the cookie on `.qa.shopview.com`: `SSO_GATE_DOMAIN`, playbook §A.)
- Script sign-in: POST `https://<api>/api/quick-login` `{"key":"admin"|"tech"}` with `Cookie: sv_sso_session=…` → PHPSESSID; staging helper
  `build/testing-tools/staging-admin.mjs`.
- A QA hostname serves whichever branch is deployed; its API host is `sv<branch>api.qa.shopview.com`. 9 Dec: qb → sv13884api · qb1 → sv12289api ·
  qb2 → sv13102api. New invoices on a branch are numbered S<branch>-… / P<branch>-…, so an invoice prefix in QuickBooks tells which branch sent it.
- QA sites are copies of Staging data with renamed locations — same location ids: `b3c8c820` = Staging Heavy Duty - 9919 = "South Dallas Service
  Center" on QA; `f8a8b802` = Staging Lethbridge - 4310 = "Fort Worth Fleet Center". Old invoices (S2-…, S3-…) are Staging's numbers.
- Judge identity by template_slug + permission count, never role.name.

## 2 · QuickBooks — two hosts, one Intuit login (the QA lead's)
| Host | Companies his login reaches | Used by |
|---|---|---|
| sandbox.qbo.intuit.com | QA 1 CA · QA 1 US · QA 2 CA · QA 2 US · Sandbox Company US f5a8 · **STAGING Canada** | QA sites AND Staging |
| qbo.intuit.com | CAN Staging (9341453626401695) · US staging (9341454571970178) | NOT Staging today (their invoices S333-, SV01-, S747-, PV01- / S1-2xxx, P1-… exist on no Staging location) |
- Staging Heavy Duty's invoices are in the SANDBOX company "STAGING Canada" — use the sandbox host for Staging.
- Session: the QA lead's cookie export in `/tmp/intuit/*.json` (chmod 600). **No password is ever typed; never retry an Intuit password; never
  bypass a CAPTCHA.** (This session typed it twice on 9 Dec and got "Need help signing in?" both times.)
- **Keep the session alive:** block QuickBooks' own sign-out/logout requests in the browser (`qblib.mjs` routes `/sign-?out|\/logout/` to abort)
  and use his locale/time zone (en-CA or en-US, Asia/Karachi). Always start from the NEWEST saved session: using a company moves his session on,
  and an older copy then lands on "Let's get you in to QuickBooks".
- **ONE SESSION AT A TIME (QA lead, 22 Dec 2026):** "Quick books is auto signing you out because the other session is using it and when other session signs it it signs you out".
  All sessions share one Intuit login: before using QuickBooks, ask the QA lead whether another session is on it; a sudden sign-out is usually this, not a bad cookie.
- Switching company: `https://<host>/login?deeplinkcompanyid=1` (an invalid id) shows "Choose your company" → click the name. The sandbox gear
  menu has no "Switch company" and `/app/switchCompany` answers "not authorized".
- Customers list: its own search box is `input[placeholder="Search"]` (last visible); the top bar search does not filter it.
- QuickBooks pages show his name and email — never commit their screenshots or raw text (public repo).

## 3 · Which QuickBooks company each location uses (9 Dec 2026)
QA lead's rule first, then prove: qb → QA US/QA CA · qb1 → QA 1 US/QA 1 CA · qb2 → QA 2 US/QA 2 CA, chosen by the location's REAL country
(`country_code` from `/api/staff/my-workplaces`; "Fort Worth" and "South Dallas" are CA). Never assume a ticket's own QA branch has QuickBooks.
Staging Heavy Duty - 9919 → STAGING Canada; any other Staging location → confirm first. Wrong company open ⇒ switch; not listed ⇒ report the
access gap. "Connected" proves a connection, not which company. Uncertain ⇒ match an already-exported record (number + date + amount); never
disconnect, reconnect or export a new record just to identify. Before running any case, report hostname · location · QuickBooks company ·
documented or independently verified.

| Site · location (id) | Country | Linked? | QuickBooks company | How sure |
|---|---|---|---|---|
| qb1 · Fort Worth Fleet Center (f8a8b802) | CA | yes | QA 1 CA (9341457601009222) | rule + customer data (invoices S11401-17580…83); no current qb1 invoice exported yet |
| qb1 · South Dallas Service Center (b3c8c820) | CA | no | — | |
| **22 Dec 2026:** qb1 · South Dallas Service Center | CA | yes (QuickBooks settings show its mappings) | QA 1 CA by the rule; not matched to an exported invoice | qb1 now runs on sv13430api: use the sv13430 sign-in value |
| qb2 · US 2 Location (14af58f0) | US | yes | QA 2 US (9341457600987037) | proved: P13102-436 $100.00, S13102-19852 $135.00 |
| qb2 · South Dallas Service Center (b3c8c820) | CA | yes | QA 2 CA (9341457601005884) | proved: S13102-17727 $1,956.21 |
| qb2 · US Location (a04fc593) | US | no (was: P13102-435 $22.22 in QA 2 US) | — | |
| qb2 · Fort Worth Fleet Center | CA | no | — | |
| qb · both locations | CA | no (branch sv13884, 9 Dec) | — | |
| Staging · Staging Heavy Duty - 9919 (b3c8c820) | CA | yes | STAGING Canada (sandbox, 9341456794918254) | proved: S2-42835 $316.05, P2-2515 $105.00 |
| Staging · QB Location (25a0d576) | CA | yes | not found in any of the 8 companies (invoices SMQ123-…) | unproved |
| Staging · US Location (41369a91) | US | yes | not found (STAGING Canada holds only old S4-6, S4-28, P4-7) | unproved |
| Staging · Las Goku (de7760ad) | US | yes | probably QA 2 US (names only) | names only |
| QuickBooks "Sandbox Company US f5a8" (9341457694439760) | — | — | linked to nothing seen — his developer sandbox | |

Re-measure with `qb_link_map.mjs` before relying on a row older than a week.
