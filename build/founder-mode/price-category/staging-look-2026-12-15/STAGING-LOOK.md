# FM - Pric/Category: does Tiered Pricing (now on staging) change anything in our suite? — 15 Dec 2026

Asked by the QA lead (15 Dec 2026): Tiered Pricing was opened only to see whether it changes anything for the FM - Pric/Category suite; no
Tiered Pricing case is ours to change. Rule 146 (amended): design vs PRD first (done 14 Dec: Tiered Pricing PRD v38 read 100%,
DESIGN-COVERAGE-2026-12-14.md); staging opened only because Tiered Pricing is now there and production does not have it.
**Look only. Staging is never an expected result (Rules 57, 113).**

Conditions: staging build `v26.50.1-cfa5025`, 15 Dec 2026 ~06:00 UTC, Staging Heavy Duty - 9919, DEV MODE Admin, 1600×1000.
One write happened by itself: opening the Matrices tab made the app save the Admin user's list view preference
(`PUT /api/users/me/preferences/settings-pricing-matrices`); no record was created or changed.

| Our question (Chris Ward, page DLRzrW9RzvJgE97bgj5Rek) | PRD v23 says | Staging shows (reference only) | Effect on our cases |
|---|---|---|---|
| Q1 Categories / Matrices sorting moved to Tiered Pricing? | Story 1 Categories (with QuickBooks column), Story 2 Matrices | Categories list: Category, Pricing Matrix and one column per tier, no QuickBooks column (09-categories.png) | None: the 24 cases are already parked in "Not in this release - moved to Tiered Pricing" |
| Q2 Fixed Rules tab label | "Fixed rules (N)", one space before "(" | "Tiers(32) New · Matrices(31) · Fixed Rules(315)": no space, "Rules" capitalised (06-fixed-rules-clean.png) | None: the label case stays held on Q2 |
| Q3 Tiers tab and back keeps the sort | S3-R12c | Page opens on Tiers. Fixed Rules sorting is not on staging (clicking "Part Number" changes nothing, 07), so this cannot be seen | None: case S3-21 already written for the three-tab page; held on Q3 |
| Q4 shared search | Matrices and Fixed Rules share one search term | Not shared: "Brake" on Matrices narrowed it from 30 rows to 3; Fixed Rules then opened with an empty search and all rules (10, 11, 12) | None: stays held on Q4 |
| Q6 how the table is drawn | Part number / Category / Fixed price, sortable | Headers "Part Number", "Category", "Fixed Price" (no sort arrows yet), "Search", "Add Fixed Rule"; part numbers not in a fixed-width font (06) | None: stays held on Q6 |
| (no question) rules under "Uncategorized" | S3-R12b: only rules whose part has a category | A rule under "Uncategorized" is listed; "Uncategorized" is this shop's Default category (it is a row on the Categories list) | None: S3-11 uses its own categories |

Result: **no FM - Pric/Category case changes.** Fixed Rules sorting (SV-11258) is not on staging yet, so none of our cases can run there yet.
