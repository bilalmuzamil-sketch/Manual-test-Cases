# Round r31: the Ship To tests Staging v26.52.5-15cfb97 can touch

Run 70 passed whole (549 of 549) on 29 Dec 2026, last on v26.52.5-c960de8. Read on 29 Dec: `git diff c960de8 15cfb97` in the app's code, 201 changed files, 799 commits (the back-merge brings old ones along). **No line about Ship To itself changed**, but 16 changed files also handle it (invoice template, invoice preview / history copy, credit memo export, Edit Asset window, Finance tab, work order page).

**277 of the 549 tests are chosen, 272 left out.** The list with reasons and minutes is `lists.json`; `./run.sh --check -v` prints every test by name.

## What a user could notice
| Area | Change | Touches Ship To tests |
|---|---|---|
| Printed invoice and estimate | The estimate of an open Internal / No Charge work order prints with the detail layout ("Work Summary", hours, parts, cost for those who may see it) but keeps the number and date of an estimate; signatures print on it only when a customer signed. The same template prints every ordinary invoice and estimate | yes |
| Closed Internal / No Charge document | Is never called an estimate any more, also in old history copies | yes |
| E-mail | An open Internal / No Charge work order is always sent as a customer estimate, made by the server, without the shop's cost | the sending code is shared |
| Finance tab, Create Invoice | The button waits until the lines are loaded; an Internal / No Charge work order without lines can be closed; the reason "… before closing" shows for Close | yes |
| Credit memos to QuickBooks | A credit whose tax code has two rates (Canada) now goes over, one tax line per rate, an exempt part apart; until now QuickBooks refused it. One-rate and US credits keep their old way in the new code | yes |
| Deposits | A used deposit, in part or whole, cannot be reversed alone; the text names the way (reverse the payments, latest first) and the button is blocked with the reason | reversing tests |
| QuickBooks unexported list | Plain messages that name the invoice and the amount | one test reads this list |
| AccountingHub | An Internal / No Charge work order closed without lines is sent too; new vendor payment message | the invoice message is shared |
| Part returns | A return cannot be set below what was already put back or credited; a fully processed one completes itself; a core returns no more than is left | credits made from returned parts |
| Part history, receive screen | Work order and purchase order numbers show with the shop's number | no |
| Fee / discount window | The preview rounds as the saved amount does; the percent shows as saved | discount tests |
| Asset page | The Work Orders tab shows its count | asset page |
| New / Edit Asset | The hint under the internal category names the organization's default when the customer's category is archived | same window |
| Part and special order search | Faster, only this location's lines (database column added) | no |
| Audit log | Very large entries are shortened instead of lost | nothing on a screen |
| Module menu | FileHub is grey with a reason for users without access | no |

## The chosen tests
| Group | Tests | Why | QuickBooks |
|---|---|---|---|
| quickbooks | 35 | credits, refunds and deposits are built in new code; invoices are read next to them | 33 are judged in QuickBooks |
| accountinghub | 4 | the invoice message is built in changed code | no |
| closed | 11 | Internal / No Charge documents, Close, Reopen | no |
| credit | 18 | printed credit memos, refunds, Sales Tax report | no |
| print | 53 | the changed template and the code that fills it; Print Work Order, batch, statement, purchase order kept in doubt | no |
| invoice | 26 | Create Invoice, no connection, reversing, deposit, locked Ship To | no |
| totals | 46 | tax and total read on the changed Finance tab | no |
| portal_api | 7 | portal shows the printed invoice; public interface kept in doubt | no |
| release_day | 5 | compared with the pictures from before Ship To | no |
| history_log | 18 | each log entry keeps a copy made in changed code | no |
| save | 16 | save, Change Customer, split, new job from an asset; kept in doubt | no |
| asset | 38 | the window and the page are changed files, not in their Ship To part | no |

35 of them are about part sales or mention one; 32 are design tests. When time is short leave out from the bottom: `asset`, `save`, `history_log` (72 tests) are the least likely to show anything.

**QuickBooks sign-in needed:** all of the group except 10005769 (a location without QuickBooks) and 10005771 (read in ShopView). 10005772 and 10007845 make nothing new, their old documents are only read again.

