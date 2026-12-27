# Findings, run 90 on sv13755 (v26.52.3-c7d8395), 27 Dec 2026
Each row: what was seen, what the requirement (PRD 1042710552 v38) says, what it is.
| # | Test | Seen | Requirement | Verdict |
|---|---|---|---|---|
| F1 | 10006254 (and 10008057, same set-up) | A "% of Labor Total" fee put on the whole work order ($40.00 on $300 + $100 labor, SS4-20038) is not in Labor Invoiced: the lines read $300.00 and $100.00. Sales By Customer shows the same $40.00 under Adjustments and Labor Invoiced $400.00 | S4-R14: whole-invoice fees and discounts are left out, "as on Sales By Customer"; S4-R20: totals equal Sales By Customer's. S4-R11 is only about LABOR-LINE fees whose line is gone | **Product right, the test's set-up is wrong** (a whole-job fee is not a labor-line fee). Question to the QA lead, no ticket |
## F2 — 10006259: flat part fee / discount counts per piece (test set-up, ask the QA lead)
2 × $50.00 part, $10.00 part discount, $5.00 part fee: the report AND the job itself (SS4-20020) read $90.00 (100 + 5×2 − 10×2). The test expects $95.00. The report agrees with the job, so no defect; the wording of the set-up needs his yes.
## F3 — My Timesheets opens on "Today", some tests expect "This month" (test wording, ask)
10006399, 10006411, 10008085, 10008086, 10008094, 10008095: data of yesterday / the whole month, or "chip still reads This month", without a step that picks This month. The page's range is Today on first opening (code default, as before the feature). PRD S11-N3 only says the last applied range stays.
## O1 — a column heading sorts only when its words are clicked (observation, no defect)
On Technician Production the words of a heading sort; the blank part of the heading and the small arrow beside it do nothing (27 Dec, TP Two Days, Date and Customer). The heading is the part all Sales reports share. The tests say "Click the … column header"; a tester clicks the words. Not filed; check Sales By Customer on production when convenient.
## F5 — 10006450: "with the ShopView logo" (test wording, ask)
The PDF shows the shop's own logo (this test shop has uploaded one). The requirement (v38, S8) names no logo. Proposed words: "with the shop's logo". Everything else in the test holds.
## F6 — 10006468: long technician names (test wording, ask)
The test says each long technician name is "cut with three dots; no name runs over the next column". On the screen the name stands in full on one line; on a technician's own row it may use the empty cells beside it (Date to WO Line are empty there), nothing is covered. Requirement S6-R17: "stay on one line with an ellipsis; the full text shows on hover". Customer and WO Line are cut and show in full on hover.
## F7 — 10006469: the labor rate name in the set-up is too long (test wording, ask)
"TP-D-42 Northern Territories heavy duty fleet rate with a long name" has 67 characters; the site answers "Name cannot be longer than 60 characters." Proposed: "TP-D-42 Northern Territories heavy duty fleet rate long".
## O2 — Expanded PDF: with long names the ELR column breaks "$100.00/hr" after the slash onto a second line (10006470). Readable, no rule broken; told to the QA lead only.
