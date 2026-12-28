# Sales by Technician: requirements version 44 against our tests (28 Dec 2026)
Version 44 (28 Dec, 20:39 UTC, "QA questions 35 to 44") writes Chris's ten answers into the requirements. Word-by-word differences: `sources/prd-diff-v43-to-v44-2026-12-28.txt`.

| Point | Verdict | Test |
|---|---|---|
| S4-R6 blank Tech time counts 0.00 | covered | 10008647 |
| S5-R21 link with no location ticked | covered | 10008648 |
| S6-R14a Forgotten tag only on the technician who forgot | covered | 10008069 |
| S7-R21 "(No company)" sorts as its text | covered | 10008650 |
| S8-R4 apostrophe in the CSV only | covered | 10008620 |
| S11-N3 range over 366 days | covered | 10008649 |
| Error handling, connection lost: same text, Retry, empty table | covered | 10008150 |
| Error handling, server error toast | not possible by hand (nobody can make the server fail on screen); recorded in tp_lib NOT_TESTABLE | none |
| S6-R12 fixed-price line shows the dash | CHANGE: both kinds of fixed price ("Fixed Labor Total", "Fixed Line Total") | 10008651 (on hold) |
| S6-R12 line with neither a labor rate nor a rate amount | not possible by hand: ShopView refuses such a line ("Labor or fixed prices must be set.") | none |
| S4-E5c work order page stays | covered | 10008652 |
| S4-E5c Edit Line on a line that was never reopened, and prints, stay | NEW INV-31 (staging; before pictures of 28 Dec in `staging-records-2026-12-28b/`) | new |
| S4-E5c Schedule stays | NEW INV-32 (staging; before picture of 28 Dec) | new |
| S4-E5c other reports stay | covered by the before-and-after tests of every other report (INV-02 to INV-06, INV-13 to INV-28) | live |

Also: Chris's direct message, 28 Dec 20:40 UTC: SV-15130 went to Nikola Mitrovic; he expects defects to be in before release; no release date.
Nothing written to TMS. `python3 build.py` makes LIST.json; readiness gate passes with 0 hard problems.
