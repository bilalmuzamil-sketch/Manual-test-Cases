# Chris Ward, changed answers of 29 Dec 2026 (word for word)
Pages: "Sales by Technician questions" https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci (questions 27, 30, 39, 44) and "Technician Production PRD Review" https://claude.ai/artifact/TknEYSoJJ6o5N7LdQKwFVd (question 13). Read 29 Dec 2026. Every earlier answer to these five is replaced.

## q27-b2 (updated 2026-12-29T15:05:49.680204Z)

- at: 2026-12-29T17:30:00.000Z
- choice: b
- n: 45
- note: This replaces my earlier answer: the switch is back. There are two, set per shop: one for the report and one for the My Timesheets card. Both are off for every shop at release, and new shops start with them off. ShopView turns them on: a few pilot shops first, for one pay period, then every shop. This is the new Story 0 in PRD version 45 (S0-R1 to S0-R5). It is not on the QA site yet. Please replace the test "Every shop has the report with no setting to turn on" with tests of Story 0.
- q: q27

## q30-b2 (updated 2026-12-29T15:05:49.688315Z)

- at: 2026-12-29T17:30:01.000Z
- choice: b
- n: 46
- note: Update for PRD version 45: your example stays the same, so Ana still gets all 2.00 hours. What changed: a technician who has finished work can no longer be deleted, only deactivated (S4-E5). So the part of my answer about lines finished before the delete now applies only to technicians deleted before the release (S4-E5b). The new block is not on the QA site yet.
- q: q30

## q39-b2 (updated 2026-12-29T15:05:49.694491Z)

- at: 2026-12-29T17:30:02.000Z
- choice: a
- n: 47
- note: The dash is on the QA site now, so you can run this check. The rule is S6-R12 in the PRD: a fixed-price line, or a line with neither a labor rate nor a rate amount, shows the dash. A labor rate of $0.00 shows $0.00.
- q: q39

## q44-b2 (updated 2026-12-29T15:05:49.700968Z)

- at: 2026-12-29T17:30:03.000Z
- choice: b
- n: 48
- note: Still the same: those screens stay as they are today. The one exception I named, Edit Line on a reopened line, is gone. S4-E5c was removed in PRD version 45, because a technician who has finished work can no longer be deleted.
- q: q44

## q13 (updated 2026-12-29T15:05:13.192975Z)

- at: 1798468032640
- choice: 
- note: Changed on 2026-12-29 (PRD version 45): a technician who has finished work can no longer be deleted, only deactivated (S4-E5). So the rules for a deleted technician on a reopened line are gone, along with S4-E5c and S4-E6. Technicians deleted before the release still show on the "Deleted technician" row. Please set aside the tests written for the earlier answer.
