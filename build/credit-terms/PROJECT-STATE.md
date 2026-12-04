# Credit Terms (SV-11638 epic area) — execution of TMS run 66

- **TMS run:** https://tms.shopview.com/runs/66 "Credit term - Testing - Temporary Run" (created by user 4; 360 items). QA lead 4 Dec 2026: run the tests in TMS (TMS replaced TestRail); continue unattended.
- **Site:** QA site https://sv-11638-credit-te-fedc26.qa.shopview.com (build v26.48.1-ab5ea0b on 4 Dec). Sign-in = the site's DEV MODE quick-login Admin (the QA lead's cookies carried no session). Location "South Dallas Service Center" (America/Edmonton).
- **Tools:** `run66/qalib.mjs` (browser + wake + quick-login), `run66/tms_push.py` (results + pictures into TMS, rules 122/130/132/135/113), `run66/items.json` (all 360 items), `run66/cases/<item>.json` (full case content), probes `run66/p*.mjs`.
- **Scope:** treated as GENERAL scope (own requirements) — not asked yet (QA lead away); say so in the report.
- **No Jira tickets** without the QA lead's per-ticket approval (62/113). Failed results carry "ticket held with the QA lead".

## Progress
- 4 Dec ~03:06 UTC — 333749 Passed (first test, proof TMS works).
- 4 Dec ~03:40 UTC — S1 batch g1 Passed: 333753, 333755, 333757, 333758, 333760–333764, 333767, 333771 (`R-g1.json`). Site facts: 18 active terms (12 standard + testers' terms), 0 inactive; the DEFAULT term is "Credit 5" (a tester's term), not COD ⇒ tests whose setup needs COD as default (333765, 333772, …) need COD set back as default first.
- Left in S1: 333750 (needs a deactivated term), 333751/333752 (need terms A–E / deactivated terms), 333754 (terms with 1/2/3 customers), 333756 (exact steps Name→Due→Due with a day-10 term), 333759 (terms with 1/365 days and days 1,2,3,11,12,13,21,22,23,31), 333765/333766 (default tag), 333768 (long name), 333769 (switch location), 333770 (no Settings Finance), 333772 (row menus), 333773/333774, 333775–333782 (roles).
- 4 Dec ~04:10 UTC — Seeded 19 "ZZ …" terms through the New Credit Term form (`s1_seed.mjs`; ZZ A Net 10, ZZ B Net 30, ZZ C/E Day 1, ZZ D Day 22, ZZ Net 14, ZZ Day 10, ZZ Day 5, ZZ Net 1, ZZ Net 365, ZZ Day 2/3/11/12/13/21/23/31, ZZ Long Name Wraps To Two Lines (33 days)). Deactivated ZZ Day 5, Net 7, Net 60 (no dialog appeared). Default: was Credit 5 → ZZ Net 14 → now **COD** (dialog "Make X the default? … Make Default").
- S1 batch g2 Passed: 333750, 333751, 333752, 333756, 333759, 333766, 333772 (`R-g2.json`). Row menus: COD = Make Default + Move Customers; Credit Hold = Move Customers; standard Net = Make Default + Move Customers + Deactivate; shop term = Edit + Move Customers + Deactivate + Delete Credit Term; header "⋯" = Audit Log.
- Held: 333765 (verify tag sits AFTER COD's icons, positions), 333768 (needs a 31-character, 14-day term set as default).