**Left out (272), no changed file on their way:** customer windows and the customer page (sections 01, 02), the Add / Edit Address window and its checks (03), the Taxes field in it (04, except 10008389 which makes an invoice), name suggestions (06, except 10005647), the "Update it too?" question without an invoice or a tax reading (10), taxes in use on the settings page (10005710, 10007805, 10007807, 10007820, 10007821, 10007829), rights and phone views of the card (05), lists, boards and windows outside Ship To (17), and the design tests of all these. The tests that still ask for the question SV-15114 took away (10005583, 10005584, 10005822, 10005884) are among them.

## Start
| Step | Command |
|---|---|
| Look only | `bash build/ship-to/stg/round-r31/run.sh --check` |
| Start, or go on after a stop | `bash build/ship-to/stg/round-r31/run.sh 3` in the background (2 = the default; the number is the browsers) |
| Only some groups | `ONLY="print credit closed" … run.sh 3` |
| QuickBooks signed out | `NOQB=1 … run.sh 3`, later the same without it |
| Look | `python3 build/ship-to/stg/round-r31/look.py -v [group or numbers]` |
| Stop | `touch /tmp/claude-0/shipto/r31/stop`; after a hard stop `run.sh --putback` (tax matching, location taxes, invoice layout) |

It starts only when Staging shows 15cfb97 (`VER=…` for a later one, after reading what changed), the sign-in works and QuickBooks is open. Run again, it repeats only tests without a finished result on this version. State lines: `/tmp/claude-0/shipto.status`, end "AGAIN31 DONE", QuickBooks read "QB31 DONE".

**Order:** first everything that prints, invoices, credits or reads tax, with the two QuickBooks lanes beside it; then the 26 tests that switch a company setting (older layout, review) one after another, and beside them only tests that neither print nor invoice.

## Post (apart from the run, one after another; a second one waits)
`P=build/ship-to/stg/round-r31/post.sh`
1. `$P prepare` once after the start: state of run 70, r31 scripts in `run70/`.
2. `$P auto-loop` beside the run, or `$P auto` at any time.
3. Lines for the eye: judge them with `look.py -v` into `run70/judged-r31.json`; design: `/usr/bin/python3 run70/tiles_design.py <ids>`, then `$P design`. Then `$P auto`.
4. After "QB31 DONE": `$P qb`, look at the pictures, `$P qb-post`.
5. After "PART B 31 DONE": `$P hand` (11 tests written by hand; needs "QB31 DONE" too, for the two with old documents), look, `$P hand-post`.
6. `$P compare`: no older result lost.

## Minutes
From the times of round r30, measured under full load, so rather too long than too short.
| Browsers | Tests | QuickBooks read to the end | Judging and posting after it |
|---|---|---|---|
| 2 | about 270 (180 + 90) | about 3 hours after the start | 30 to 60 |
| 3 | about 175 (120 + 55) | about 3 hours after the start | 30 to 60 |

The reading is one more light browser beside these. Without `asset`, `save` and `history_log`: `ONLY="…" run.sh --check` prints the minutes. By eye: about 60 tests had such lines in r30 (half of them QuickBooks, filled in by the script).

## Not certain
- **Not covered by any test of run 70, and new in this version:** (1) a Canadian credit with a Ship To whose tax has **two rates** (GST + PST) reaches QuickBooks with the address and both tax lines; (2) the **estimate of an open Internal / No Charge work order** with a Ship To, printed and e-mailed, in both layouts. Both are worth a check by hand on Staging; a new test in the library is the QA lead's decision.
- The words of the tests are those of 29 Dec 2026, 12:04 UTC (`e2e/cases`). If a test was reworded since, first take the new words as `start_round.sh` does (`run_update_versions.py`, `fetch_run70.py`, `make_cases.py`).
- Create Invoice now waits for the lines: tests that click quickly after opening Finance (10006550, 10007804, 10007817, 10007818, 10007828) may need longer; a stop there is first run once more.
- 10005760 and 10005915 cannot run on the first day of a month.
- The run writes `stg/release-day-ca31`, `-us31`, `stg/qb-prepared-staging.json`, `stg/qb-credits-staging.json` as every round does; r30's copies are saved to `/tmp/claude-0/shipto/r31/keep` first. r30's results, record of posts and judged lines are never written.
- Order, stop and going on were tried with stand-ins for the browser, QuickBooks and Staging; the scripts themselves ran against nothing real.
