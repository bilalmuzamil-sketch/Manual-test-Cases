# Tiered Pricing (epic SV-11692): questions 32 and 33, observed on staging 14 Dec 2026

Observed on one build, one date: staging `v26.50.1-d05a5e0`, 14 Dec 2026, 15:02–15:11 UTC, Staging Heavy Duty - 9919, admin quick-login, 1600×1000.
**These are observations of the build, not expected results (Rule 57).** Questions 32 and 33 stay open on the PO's sheet; these
facts are offered to the PO / QA lead to rule on. Checked by the parent session against q32b-04 and q33-03 and run-log-q33.txt.

## Why staging and not a QA branch
- Slack #fs-tiered-pricing-v1 (read only), Stefan Vukovic, 2 Dec: QA sites were sv12904 (Tiered Pricing) and sv11718 (reports).
- Same channel, 11 Dec: "Tiered Pricing (SV-12904), the reports (SV-11718) and the parts cost fix (SV-14052) are on staging, with all data steps done."
- Jira: SV-12904 TESTING STAGE; every story of SV-11692 "Merged to Staging".
- 14 Dec: sv12904 / sv11718 and their API hosts no longer resolve. qb = sv7828, qb1 = sv12289, qb2 = sv13102 (other tickets).
- Feature present on staging: Settings › Pricing has Tiers(32) / Matrices(31) / Fixed Rules; General Matrix with Default badge; matrix page with "Categories:" line, Work Order Matrix / Part Sale Matrix tabs, Price Part Simulator; Categories list has a Pricing Matrix column.

## Test data (all removed 15:11 UTC, read-back empty, Matrices count back to 31)
Categories "ZZAUTOTEST TP1214 Cat A/B/C/D"; "ZZAUTOTEST TP1214 Matrix 1" (Cat A, Cat B, Default 50%); "… Matrix 2" (Cat C, 20%); Cat D on the General Matrix.

## Q32 — category page between the pick and Save
**Observed:** the category's page and its Categories-list row keep the OLD matrix until Save; nothing is sent to the server until Save; Cancel asks "Discard these changes?" (Keep Editing / Discard Changes) and after Discard Changes everything still shows the old matrix.

| # | Action | Screen |
|---|---|---|
| 1 | Tab 1: open Matrix 1 | "Categories: … Cat A, … Cat B" (q32-01) |
| 2 | Tab 2: open Cat C's page | Pricing Matrix "… Matrix 2" (q32-02) |
| 3 | Tab 2: Categories list, search "TP1214" | A→Matrix 1, B→Matrix 1, C→Matrix 2, D→General Matrix (q32b-01) |
| 4 | Tab 1: Edit › Categories picker › search "TP1214 Cat C" | "Select all · 2 selected · … Cat C · Now: … Matrix 2 · Clear selection" (q32-03) |
| 5 | Tick Cat C, close picker | "3 selected"; bar "1 change", Cancel, Save (q32b-02) |
| 6 | Tab 2: Cat C page, not reloaded | "… Matrix 2" (q32b-03) |
| 7 | Reload Cat C page, before Save | "… Matrix 2" (q32b-04) |
| 8 | Categories list before Save | C → "… Matrix 2", "20% markup"; all rows unchanged (q32b-05) |
| 9 | Tab 1: Cancel | "Discard these changes?" Keep Editing / Discard Changes (q32b-06) |
| 10 | Discard Changes | "Categories: … Cat A, … Cat B" (q32b-07) |
| 11–12 | Cat C page; Categories list | Matrix 2; same as step 3 (q32b-08, q32b-09) |

No POST/PUT/DELETE between steps 4 and 12. First pass (C and D picked together): "4 selected", "2 changes", both pages unchanged before Save (q32-04..q32-11). Control: after a Save, Cat D's page shows "Pricing Matrix: … Matrix 1" (q33-06).

## Q33 — Save that only adds a category to a matrix pricing other categories
**Observed: no Change All question.**

| # | Action | Screen |
|---|---|---|
| 1 | Open Matrix 1 | 2 categories (q33-01) |
| 2–3 | Edit › tick Cat D ("Now: General Matrix"), grid untouched | bar "1 change" (q33-02) |
| 4 | Save | no dialog at 0.6 s or 3 s; PUT 200; toast "ZZAUTOTEST TP1214 Matrix 1 saved 1 change: ZZAUTOTEST TP1214 Cat D added. Parts already on work orders keep their prices." (q33-03, run-log-q33.txt) |
| 5–6 | After Save | "Categories: … Cat A, … Cat B, … Cat D"; Cat D page → Matrix 1 (q33-05, q33-06) |
| 7 | Control: change Default's first range 50 → 55, Save | "Change Prices in 3 Categories?" — "The ZZAUTOTEST TP1214 Matrix 1 matrix prices 3 categories:" … "Saving changes prices in all 3. Parts already on work orders keep their prices." Cancel / Change All (q33-07) |
| 8 | Cancel, Discard Changes | not saved |

## Not observed
- Q33 with a category taken from another non-General matrix as the only change; category added together with a grid change.
- Work-order part prices between the pick and Save (cases S3-17 / S3-18).
- Production.
