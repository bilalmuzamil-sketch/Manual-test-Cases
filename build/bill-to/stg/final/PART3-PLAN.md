# Bill To final pass — Part 3: the run-62 tests NOT covered by a numbered spec file

Written 19 Dec 2026 from the repository only (no site, TMS or QuickBooks was touched). Scope: the 51 rows of
`build/bill-to/e2e/TMS-MAPPING.csv` with an empty `automated_in`, plus the five tests added to run 62 on 18 Dec
(run items 667278–667282). 56 rows in all. Every "how it was run" below is quoted from a file named in the last
column; where nothing was written down it says **not found**.

**Things true for every row**
- First Staging pass = 16–17 Dec 2026, builds v26.50.2-fc2a00d / -f74af8d / -a88001a / v26.50.3-d33536d (per result).
  Posting ledger: `run62/results/stg-1216/relday/posted.json` (item → TMS result id, build, picture count, read-back).
- Common environment of the first-pass queues (`stg/queues/e2e_stgNN.sh`), run from `build/bill-to/e2e`:
  `BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md`,
  `source /tmp/claude-0/portal-stg-run.env`, `BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)`, `--workers=1`.
  All of these live in `/tmp` and are gone after a container reset — a new Staging sign-in is needed.
- **Since 17 Dec 14:21 (commit 85e2e4640) `zz-*.spec.ts` files are skipped unless `BT_ONEOFFS=1`**
  (`e2e/playwright.config.ts` line 12). The 16–17 Dec queue scripts predate that and do not set it, so every zz command below adds it.
- `TMS-MAPPING.csv` was last changed 16 Dec. Case 10000926 (item 296729) has been in `tests/08b-remit-to-this-address.spec.ts`
  (`@c10000926`) since 17 Dec 17:05 (commit ead38e962), and `08b-remit-to-this-address` is in `stg/final/final_queue.sh`'s file list —
  so it will most likely also run in the automated part.
- Eight rows are **retired (Skipped)** in run 62 and are not among the 387 Staging passes
  (`report/bill-to-final-status.csv` lists 392 tests = 387 + the 5 new; these 8 are absent from it).

## 1. One row per test

Groups: QB = QuickBooks · RD = Release-day · OLD = Old data · REMIT = Remit-To location setup · DES = Design PDF ·
PORTAL = Portal · OTHER · NEW = added 18 Dec · RET = retired (Skipped in run 62).
Workplaces: Leth = "Staging Lethbridge" (Staging Lethbridge - 4310) · HD = "Staging Heavy Duty" (Staging Heavy Duty - 9919).

