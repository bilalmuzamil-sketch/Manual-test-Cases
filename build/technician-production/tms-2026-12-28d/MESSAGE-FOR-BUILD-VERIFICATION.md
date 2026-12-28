Sales by Technician (Technician Production): please run build verification on the changed and new tests.

Test site: https://sv13755.qa.shopview.com
Test run: https://tms.shopview.com/runs/90 (435 tests)
Requirements: PRD "Technician Production Report", version 43
List with a link to every test: Sales-by-Technician-tests-to-verify-2026-12-28.xlsx
https://github.com/bilalmuzamil-sketch/manual-test-cases/blob/claude/slack-session-setup-7v5itm/build/technician-production/tms-2026-12-28d/Sales-by-Technician-tests-to-verify-2026-12-28.xlsx

Sheet 1, 70 tests to run again: they passed before, but their content has changed since. The run still shows the old Passed result and the old text, so open each test through its link in the list to read the new text. The column "What changed" says why.
Sheet 2, 49 tests that were never run: 46 are new, 3 are older tests without a result.
Sheet 3, 45 tests not to run yet: 36 need the report on staging, 7 need the change for reopened lines (S4-E5c), 1 waits for an answer from Chris, 1 needs a record that cannot be made on the screens. The column "When" says which.

Your corrections of 28 December (reopening a line with "Authorized", no second Tech stories window, the button names) are kept, and the new tests use them too.
Two tests are expected to fail until SV-15130 is fixed: https://tms.shopview.com/cases/10008394 and https://tms.shopview.com/cases/10008395
Please do not use or change these staging records: S2-54998, S2-54999, S2-55000, S2-55001, S2-55003, S2-55004 and S2-69830.
