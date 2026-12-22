# Ship To — build verification lane (PREPARED 22 Dec 2026, NOT STARTED: waits for the QA lead's go-ahead)

**Order (QA lead, 22 Dec 2026):** "Get ready to Build verify the test cases for the feature Ship TO … Get ready, I will let you know when you can
start and in the meantime tell me if you need anything to be prepared." QuickBooks items: https://qb1.qa.shopview.com/administration/QuickBooks,
"From the back end it is connected to the same Shipto environment. Location which is connected to Quickbooks is South Dallas Service center."

## Where
| What | Value (read 22 Dec 2026) |
|---|---|
| Main site | https://sv13430.qa.shopview.com — v26.50.3-2d2209a; sign-in proved (administrator, 60 permissions), opens on South Dallas Service Center |
| QuickBooks site | https://qb1.qa.shopview.com — same build; same sign-in works; QuickBooks settings page shows account and tax mappings (Canadian: GST, HST, Chequing) for South Dallas, on both sites. It warns "1 mapping points to QuickBooks items that no longer exist": the tax HST BC |
| QuickBooks itself | NOT signed in: the handed-over session is not accepted, Intuit asks for the password or a texted code (`probe/prep03_intuit_select.mjs`). Company to expect for a Canadian location on qb1: "QA 1 CA" (playbook, QuickBooks guide) — not confirmed |
| AccountingHub | opens on both sites at /accounting; whether Ship To invoices reach it not looked at |
| Staging | v26.50.4-9a3b493: Ship To NO, Bill To YES (`build/testing-tools/shipto_on_site.py`, `billto_on_staging.py`, positive controls passed) |
| Customer portal | recorded address is staging's; no portal known for sv13430 |
| Product code | /home/user/shopview-shipto at 2d2209a634 (finding aid only, Rule 117) |

## The tests (read live 22 Dec ~15:00 UTC; last change 12:49 UTC)
- Folder **10000170** "Ship To": **440 tests**, all created by user 4 (ours), 0 by Vladimir Tomovic. Run **70** "Ship To - Execution": 440, **0 results**.
- None has ever been checked on a build. 415 "Not available on Build to test Yet", 25 HOLD (15 not runnable by hand, 9 staging release-day, 1 = 10007815 waiting on question 37).
- QuickBooks sync folder 10; AccountingHub 3; Customer portal 2; Public API 6 (needs a Public API key and a REST client); "To be Run On Staging" 9.
- 266 carry pictures (image tags in their text).

## Requirements
- Confluence 1044676610 is at **v35** (22 Dec 14:17 UTC, "QA questions 34-39"). The tests were last source-checked against **v33** (22 Dec, writing session) and last changed
  12:49 UTC, before v35. The writing session (`claude/slack-session-setup-7v5itm`, facts in `build/founder-mode/ship-to/PROJECT-STATE.md`) owns that update.
  The contents of v34/v35 were NOT read here.

## First steps after the go-ahead
1. Confirm the writing session has finished; re-read all tests; `tms_results_guard.py snapshot` (Rule 125).
2. Re-read both build markers; `git worktree` the product code at the new commit if it moved.
3. Write `state-check/rules-ship-to.json` + controls from the requirements and run `state_step_check.py` (Rule 126).
4. Walk every folder; own records only, named "Test-SV-13430 …" (Rule 122).
