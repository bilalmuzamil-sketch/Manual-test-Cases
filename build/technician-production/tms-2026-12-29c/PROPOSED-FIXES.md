# Proposed wording fixes, NOT WRITTEN, waiting for the QA lead (29 Dec 2026)
1. 10008604: "Prepare this test over a weekend and run it from Monday to Friday, in one sitting." -> "Run this test from Monday to Friday, in one sitting."; "invoiced last Saturday and one invoiced last Sunday" -> "invoiced with last Saturday as the Invoice Date and one with last Sunday as the Invoice Date" (made the same day). Basis: Invoiced counts by invoice date (S3-R3); 10006384 passed with an Invoice Date in last month.
2. 10006298: "Prepare this case in the month before you run it ..." removed; "Both lines are marked Complete and their work orders are invoiced, all last month" -> "The clock records are typed in with a date in last month (Reports -> Timesheet Activities -> New). Both lines are marked Complete and their work orders are invoiced, with a date in last month as the Invoice Date."
3. 10008648: add "Have a customer named "TP-S5-62 Customer"." before the work order.
4. Last line "Not available on Build to test Yet" -> "AUTOMATION: READY" on 10008404, 10008405 (both Passed), 10008406, 10008407: the site has what they need.
5. Run 90 description: 40 staging tests, 11 on hold.
