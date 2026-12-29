# Ship To: hand-over to the test-running session (29 Dec 2026)
For the session on branch `claude/test-execution-defects-cdrjsq`. From the build verification session. This is information, not an order: check each point your own way.

- Site: staging (v26.52.4-487fd3d when I looked). Run 70 in TMS.
- **Never run yet: C10008661, C10008662, C10008663, C10008664** (the phone number stays in one piece on the prints). Their set-up and steps were seen on staging today. The app writes the phone as "(250) 555 - 0131"; the tests write "(250) 555-0131". The spaces are not a fault.
- 545 tests have a result (all Passed) and 4 are retired: C10005574, C10005682, C10005708, C10005890.
- Wording corrected today in 22 tests, no expected result changed, so no new run is needed for that: C10005536, C10005593, C10005637, C10005673, C10005722, C10007805, C10007806, C10007807, C10007814, C10007820, C10007821, C10007829, C10008370 to C10008379.
- When reading Settings, Taxes after another change: reload the page first. The list is up to 30 seconds old otherwise.
- Shared staging settings (Internal Work Orders, the older invoice layout): put them back after use.
- Still to come, not in the run: 14 drafted tests for SV-15114 (now In Progress). When it reaches staging, C10005583, C10005584, C10005822 and C10005884 change too.
