# Technician Production (old name "Sales By Technician") - build verification state

- Asked for by the QA lead on 25 Dec 2026. QA site: sv13755. Build when started: **v26.50.1-9c5014a**.
- Tests: test tool folder 10000216, 318 tests, all ours, none automated. Run 90 holds 311, no results yet (25 Dec 2026, 15:18 UTC). First build verification ever.
- 7 not in the run: C10006222, C10008058, C10008064, C10006320, C10006378, C10006237, C10006263 (all on hold).
- Requirements copy read: `build/technician-production-bv/PRD-v35.md` (version 35). Tests were written from v21/v23 on 14 Dec and partly updated on 25 Dec against v33.
- Tests were being edited by the test-writing session on 25 Dec up to 14:38 UTC: read live again before any change (Rule 129).
- Lane limits: confirm labels, routes, settings, set-up; never run a test or judge a result.
- Walk scripts: `build/technician-production-bv/probe/`.
