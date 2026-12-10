# Regular bug NOT filed — "QB Unexported report cuts off its last column at 1440 px" (from test 296814) — 10 Dec 2026 16:35 UTC

QA lead (10 Dec): file faults not caused by Bill To as regular Bugs (Chris tagged, Staging/production evidence only) — but only real defects.
Checked on PRODUCTION (app.shopview.com, build v26.50.0-fe75959, 1440 px), twice (15:50 and 16:27 UTC, prod/pr11, pr11-r2):
- The table sits in a sideways-scrolling box (`q-table__middle`, overflow auto) 1132 px wide holding a 1158 px table: the last 26 px are off to the
  right until the box is scrolled (prod/pr14/out.json). After scrolling sideways the whole "Mark As Exported" column shows (prod/pr14/1-unexported-items-after-scroll.png).
- Other production reports behave the same way: Sales By Customer and Sales tables run to ~1815 px and scroll sideways (prod/pr13).
Verdict: the app's standard pattern for wide report tables (genuine_gate cause C4) — a ticket would be closed "not a bug". NOT filed.
Consequence for test 296814 (Failed, no ticket): its expected "every column of the report is visible" holds once the table is scrolled sideways; whether
the test means "without scrolling" is a question for the QA lead (the Expected is never edited, Rule 114).
