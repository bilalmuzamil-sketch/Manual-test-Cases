# FM - Sales by Technician: source check of 26 Dec 2026 (Chris Ward's message about version v26.52.3-c7d8395)
| Source | Now | Handled before | Result |
|---|---|---|---|
| PRD (Confluence 1042710552) | v37 | v37 | body identical to our saved copy |
| Technical plan (1102970919) | v3 | v3 | body identical |
| Design (7XW1BTKe...) | 1798207566-634d | same | unchanged |
| Epic SV-12778, 11 stories | newest change 25 Dec | read 25 Dec | one new comment on SV-13755 (Nikola Mitrovic, draft PR 5336); no new ticket |
| Chris's question page | last answer 25 Dec 15:00 UTC | same | nothing new |
| Slack, Chris Ward, 26 Dec 20:03 UTC | new | - | read in full, with the messages of 26 Dec around it |
| Code of the version (branch SV-13755-technician-production, c7d8395) | read for facts and labels only | - | no expected result taken from it |
| TMS | 333 tests, run 90 329 tests: 327 not run, 1 passed, 1 skipped | - | tests with "Too many lines", Retry or the switch: none |

## Chris's points against the tests
| Point | Covered? | What to do |
|---|---|---|
| Figures rebuilt | yes, all figure tests | run again on the new version; no wording changes. C10006261 already says "one of the three" |
| Leftover cent may move | partly | new S4-36 |
| Lines load on expand | not above 500 lines | new S6-39, S6-40, S6-41 |
| "Too many lines to show" | no | not reachable by hand (one technician needs over 50,000 lines); question 28 |
| Error with Retry | no | new S9-11, S6-42, staging only: on QA a lost connection shows "QA env is sleeping" and leaves the page |
| "Too many reports are running at once" | no | not reachable by hand on QA or staging (40 at once per user there); question 28 |
| On/off switch | contradicts PRD "no feature flag" and C10006205 | new S9-12, S11-27; question 27 |
| Deleted technicians stay on finished lines | C10006270, C10006271 | new S4-35 (saving the line again); question 30 (deleted while the line is open) |
| Renamed addresses and test ids | no manual test uses them | for the automated tests |

## Tests whose set-up no longer works on the new version
C10006205, C10006198, C10006351: they make a second organization, where the switch is off. The code has no migration that turns it on. C10006198 and C10006351 need the line "Technician Production is switched on for this new organization". C10006205 waits for question 27. All three were edited by the build verification session on 25 Dec, so the QA lead decides (his 5-day rule).
C10006378 (passed 26 Dec) ran on the older version.
