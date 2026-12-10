# Why our Jira tickets ended "Obsolete" — review of 10 Dec 2026, and the check that now stops each cause

QA lead, 10 Dec 2026: *"make sure that the defects you file should be real defects and not your mistakes, and also learn from your mistakes to
never repeat them and create a strategy around them to protect repeating the same mistakes when you had to mark your jira defects obsolete after
once creating them, such mistakes can cost me my Job."*

**What was read:** every SV ticket reported from his Jira login and now in status OBSOLETE, created since 1 Aug 2026 — **163 tickets**
(JQL `project = SV AND reporter = currentUser() AND status = Obsolete AND created >= 2026-08-01`, two pages, 100 + 63). **78 carry comments; all
78 comment threads were read in full** (`obsolete-tickets.json`). **85 have no comment at all**, so why they were closed is not recorded
(most are the early-August Report Suite / Schedule batch closed on 9 Aug); they are counted, not classified.

## The causes (78 tickets with a stated reason)

| # | Cause | Tickets (examples) | What would have stopped it |
|---|---|---|---|
| C1 | **Our own set-up or instrument made it** — a record made behind the screen, a setting left on (legacy layout), a filter left on, our clock/zone, a selector/pointer | SV-14079 (", ," remit = invoice made behind the screen), SV-9927 (Legacy layout switch on), SV-9774 (filter disabled), SV-8923 (test started wrong), SV-8821, SV-10277/10279 (misread scores), SV-12540 | Re-make the whole state **through the screen**, list every setting that could cause it and show each one's value; `finding_gate.py` instrument proofs |
| C2 | **Production does the same** — existing behaviour, not caused by this work | SV-12853, SV-13897, SV-13898, SV-9803 (same code on production), SV-11393 (re-homed: same on production), SV-10199 / SV-10110 (old version could not either), SV-12404 (only on QA test sites) | Same steps on **production that day**, screenshot of both (Rules 121, 143, 146) |
| C3 | **Already decided / accepted as built** — a PO or designer had already ruled (Slack, PRD note, a later PRD line, another ticket) | SV-12546 (decided in Slack 4 Nov), SV-12208 (decided + built in SV-11441), SV-10340 (PRD comment explains it), SV-13906 / SV-13838 / SV-8951 (PRD updated or PO said keep), SV-10320 (spec gap, PO), SV-10475 | Read the **whole current PRD section incl. notes and comments**, search Slack + Jira for the topic, read the newest PO statements **before** writing |
| C4 | **The app's standard pattern** — the build follows how the rest of ShopView works; only the design/PRD picture differs | SV-11396 (standard toast), SV-13860 (standard ellipsis), SV-13839 (standard tooltip), SV-11753, SV-10061, SV-9919 | Compare with **two other screens** of the app; if the build matches the app standard and only styling differs ⇒ a PO question on the sheet, never a ticket |
| C5 | **Not reproducible** when someone looked (fixed meanwhile, or never real) | SV-11868, SV-11229, SV-11230, SV-12161, SV-8847, SV-8848, SV-10993 | Reproduce **twice on the current build, minutes before filing**, on a settled page; record the build |
| C6 | **Duplicate** | SV-10640, SV-10634, SV-10556, SV-10330, SV-9777, SV-11122 | JQL on the feature for the last 30 days (any reporter), every result read |
| C7 | **Wrong ticket type / place** (re-filed, the first one obsoleted) | SV-9993…SV-10000 (8 Tasks → Story Defects), SV-9799, SV-9800, SV-9802, SV-9797 | Story Defect · owning story · Medium, checked before the create call |
| C8 | **"Cannot be tested" filed as a defect** — a test-data or test-route problem raised as a product fault | SV-13896, SV-13897, SV-13898 | Never a ticket: seed it (Rule 107) or ask the QA lead / PO |
| C9 | **Not reachable by a user** (only by a direct request) | SV-11276 | Show it happening **through the screen** |
| C10 | **Feature moved / changed since** | SV-8844, SV-8820 | Read the newest PRD/story before filing (C3) |
| C11 | **The feature is not in the build being tested** (new 10 Dec risk: the sv12289 portal build may lack the Bill To portal stories) | — (prevented: none filed) | Prove the build contains the feature's code (repo commit / build marker) before judging it |

**Biggest groups:** C3 + C4 (already decided / app standard) and C1 + C2 (our set-up / production does the same). These four are about
**not checking before writing**, not about testing badly.

## The strategy — a gate, not a promise

`build/testing-tools/genuine_gate.py --check <folder>` must exit 0 before **any** defect is filed or put to the QA lead. It reads
`<folder>/GENUINE.json` and refuses unless every cause above has its own written answer and evidence, and none of the answers says the finding
is one of those causes. `--template <folder>` writes the form; `--selftest` proves it refuses and accepts what it should. It sits beside
`finding_gate.py` (instrument, C1) and `comparison_gate.py` (production comparisons, C2), which it requires where they apply.
