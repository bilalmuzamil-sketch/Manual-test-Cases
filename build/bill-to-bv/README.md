# Bill To — build verification on QA site qb1 (DONE 9 Dec 2026, build v26.48.3-eb29626)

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
  PRD Confluence 1003585538 **v27** (8 Dec) — **v35 exists (15 Dec); source verification against it is due at the next Bill To feature check (QA lead, 16 Dec), see `build/OUTSTANDING-ITEMS-REGISTER.md` 2026-12-16**, tech plan rev 4, design 1796330709-a76b, no open PO question.
- This lane has never build-verified Bill To.

**QA lead's answers (9 Dec 2026, before the go-ahead):** documents "Without (Recommended)"; setup "Say what must exist (Recommended)";
release-day tests "Yes, in this pass (Recommended)" (switch the 12 to staging per Rule 121, make Test-SV-12289 records there, write the
before values in; QuickBooks / IBS / AccountingHub sides to ChatGPT); tests that get results during the pass: "No, update anyway"
(no results guard this time; Vladimir's 25 still never changed — Rule 38).
**Go-ahead given 9 Dec 2026** ("Go Ahead, and be fast…"; later "Continue un attended", and full authority to unblock).

## Result (9 Dec 2026)
- Folder now holds **385 tests** (the source-check session on `claude/slack-session-setup-7v5itm` added 11, deleted duplicate 10005351 and
  released the 10 Internal Work Orders tests during the day; its write record: `build/founder-mode/bill-to/verify-2026-12-09/WRITE-RECORD-2026-12-09.md`
  on that branch). Run 62 = 385.
- **351 ours written** in two guarded rounds + 3 small fixes (`apply/write-log-round1.jsonl` 303, `apply/write-log-round2.jsonl` 51 — 3 of them
  re-writes to add the AccountingHub hold —, `apply/write-log-fix3.jsonl` 3); every write read back equal; run 62 moved to the new versions each time.
  Round 1 skipped 37 that the source-check session had changed after my first read; round 2 planned them from a fresh read.
- Final read-back (`apply/final_check.py`, `tms/bodies-final-2026-12-09.json`): all 351 carry the qb1 line — 310 "Last checked", 41 "Partly checked"
  (what was not seen is named in the line). Markers: READY 327; HOLD customer portal 10; HOLD not manually testable (Public API) 7; HOLD
  AccountingHub 4; HOLD Public API invoice creation 1; HOLD waiting on the PO 1; Not available (production comparison) 1.
- Gates on the 351 (`apply/gates-final.txt`): **0 READY tests flagged**; the 11 flagged are HOLD tests (portal / Public API).
- Not touched: Vladimir's 25 (Rule 38) and the 9 release-day tests the staging worker wrote (`staging-before/BEFORE-VALUES-2026-12-09.md`).
- Labels seen: `build/OBSERVED-UI-LABELS-qb1.md` (qb1 + QuickBooks sandbox). Evidence `probe/q01`–`q21`, `qbo/z01`–`z04`.
- Settings changed and restored on qb1: Internal Work Orders switched on to read its labels, then off again (q19, final state read back off).
  Throwaway customers "Test-SV-12289 Payer" / "Test-SV-12289 Branch" made and deleted (q12–q14).