| run_item | case | short title | group | how it was run in the first Staging pass | needs now | evidence |
|---|---|---|---|---|---|---|
| 296631 | 10000673 | Add a line to an old paid WO copies its Bill To | OLD | **Not run on Staging.** Staging has no Complete WO with a paid invoice and refuses to make one (409). QA lead 17 Dec: "if that has been tested on the QA branch and it passed … no need to run it on staging" → counted from the QA-site pass (11 Dec, qb1, developer-prepared S12289-20317, TMS 94117). `zz-stg-old.spec.ts @oldpaidseed` (queue 32) was only the attempt to make the state | a decision by the QA lead (precedent exists: W4, 17 Dec) | LEARNINGS L0909, L0911 (lines 1933, 1945, 1948); `run62/results/296631-pass.txt`; `stg/queues/e2e_stg32.sh` |
| 296642 | 10005314 | WO from a due maintenance service starts billed to the default | OTHER | `BT_WORKPLACE="Staging Lethbridge"` · `npx playwright test tests/zz-stg-old.spec.ts --grep "@r10005314"` (queues 33/33b). Spec makes schedule "ZZ BT Schedule", enrolls the asset, marks done on a past date, "Create work order". Posted 105276 | Staging sign-in only | `stg/queues/e2e_stg33b.sh`; `e2e/tests/zz-stg-old.spec.ts` l.64-68; `run62/results/stg-1217/296642.txt` |
| 396664 | 10005937 | Deposits from two customers lock the Bill To | RET (Locked/portal) | Not run — retired Skipped (Q11, TMS 94094–94097 range) | nothing (stays Skipped) | `RESUME.md` l.225, l.253; `run62/results/396664.txt` |
| 396665 | 10005938 | Tie between deposit holders opens first A–Z | RET (Locked/portal) | Not run — retired Skipped (Q11) | nothing | same as above |
| 296705 | 10000959 | Pre-release invoice prints the customer's current phone | OLD | Leth · `npx playwright test tests/zz-stg-old.spec.ts --grep "@r10000959"` (queue 33). Uses INV-S3-14144 (invoiced 6 Apr 2026) of "Apollo Beach Truck & Equipment Repair"; phone changed to 555-0141 and set back in the same test. Posted 105275 | Staging sign-in only | `stg/queues/e2e_stg33.sh`; `zz-stg-old.spec.ts` l.36-40; `run62/results/stg-1217/296705.txt` |
| 296712 | 10005326 | Create Invoice for selected WOs shows Credit Hold tooltip | RET (Other) | Not run — retired Skipped 10 Dec (91453): no tick boxes / bulk Create Invoice in the app | nothing | `run62/results/296712-retired.txt`; `RESUME.md` l.240 |
| 296728 | 10005176 | Payer with the customer's name gets a separate Customer block | RET (Other) | Not run — retired Skipped 10 Dec (91454): "Company with provided name already exists." | nothing | `run62/results/296728-retired.txt` |
| 296729 | 10000926 | Modern, Remit To "To this address" | REMIT | Judged 17 Dec ~13:22 from the `@dremit` run (queue 37, same WO S3-44523 as 296907) after the Q46 rewrite (PRD v36 S8-R5). Earlier attempt 16 Dec: queue 12, `tests/08-documents-address-row.spec.ts --grep @c10000926` at Leth. Posted 105332. **Now automated in 08b (see top)** | Staging sign-in only (or covered by final_queue 08b) | `stg/queues/e2e_stg37.sh`, `e2e_stg12.sh`; `run62/results/stg-1217/296729.txt`; `stg/remit-2026-12-16/README.md` |
| 296730 | 10000935 | Batch invoice prints no Remit Payment To | REMIT | Leth · `BT_ONEOFFS=1 npx playwright test tests/zz-stg-remit.spec.ts --grep "@remitlocs\|@r10000935\|@r10005339"` (queue 28). Both invoices with the Finance tab's Create Invoice; batch "Print 2 selected" in AccountingHub. "No Remit To" handled as on qb1 (Lethbridge = "To this address"). Posted 105269 | Staging sign-in only | `stg/queues/e2e_stg28.sh`; L0908; `run62/results/stg-1217/296730.txt` |
| 296731 | 10000767 | Pre-release invoice prints no Customer block | RD | HD, browser `TZ=America/Edmonton` · `npx playwright test --config ../stg/relday/relday.config.ts --grep @i296731` (relday worker, 16 Dec). Record BT-REL-9 S2-43576; compared with the 9 Dec PDF. Posted 102475 | Staging sign-in + saved before-values | `stg/relday/relday.config.ts`, `relday.spec.ts` l.95; L0888; `run62/results/stg-1216/relday/296731.txt`; `stg/BEFORE-VALUES-STAGING.md` §9-10 |
| 296739 | 10005339 | Legacy fills Remit Payment To with the shop | REMIT | Leth · zz-stg-remit `@r10005339` in the same queue-28 command as 296730. Legacy switched on and back (read back). Posted 105270 | Staging sign-in only | `stg/queues/e2e_stg28.sh`; L0908; `run62/results/stg-1217/296739.txt` |
| 309184 | 10005478 | Modern keeps province + postal code together | REMIT | `BT_WORKPLACE="BT-S8-22 Coast"` · `BT_ONEOFFS=1 npx playwright test tests/zz-stg-remit.spec.ts --grep "@r10005478"` (queue 29). Location made by `@remitlocs` (custom long BC Remit To). Posted 105271 | Staging sign-in only (Coast location must exist — `@remitlocs`) | `stg/queues/e2e_stg29.sh`; L0908; `run62/results/stg-1217/309184.txt` |
| 309185 | 10005479 | Legacy keeps province + postal code together | REMIT | `BT_WORKPLACE="BT-S8-23 Coast"` · zz-stg-remit `--grep "@r10005479"` (queue 30). Posted 105272 | Staging sign-in only | `stg/queues/e2e_stg30.sh`; `run62/results/stg-1217/309185.txt` |
| 296748 | 10005180 | Self-billed send window ticks the same contacts | RD | relday config, HD, TZ Edmonton · `--grep @i296748` (WO BT-S9-10 S2-43600 vs the 9 Dec picture). Posted 102476 | Staging sign-in + saved before-values | `relday.spec.ts` l.100; `run62/results/stg-1216/relday/296748.txt` |
| 296758 | 10000785 | Payments/credits applied before the release stay | RD | relday `--grep @i296758` (BT-REL-10, CM2-4788, Sales By Customer 12/09). Posted 102477 | Staging sign-in + saved before-values | `relday.spec.ts` l.106; `run62/results/stg-1216/relday/296758.txt` |
| 370913 | 10005521 | Deposit from the old payer stays unused | RET (Portal) | Not run — retired Skipped (Q11) | nothing | `RESUME.md` l.225; `run62/results/370913.txt` |
| 296778 | 10000806 | Without Customers Create & Edit, no Remove button | RET (Permission) | Not run — retired Skipped 10 Dec (91178) | nothing | `PROJECT-STATE.md` l.35-36; `run62/results/296778.txt` |
| 296803 | 10000834 | Invoice-created email goes to the payer's portal contact | PORTAL | Leth · three runs of `tests/zz-stg-invmail.spec.ts`: `--grep "@invmailseed"` (queue 25) → read the invitation emails, `BT_INVITES="$(cat /tmp/claude-0/invites-1217.json)"` `--grep "@invmailreg"` (queue 26) → `--grep "@invmailinv"` (queue 27); mailbox read with the Gmail connector, picture `run62/mailtable.mjs`, posted `run62/post_one.py`. Mail addresses = plus-addresses of `/tmp/claude-0/mailbase`. Posted 105267 | Staging sign-in + portal mailbox via Gmail | `stg/queues/e2e_stg25/26/27.sh`; `zz-stg-invmail.spec.ts` l.1-20; L0907; `run62/results/stg-1217/296803.txt` |
| 296805 | 10005345 | Deposit link paid after Change Customer goes through | RET (Portal) | Not run — retired Skipped (Q11) | nothing | `RESUME.md` l.225; `run62/results/296805.txt` |
| 587673 | 10006518 | Bill To with no portal contacts gets no email | PORTAL | Same three zz-stg-invmail runs as 296803 (queues 25–27) + Gmail read. Posted 105268 | Staging sign-in + portal mailbox via Gmail | same as 296803; `run62/results/stg-1217/587673.txt` |
| 587676 | 10006521 | Deposit refundable only in person stays refundable | RET (Portal) | Not run — Skipped 15 Dec (99532, Dipesh's reason); not in the 387 | nothing | L1656 area of LEARNINGS (line 1656); `report/bill-to-run62-status.csv` |
| 587677 | 10006522 | ShopView unreachable: deposit refused | PORTAL | **Not run on Staging.** Handled as the W4 precedent: passed on the QA site 15 Dec only because a developer took ShopView offline (TMS 99530); counted as passed | a decision by the QA lead (precedent exists) | LEARNINGS L0912 (line 1953); `RESUME.md` l.111 |
| 296806 | 10000841 | Linked payer's invoices reach its QB customer after rename | QB | HD + QuickBooks "STAGING Canada" (id 9341456794918254), session `/tmp/intuit/qb-stg-1217.json`. From `e2e`: `node ../stg/qb/qbcheck.mjs` → `PHASE=1/2/3 node ../stg/qb/seed_stg.mjs` → `BT_APP=… BT_WORKPLACE="Staging Heavy Duty" BT_SSO=… BT_DPR=2 BT_VW=1440 BT_VH=900 ONLY=296806 npx tsx ../stg/qb/s16stg.mts`; annotate `stg/qb/annot.py <item> plans/<item>.json`. Posted 105256 | QuickBooks sign-in + Staging sign-in | `stg/qb/s16stg.mts` header; `seed_stg.mjs` header; L0901; `stg/qb/results/296806.txt` |
| 296807 | 10000842 | Unlinked payer linked to the exact-name QB customer | QB | as 296806, `ONLY=296807` (seed PHASE=2 makes QuickBooks "BT-S17-2 Payer"). Posted 105253 | QuickBooks sign-in | as above; `stg/qb/results/296807.txt` |
| 296808 | 10000843 | Invoice billed to a name twin waits on Unexported | QB | as 296806, `ONLY=296808` (+ follow-up `296808u`). Posted 105257 | QuickBooks sign-in | `stg/qb/ev/296808*.json`; L0901 |
| 296809 | 10000844 | Reverse deletes the QB invoice; new one to the new payer | QB | as 296806, `ONLY=296809`. Posted 105254 | QuickBooks sign-in | `stg/qb/results/296809.txt` |
| 296811 | 10000847 | Self-billed invoice reaches QB under its own customer | QB | as 296806, `ONLY=296811` (+ `296811t`). Posted 105255 | QuickBooks sign-in | `stg/qb/ev/296811*.json` |
| 296812 | 10005189 | Name twin's own invoice and payment still sync | QB | as 296806, `ONLY=296812` (+ `296812p`, `296812u`). Posted 105258 | QuickBooks sign-in | `stg/qb/ev/296812*.json` |
| 296813 | 10000846 | Invoice sent to QB before the release not sent again | RD (QB) | ShopView half: relday `--grep @i296813` (HD, TZ Edmonton, 16 Dec 14:02). QuickBooks half: `WHICH=<name> node build/bill-to/stg/r16_qb.mjs` (S2-43583 exactly 1 row, last modified 2026-12-09T17:58:31Z, §5). Posted 102489 | QuickBooks sign-in + saved before-values | `run62/results/stg-1216/relday/NOT-POSTED.md`, `296813.txt`; `stg/r16_qb.mjs` header |
| 296814 | 10001745 | Unexported report keeps a long QB name in its row | QB | as 296806, `ONLY=296814` (+ `296814u`, `296814v`; 1440 px, hover the reason). Posted 105259 | QuickBooks sign-in | L0901 trap (1); `stg/qb/ev/296814*.json` |
| 296815 | 10005346 | Payment on a held invoice waits, sent with the invoice | QB | as 296806, `ONLY=296815` (+ `296815p`). Passed step 10 on Staging; "SV-14103 - " prefix removed. Posted 105260 | QuickBooks sign-in | L0901; `stg/qb/results/296815.txt` |
| 296816 | 10005347 | Payment that also pays another invoice waits as a whole | QB | as 296806, `ONLY=296816` (+ `296816p`, `296816q`). Posted 105261 | QuickBooks sign-in | `stg/qb/ev/296816*.json` |
| 296817 | 10005348 | Held invoice marked exported leaves payment with new reason | QB | as 296806, `ONLY=296817` (+ `296817p`). Posted 105262 | QuickBooks sign-in | `stg/qb/ev/296817*.json` |
| 296819 | 10005190 | Credit from a payer's invoice reaches AccountingHub | RD | relday `--grep @i296819` then `@i296819b` (credit on the payer in ShopView); HD + its AccountingHub; new ZZAUTOTEST BT-S18-5 records. Posted 102479 | Staging sign-in only | `relday.spec.ts` l.118, l.162; `run62/results/stg-1216/relday/296819.txt` |
| 296828 | 10000857 | Pre-release invoice reads the current IBS number | RD | relday `--grep @i296828` (BT-S19-4 Fleet: IBS 1228904→1228905, PDF of S2-43582, IBS set back to 1228904 at the end). Optional `RD_ADDR=1` adds an address so the card shows IBS. Posted 102483 | Staging sign-in + saved before-values | `relday.spec.ts` l.141-157; `stg-1216/relday/296828.txt` |
| 296829 | 10000860 | Pre-release invoices export as before + blank Service Customer | RD | relday `--grep @i296829` (Customer Invoice export 03/03/2022 vs "BT-S19-2-before-03-03-2022.csv"). Posted 102480 | Staging sign-in + saved before-values | `relday.spec.ts` l.165; `stg-1216/relday/296829.txt` |
| 296845 | 10005191 | Asset Work Orders tab adds the earlier owner's WOs | RD | relday `--grep @i296845` (asset TESTSV12289REL5B; untick a remembered "Imported" status). Posted 102484 | Staging sign-in + saved before-values | `relday.spec.ts` l.168; L0888; `stg-1216/relday/296845.txt` |
| 296846 | 10005192 | Edit Customer shows Bill Invoices To, hides empty Address 2 | RD | Leth · `BT_ONEOFFS=1 npx playwright test tests/zz-stg-relday2.spec.ts --grep "@r10005192"` (queues 31/31b; customers BT-REL-6 made 9 Dec by `stg/s01_rel6.mjs`). Posted 105273 | Staging sign-in + saved before pictures (`stg/s01/`) | `stg/queues/e2e_stg31b.sh`; `zz-stg-relday2.spec.ts` l.1-4; `stg-1217/296846.txt` |
| 296847 | 10005193 | Invoice CSV gains a last Service Customer column | RD | relday `--grep @i296847` (Create Invoice on S2-43591, then export for today). The spec skips Create Invoice when S2-43591 is already invoiced (it was, 16 Dec). Posted 102482 | Staging sign-in + saved before-values | `relday.spec.ts` l.179-184; `stg-1216/relday/296847.txt` |
| 296848 | 10005194 | Invoice keeps its saved phone; older one prints the new | RD | relday `--grep @i296848` (phone →555-0199, PDFs of S2-43588 and BT-REL-8b, phone back to 555-0101). BT-REL-8b id is read from `/tmp/claude-0/stg-relday-pics/i296848/facts.json`; if absent a new WO is made. Posted 102487 | Staging sign-in + saved before-values | `relday.spec.ts` l.186-199; `stg-1216/relday/296848.txt` |
| 296849 | 10000877 | Existing WOs and part sales show Bill To This customer | RD | relday `--grep @i296849` (S2-43590 $157.50, P2-2591). Posted 102485 | Staging sign-in + saved before-values | `relday.spec.ts` l.201; `stg-1216/relday/296849.txt` |
| 296850 | 10000878 | Older invoices keep totals, balances, documents | RD | relday `--grep @i296850` (BT-REL-2 S2-43586, A/R Aging 12/09). Posted 102478 | Staging sign-in + saved before-values | `relday.spec.ts` l.214; `stg-1216/relday/296850.txt` |
| 296851 | 10000880 | Credit on a pre-release invoice leaves sales as today | RD | relday `--grep @i296851` then `@i296851b` (Issue Credit on S2-43575; Sales By Customer for today). "Already credited" is read from that item's facts.json in /tmp; without it the spec issues a new credit. Posted 102488 | Staging sign-in + saved before-values | `relday.spec.ts` l.159, l.221-226; `stg-1216/relday/296851.txt` |
| 309188 | 10005484 | Reverse, Change Customer, invoice again; new customer pays | RD | relday `--grep @i309188v5` (steps 1–6) and `--grep @i309188v5r` (steps 7–12), HD, TZ Edmonton (queues 2–7). On S2-43587. The spec stops with "precondition not met (not Invoiced for the Original) — nothing done" unless S2-43587 is Invoiced for "BT-REL-12 Original"; after the first pass it was invoiced to and paid by "BT-REL-12 New". Posted 102604 | a decision by the QA lead (the pre-release record is used up) + Staging sign-in | `relday.spec.ts` l.262-266; `stg/queues/e2e_stg2*.sh`–`e2e_stg7.sh`; L0892; `stg-1216/relday/309188.txt` |
| 396671 | 10005947 | Change Customer stays available while a deposit is held | RD | relday `--grep @i396671` (S2-43599, contact-only change). Posted 102481 | Staging sign-in + saved before-values | `relday.spec.ts` l.341; `stg-1216/relday/396671.txt` |
| 296857 | 10000887 | Imported historical invoice has no Bill To | OLD | Leth · `BT_ONEOFFS=1 npx playwright test tests/zz-stg-relday2.spec.ts --grep "@r10000887"` (queue 31). Invoice ZZBT-AT5-0001 imported 15 Dec by `stg/s09_import.mjs`. Posted 105274 | Staging sign-in only | `stg/queues/e2e_stg31.sh`; `stg-1217/296857.txt` |
| 296864 | 10005354 | PO, statement, reminder send windows match before pictures | RD | relday `--grep @i296864` (PO I2-1652 / BT-REG-13 vs 9 Dec pictures). Posted 102486 | Staging sign-in + saved before-values | `relday.spec.ts` l.353; `stg-1216/relday/296864.txt` |
| 296907 | 10005390 | Design: modern, billed to someone else | DES | Leth · `BT_STEPSHOTS=1 npx playwright test tests/zz-stg-remit.spec.ts --grep "@dremit" --retries=0` (queue 37, one test for all four); PDFs judged by hand against the design picture with `run62/pdfpic.py`. Posted 105333 | Staging sign-in only (+ hand judgement of the PDF) | `stg/queues/e2e_stg37.sh`; `zz-stg-remit.spec.ts` l.120-125; RESUME 17 Dec 12:58; `stg-1217/296907.txt` |
| 296908 | 10005391 | Design: legacy, no Remit To → shop | DES | same `@dremit` run (legacy half). Posted 105335 | as above | `stg-1217/296908.txt` |
| 296914 | 10005397 | Design: modern, pays for itself | DES | same `@dremit` run. Posted 105334 | as above | `stg-1217/296914.txt` |
| 296916 | 10005399 | Design: legacy, pays for itself | DES | same `@dremit` run. Posted 105336 | as above | `stg-1217/296916.txt` |
| 667278 | 10006547 | Add Deposit right after a Bill To change → new payer | NEW | **not found** (never run; added 18 Dec by another author) | steps read live from TMS, then a way to run them | `report/bill-to-final-status.csv` row 80 |
| 667279 | 10006545 | Bill To change as the discount warning opens still invoices | NEW | **not found** | steps read live from TMS | final-status row 135 |
| 667280 | 10006546 | Create Invoice right after a Bill To change bills the shown payer | NEW | **not found** | steps read live from TMS | final-status row 136 |
| 667281 | 10006548 | Create Invoice right after picking a Credit Hold payer is refused | NEW | **not found** | steps read live from TMS | final-status row 137 |
| 667282 | 10006549 | Double-click Create Invoice after a Bill To change → one invoice | NEW | **not found** | steps read live from TMS | final-status row 138 |

(`stg-1216/…` and `stg-1217/…` = `build/bill-to/run62/results/stg-1216|stg-1217/`.)

## 2. Proposed run order (one Staging browser job at a time — L0884; "one admin quick-login at a time")

All from `build/bill-to/e2e`, with the common environment above. `BT_ONEOFFS=1` is required for every `zz-*` file.

- **Batch A — old data + maintenance (Leth), 2 tests:** `BT_WORKPLACE="Staging Lethbridge" BT_ONEOFFS=1 npx playwright test tests/zz-stg-old.spec.ts --grep "@r10000959|@r10005314" --workers=1` → 296705, 296642.
- **Batch B — release-day Edit Customer + imported invoice (Leth), 2 tests:** `BT_WORKPLACE="Staging Lethbridge" BT_ONEOFFS=1 npx playwright test tests/zz-stg-relday2.spec.ts --grep "@r10005192|@r10000887" --workers=1` → 296846, 296857.
- **Batch C — Remit To (Leth then the two Coast locations), 4 tests:**
  C1 `BT_WORKPLACE="Staging Lethbridge" BT_ONEOFFS=1 npx playwright test tests/zz-stg-remit.spec.ts --grep "@remitlocs|@r10000935|@r10005339" --workers=1` → 296730, 296739 (and makes/finds the Coast locations);
  C2 `BT_WORKPLACE="BT-S8-22 Coast" … --grep "@r10005478"` → 309184; C3 `BT_WORKPLACE="BT-S8-23 Coast" … --grep "@r10005479"` → 309185.
- **Batch D — design print layouts (Leth), 4 tests (+296729 if not run by final_queue 08b):**
  `BT_WORKPLACE="Staging Lethbridge" BT_STEPSHOTS=1 BT_ONEOFFS=1 npx playwright test tests/zz-stg-remit.spec.ts --grep "@dremit" --workers=1 --retries=0`
  → 296907, 296908, 296914, 296916 judged by hand from the PDFs (`run62/pdfpic.py`).
- **Batch E — invoice-created emails (Leth), 2 tests — needs the portal mailbox via Gmail:**
  `--grep "@invmailseed"` → read the invitation emails, write the invite links JSON → `BT_INVITES=… --grep "@invmailreg"` → `--grep "@invmailinv"`
  (all on `tests/zz-stg-invmail.spec.ts`, `BT_ONEOFFS=1`), then read both mailboxes with Gmail, picture with `run62/mailtable.mjs` → 296803, 587673.
- **Batch F — release-day checks (HD, browser time zone America/Edmonton), 14 tests:**
  `TZ=America/Edmonton BT_WORKPLACE="Staging Heavy Duty" npx playwright test --config ../stg/relday/relday.config.ts --grep "@i296731|@i296748|@i296758|@i296819|@i296828|@i296829|@i296845|@i296847|@i296848|@i296849|@i296850|@i296851|@i396671|@i296864|@i296813"`
  then `--grep "@i296819b|@i296851b"`. Each step is pictured to `/tmp/claude-0/stg-relday-pics/<item>/` (RD_OUT); the spec asserts nothing — verdicts are made by hand against `stg/BEFORE-VALUES-STAGING.md` and `stg/before-2026-12-09/`, side-by-side pictures with `stg/r16_pics.py` / `r16_compose.py` / `r16_csvpic.py`, posting with `stg/r16_post.py`.
  **309188 held:** `@i309188v5` will stop on its own precondition guard (S2-43587 no longer Invoiced for the Original) — needs the QA lead's decision before it is run.
- **Batch Q — QuickBooks (HD + QuickBooks "STAGING Canada") — NEEDS A QUICKBOOKS SIGN-IN, 11 tests:**
  `node ../stg/qb/qbcheck.mjs` (session alive and in STAGING Canada?) → seed (`PHASE=1`, `PHASE=2`, `PHASE=3` `node ../stg/qb/seed_stg.mjs`, ~25 min) →
  `BT_WORKPLACE="Staging Heavy Duty" BT_DPR=2 BT_VW=1440 BT_VH=900 ONLY=296806,296807,296808,296809,296811,296812,296814,296815,296816,296817 npx tsx ../stg/qb/s16stg.mts`
  → `stg/qb/annot.py`. Plus 296813: its ShopView half runs in batch F, then `WHICH=<session> node ../stg/r16_qb.mjs`.
  Caution (fact, not tested): `stg/qb/seed_stg.json` (committed) still holds the 17 Dec records, and `seed_stg.mjs` skips every key already in it; the
  customer names are fixed ("BT-S17-1 Payer" …) and Staging refuses a duplicate company name. How to seed a second time is **not written down**.
- **No run:** 296631 and 587677 (QA-site results kept under the QA lead's 17 Dec ruling — confirm it stands for the final pass); the 8 retired
  (Skipped) tests 396664, 396665, 370913, 296805, 296712, 296728, 296778, 587676.
- **New 18 Dec (5):** read each case's steps live from TMS first; no script exists.

## 3. Tests whose way of running was NOT found

| run_item | case | searches run |
|---|---|---|
| 667278 | 10006547 | `git grep` of the case id and run item over `build/` (only hit: `report/bill-to-final-status.csv`); case id grep over `e2e/tests/*.ts`, `stg/queues/*.sh`, `stg/**`, `run62/results/**`, posted ledgers — nothing |
| 667279 | 10006545 | same searches — only the final-status row |
| 667280 | 10006546 | same — only the final-status row |
| 667281 | 10006548 | same — only the final-status row |
| 667282 | 10006549 | same — only the final-status row |

Also partly open (method found, but a re-run is not written down): **309188** (pre-release record used up), the **QuickBooks seed**
(second seeding), **296631 / 587677** (run on the QA site only, by ruling). The eight retired tests were never meant to run on Staging.

## 4. The five tests added 18 Dec (667278–667282) — facts found 19 Dec (Rule 119: facts only)
- They were created in TMS under the QA lead's own account (TMS user 4) on 18 Dec 05:37 UTC, alongside the SV-14445 investigation
  (https://shopview.atlassian.net/browse/SV-14445 — read its status live before reporting). Steps read live from TMS 19 Dec: each needs its own
  "BT-T<n> Fleet / Payer / New Payer" customers (COD) and a Complete work order with one $100 part line (T1 also a $150 work-order discount;
  T3 an Approved work order with no deposits; T4 a "Held Payer" on Credit Hold), then a Bill To change followed "straight away" by Create Invoice /
  Add Deposit / Continue / a double-click.
- Facts from the SV-14445 notes (branch origin/claude/heic-upload-iphone-test-sz7h5p, build/sv14445-billto-discount-race-2026-12-18/FINDINGS.md):
  a work-order discount needs a QuickBooks discount item for the location you are SWITCHED to (Lethbridge / Heavy Duty have none on Staging;
  "US Location" has one); header Create Invoice needs a contact on the work order; at normal speed the app's protections held every time
  (picker locked during checks, the warning's backdrop covers the page, Create Invoice greyed until the Bill To save ends); the fault was
  reproduced only with two requests delayed in the test browser (warning code 3 s, Bill To save 5 s). Scripts there: scripts/seed.mjs, race*.mjs, rec.mjs.
- So: T1 (10006545, EXPECT FAIL SV-14445) is run at normal speed as written AND, as a disclosed comparison only, with the slow-connection delay;
  T2–T5 at normal speed as written ("within about a second"), by script, at US Location if a discount or QuickBooks item is needed.

## 5. 309188 (case 10005484) — plan for the final pass (19 Dec, Rule 157 ladder before any question)
- Its record S2-43587 (invoiced 9 Dec, before the release) was reversed and re-invoiced in the first pass, so it no longer exists in the needed state.
- Rung "change the data": find another work order at "Staging Heavy Duty - 9919" invoiced BEFORE Bill To reached Staging (16 Dec), unpaid, its customer billing itself; run the same steps on it with a new customer to change to; the result names the substitute record and says why (Expected unchanged, Rule 114). Needs a Staging API read, so it runs at a break (one sign-in at a time).
- Only if no such pre-release invoice exists: put it to the QA lead (keep the 17 Dec Staging pass, or leave it unrun), with that as the evidence.

## 6. Portal refund / card-reader tests (found 19 Dec in the final pass: skipped in section 15 without their switches)
587675 (10006520), 614204 (10006526), 614205 (10006527), 614206 (10006528): run as queue e2e_stg22.sh did — `BT_NEW1216=1 BT_EV1216=<dir> BT_MAILBASE="$(cat /tmp/claude-0/mailbase)"`, source portal-stg-run.env, `tests/15-customer-portal.spec.ts --grep "@c10006520|@c10006526|@c10006527|@c10006528"`, Staging Lethbridge; then read the emails in the mailbox (Gmail connector) and judge by hand. 10000845 (section 16) needs `BT_NOQB_LOCATION="Staging Lethbridge"` (e2e_stg2_extra.sh).
