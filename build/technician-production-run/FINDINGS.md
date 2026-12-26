# Findings, run 90 on sv13755 (v26.52.3-c7d8395), 27 Dec 2026
Each row: what was seen, what the requirement (PRD 1042710552 v38) says, what it is.
| # | Test | Seen | Requirement | Verdict |
|---|---|---|---|---|
| F1 | 10006254 (and 10008057, same set-up) | A "% of Labor Total" fee put on the whole work order ($40.00 on $300 + $100 labor, SS4-20038) is not in Labor Invoiced: the lines read $300.00 and $100.00. Sales By Customer shows the same $40.00 under Adjustments and Labor Invoiced $400.00 | S4-R14: whole-invoice fees and discounts are left out, "as on Sales By Customer"; S4-R20: totals equal Sales By Customer's. S4-R11 is only about LABOR-LINE fees whose line is gone | **Product right, the test's set-up is wrong** (a whole-job fee is not a labor-line fee). Question to the QA lead, no ticket |
