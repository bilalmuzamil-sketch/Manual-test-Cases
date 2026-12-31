# DIGEST BY AREA — every learning, by area (QA lead 16 Dec 2026: "no learning should go in waste")

**Read the part for your area BEFORE any probe, test or "blocked" on ShopView** (Rule 127), then `recall.py "<words>"` for anything finer.
Every L-entry in `build/LEARNINGS-LOG.md` and `build/kb/LEARNINGS-LOG/` is cited in exactly one area part, or listed in the last section
below with its reason — proved by `python3 build/testing-tools/check_digest_coverage.py` (exit 0). **Add a new L-entry ⇒ run
`python3 build/testing-tools/build_digest.py` and the coverage check in the SAME pass.** To move an entry to another area, reword a bullet,
record a supersession or a "no lasting fact", edit the tables at the top of `build_digest.py` — never these generated files.

Learnings: **1046 L-numbers** (1059 entries; 12 numbers were used twice in September: L0015, L0016, L0017, L0018, L0019, L0034, L0035, L0036, L0056, L0057, L0058, L0059 — both entries
are covered). Superseded entries are cited inside the bullet that replaced them ("supersedes L0xyz"). Near-duplicate entries in one area are one bullet citing all.

| # | Area | Part | Bullets | L-entries |
|---|---|---|---|---|
| 01 | Sign-in and sessions (QA sites, Staging, production, cookies, quick-login) | `build/kb/DIGEST-BY-AREA/01-sign-in-and-sessions.md` | 103 | 104 |
| 02 | Sites and environments (which site has what, builds changing) | `build/kb/DIGEST-BY-AREA/02-sites-and-environments.md` | 58 | 58 |
| 03 | Locations and time zones | `build/kb/DIGEST-BY-AREA/03-locations-and-time-zones.md` | 37 | 38 |
| 04 | Work orders and lines | `build/kb/DIGEST-BY-AREA/04-work-orders-and-lines.md` | 33 | 33 |
| 05 | Parts, part sales, inventory, picking | `build/kb/DIGEST-BY-AREA/05-parts-part-sales-inventory-picking.md` | 36 | 36 |
| 06 | Invoices, credits, reverse | `build/kb/DIGEST-BY-AREA/06-invoices-credits-reverse.md` | 13 | 13 |
| 07 | Payments, deposits, refunds | `build/kb/DIGEST-BY-AREA/07-payments-deposits-refunds.md` | 11 | 11 |
| 08 | Customers, contacts, Bill To, credit terms | `build/kb/DIGEST-BY-AREA/08-customers-contacts-bill-to-credit-terms.md` | 132 | 132 |
| 09 | Roles and permissions | `build/kb/DIGEST-BY-AREA/09-roles-and-permissions.md` | 29 | 29 |
| 10 | Reports and lists (filters, exports, aging) | `build/kb/DIGEST-BY-AREA/10-reports-and-lists.md` | 122 | 122 |
| 11 | Printed documents / PDF | `build/kb/DIGEST-BY-AREA/11-printed-documents-pdf.md` | 15 | 15 |
| 12 | Customer portal and card reader | `build/kb/DIGEST-BY-AREA/12-customer-portal-and-card-reader.md` | 4 | 4 |
| 13 | QuickBooks | `build/kb/DIGEST-BY-AREA/13-quickbooks.md` | 8 | 8 |
| 14 | Accounting Hub | `build/kb/DIGEST-BY-AREA/14-accounting-hub.md` | 4 | 4 |
| 15 | Schedule / WO board / tech view | `build/kb/DIGEST-BY-AREA/15-schedule-wo-board-tech-view.md` | 119 | 119 |
| 16 | Global search | `build/kb/DIGEST-BY-AREA/16-global-search.md` | 37 | 37 |
| 17 | Fees and discounts | `build/kb/DIGEST-BY-AREA/17-fees-and-discounts.md` | 2 | 2 |
| 18 | Google Analytics events | `build/kb/DIGEST-BY-AREA/18-google-analytics-events.md` | 7 | 7 |
| 19 | Invoice design / UI layout | `build/kb/DIGEST-BY-AREA/19-invoice-design-ui-layout.md` | 7 | 7 |
| 20 | TestRail / TMS (results, runs, case editing, prefixes) | `build/kb/DIGEST-BY-AREA/20-testrail-tms.md` | 75 | 75 |
| 21 | Jira and tickets (filing rules, comment format, statuses) | `build/kb/DIGEST-BY-AREA/21-jira-and-tickets.md` | 58 | 59 |
| 22 | Playwright / automation harness and queues | `build/kb/DIGEST-BY-AREA/22-playwright-automation-harness-and-queues.md` | 47 | 47 |
| 23 | Slack / Gmail / communication rules | `build/kb/DIGEST-BY-AREA/23-slack-gmail-communication-rules.md` | 12 | 12 |
| 24 | QA lead rulings and working rules (methodology mistakes not to repeat) | `build/kb/DIGEST-BY-AREA/24-qa-lead-rulings-and-working-rules.md` | 81 | 81 |

Other sources this digest points into: `build/APP-ACTIONS-PLAYBOOK.md` (how-to recipes), `build/SITE-FACTS.md` (per site),
`build/*/PROJECT-STATE.md` (per suite), `build/KNOWLEDGE-MAP.md` (task → file), `build/bill-to/LESSONS-BILL-TO.md` (Bill To).

## Entries with no lasting fact

Each is still in the log; it states no fact or rule a later test could use. Reason in five words or so.

- L0323 — tool glitch fixed, nothing to apply
- L0841 — one-off status page refresh, no rule
