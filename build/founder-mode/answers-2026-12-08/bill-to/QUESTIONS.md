# Bill To: what PRD v27 leaves unclear (8 Dec 2026)

Sources: PRD Confluence 1003585538 v27 (8 Dec 2026 13:12 UTC, Chris Ward, "Bilal QA 29-30: D8 order, internal payer refusal"), Chris
Ward's sheet answers 29 and 30 (`slack-2026-12-08/NIKOLA-CHRIS-THREAD-2026-12-08.md`). Diff v26 to v27:
`sources/PRD-DIFF-v26-to-v27-2026-12-08.txt` (D8 row, new S15-R6, new I1, change log).

| Answer | In PRD v27? | Matches? |
|---|---|---|
| 29 (a): D8 names A to Z for any number, the window's link order | D8 row: "The names are A to Z by customer name, the same order as the window's links." for three or fewer | Yes |
| 30 (a): refused while a saved default Bill To or the Bill To on an open work order or open part sale; allowed when only on invoiced work orders | New S15-R6 and I1, word for word | Yes |

Story 15's dependency on Internal Work Orders is unchanged, so the S15 cases keep their HOLD line.

## Questions
None. v27 writes in both answers as given, and nothing else in the page changed.
