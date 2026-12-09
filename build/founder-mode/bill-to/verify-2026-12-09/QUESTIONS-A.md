# Bill To, worker A (customer and work order side): PO questions, 9 Dec 2026

**None.** No source in scope A leaves an expected behaviour open.

## Why Story 15 (the 11 cases held on Internal Work Orders) needs no question

PRD v27 Story 15, Dependency: *"If Internal Work Orders is in when Bill To is built, this story ships with Bill To. If not, it is
deferred to ship with Internal Work Orders or right after it, and Bill To ships without it."* SV-13236 says the same ("Story 15 ships
with Bill To only if Internal Work Orders (SV-11665) is on develop when Bill To is built"), and tech plan rev 4 Phase 9 checks it
"when Phase 8 is done".

Facts that settle it: Internal Work Orders ships on its own in release 26.50.0 on 10 Dec 2026 (#release-comms-26-50-0); Bill To ships
in a later release (SV-13498, 9 Dec: its prep PR goes "in the release before Bill To"); and the Bill To build already carries Story 15
behaviour (Nikola Milosevic's 8 Dec question 1 "Built (A)", and Chris Ward's sheet answer 30: "Nikola adds the open part sale check and
the new wording", now PRD v27 S15-R6 and message I1). So Internal Work Orders is in when Bill To is built, and the PRD's own rule ships
Story 15 with Bill To. The old hold line ("runs only when Internal Work Orders ships with Bill To (Story 15 is deferred otherwise)")
describes a situation that no longer exists; the drafts release the 11 cases with
`AUTOMATION: Not available on Build to test Yet - Last checked 12/9/2026` and keep the precondition "Use a build that has Internal
Work Orders". If Product were to defer Story 15 after all, that would be a new decision and the cases would go back on hold.

## For the QA lead (not PO questions)
- 10005187 is Vladimir Tomovic's case: editing even its AUTOMATION line needs your go-ahead (Rule 123).
- Folder: the released cases could move back from "Held on Internal Work Orders - 26.50.0" to "Internal and No Charge work orders"
  once 26.50.0 is out (your 9 Dec folder rule); the drafts carry `recommend_section_id` 10000049 and do not move anything.
