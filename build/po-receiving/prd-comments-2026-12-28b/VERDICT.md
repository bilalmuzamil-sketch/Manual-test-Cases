# Ammar's PRD comment of 28 Dec 2026, 22:05 UTC (1105920184, items 59 to 153): verdict per item
Read in full (39,524 characters). Latest statement of the PO: "Where this comment differs from any of them, including our December 27 comment, follow this one." It mostly writes down his page answers (15:18 to 21:17 UTC), so the sixth, seventh and eighth lists already carry them. Method: every quoted text searched in all 1,833 tests (1,714 live and 119 new drafts) (quotes_check.py), then the behaviour of each item searched and the doubtful tests read (find.py).

## New tests or changes (added to the eighth list, group 4)
| Item | What was missing | Now |
|---|---|---|
| 105 | "Syncing…" while a vendor invoice is sent, no Retry then | PR-F8-4-01 |
| 116 | the part already has a Draft PO line with 3 | PR-F8-4-02 |
| 118, 117 | unconnected location against two different company books | PR-F8-4-03 |
| 144 | location switch with an unsaved row | PR-F8-4-04 |
| 114 | Open API keeps the alternate number that was sent | PR-F8-2-13 extended |

## Already tested (main tests)
59 F5-5-21 to -33 and F6-3-04 · 60 F6-3-05 and the S17 tests · 61 F6-1-03 · 63 F6-1-37 · 64 F6-3-16 to -29 · 65 F6-1-35, -36, F6-4-24 to -27 · 66 F5-2-09 · 67 F6-1-07 to -12 · 68 F6-1-21 to -24 · 69 F6-1-25 to -28 · 70 F6-1-33, -34 · 71 F6-1-01 · 72 F6-2-07 to -10 · 73 F6-2-11 to -13 · 74 F6-2-14 to -17 · 75 F6-2-01 to -05 · 76 F6-2-18 to -21 · 77 F6-2-22 to -25 · 78 F6-1-13 to -20 · 79 F6-2-06 · 80 F6-3-06 to -15 · 81 F6-3-30, -31, -36, -37 · 82 F6-3-38 to -46 · 83 F6-3-47 to -53 · 84 F6-3-01, -02 · 85 F6-3-54 to -59 · 86 S3-13, S3-48, A2-32 · 87 F5-1-40, F5-2-07, F6-3-60 · 88 F5-4-37 · 89 S11-07, F6-3-09 · 90 F5-3-24, F5-4-46, -47, TP-A-19, -20, TP-B-04, -05, A2-12 · 92 F5-1-43 · 93 F5-1-36, -37 · 94 F5-1-42 · 95 and 124 F8-1-04 to -06 · 96 TP-A-01 · 97 F6-4-01 to -04 · 98 F6-4-05 to -07, F5-3-20 · 99 F6-4-08 to -12 · 100 F6-4-13, -14 · 101 F6-4-15 to -18 · 102 F6-4-19 · 103 F6-4-20 to -23 · 104 F6-4-28 to -31 · 105 (rest) F6-4-32 to -36 · 106 S9 and S18 tests, "once released" is gone · 107 F7-4 · 108 F7-1 to -3 · 109 F8-3-03 to -06 · 110 F8-1-01 to -03 · 111 F6-1-31, F8-1-07 to -09, S15-S17, S15-S18 · 112 F8-3-07 to -13 · 113 F8-3-17 to -20 · 114 F8-2-07 to -13 · 115 F8-3-22 to -27 · 116 F8-1-21 to -24 · 117 F8-2-14 to -21 · 118 F6-2-26 to -28, F8-2-24 to -29 · 119 F8-2-30 to -35 · 120 F8-3-31 to -37 · 121 F8-1-10 · 122 F5-4-18, -19, S13-58, S13-139 · 123 F8-3-01, -02 · 125 F8-1-11 to -14 · 126 F8-2-01 to -06 · 127 F8-1-15, -16 · 128 F8-3-14 to -16 · 129 F8-1-17 to -20 · 130 F8-3-21, -49 · 131 F8-3-28 to -30 · 132 F8-2-22, -23, S19-04 · 133 F8-1-25 · 134 F8-3-42 to -48 · 135 F8-2-36 and six changed tests · 136 F6-1-29, F8-1-26 to -28 · 137 S6-40, S6-52 · 138 F8-3-38 to -41 · 139 S19-03, F8-2-22 · 140 S5-20 · 141 S15-S11 (the PO menu lists no Cancel), S5-09 · 142 INV-095 · 143 S1-95, F5-1-35, S2-11 · 144 (reload) S1-105 · 145 S5-18 · 146 S6-62, A2-15 · 147 S6-59, A2-14 · 148 S4-11 · 149 S6-12, F5-3-12 · 150 S1-49 · 151 S1-146, S1-138 · 152 S2-59, F5-2-04 · 153 D-50, D-70, D-72, D-73, D-74

## No test, with the reason
- 62: status of tickets. SV-14295 must ship before or with the feature; he asks Milan who builds it and when. 31 tests stay on hold.
- 91: rule of precedence (PRD and comments above the prototype). Already how the suite works.
- 110, last part: a part taken off its PO before the release "may" have no record, so either result is allowed and a tester can't judge it. Developer check.

## Our four small questions
1 (reserved PO with a job's part, part for another job): ANSWERED by 111 (a reserved PO placed by phone counts as the job's PO once it holds its part) with 95 and 124 (another job's part goes on that job's own PO). Withdrawn before it was asked.
3 (import quantity under an alternate number): ANSWERED by 114 (the number "means the same part" in the import). Withdrawn before it was asked.
2 (duplicate hold and "Not A Separate Vendor Invoice"): still open; 117 names only delete, number and vendor.
4 (Parts Velocity and Inventory Value): 134 gives the rule for a row that adds up a known and a missing cost; still open is which amount these two stock reports count as known.

## For engineering (he asks Milan; not ours to file)
SV-14295 (62) · Accounting Hub's answer (120) · a work order with two POs on staging for PR-F8-1-10 (121) · a missing ticket for the Open API hold status and placed state (139) · Cost Pending in the reports the plan leaves out (59, 12 tests)
