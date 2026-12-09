# Bill To — build verification on QA site qb1 (prepared 9 Dec 2026; NOT started — waiting for the QA lead's go-ahead)

**Order (QA lead, 9 Dec 2026):** "here is the QA account for Bill to and now we need to build verify the test cases for Bill to in TMS:
https://qb1.qa.shopview.com/login … Just prepare and don't start now, start when I give you a go ahead."

**Prepared (read-only):**
- Sign-in values stored in `/tmp/qa-cookies/qb1-*.txt` (chmod 600, never committed).
- QA site https://qb1.qa.shopview.com runs **v26.48.3-eb29626** = branch `SV-12289-bill-to-feature` at `eb29626812` (its head on 9 Dec);
  product code checked out read-only at /home/user/shopview-billto (finding aid only, Rule 117). Its data server did not answer a
  plain request on 9 Dec (site probably asleep; the sign-in script wakes it).
- TMS folder **10000025 "Bill To"** (under "Founder Mode (September 2026)"): 25 subfolders, **375 tests**, **0 results in any run**,
  25 by Vladimir Tomovic (TMS user 2, never changed), 350 ours; run 62 "Bill To - Execution" holds 371. Survey:
  `tms/survey-10000025-2026-12-09.json`; full text: `tms/bodies-2026-12-09.json`.
- Markers today: 350 "Not available on Build to test Yet" (last checked 12/1–12/8), 11 HOLD for Internal Work Orders (Story 15),
  12 HOLD "runs on production after the Bill To release" (Rule 121 now says staging), 1 HOLD too fast to judge by eye,
  1 HOLD Public API invoice creation switched off.
- Writing session's last state (facts only, branch `claude/slack-session-setup-7v5itm`, `build/founder-mode/bill-to/PROJECT-STATE.md`):
  PRD Confluence 1003585538 **v27** (8 Dec), tech plan rev 4, design 1796330709-a76b, no open PO question.
- This lane has never build-verified Bill To.

**QA lead's answers (9 Dec 2026, before the go-ahead):** documents "Without (Recommended)"; setup "Say what must exist (Recommended)";
release-day tests "Yes, in this pass (Recommended)" (switch the 12 to staging per Rule 121, make Test-SV-12289 records there, write the
before values in; QuickBooks / IBS / AccountingHub sides to ChatGPT); tests that get results during the pass: "No, update anyway"
(no results guard this time; Vladimir's 25 still never changed — Rule 38).
**Waiting for:** the go-ahead to start.
