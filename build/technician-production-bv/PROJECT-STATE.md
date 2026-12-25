# Technician Production (old name "Sales By Technician") - build verification state

- Asked for by the QA lead on 25 Dec 2026. QA site: sv13755. Build when started: **v26.50.1-9c5014a**.
- Tests: test tool folder 10000216, 318 tests, all ours, none automated. Run 90 holds 311, no results yet (25 Dec 2026, 15:18 UTC). First build verification ever.
- 7 not in the run: C10006222, C10008058, C10008064, C10006320, C10006378, C10006237, C10006263 (all on hold).
- Requirements copy read: `build/technician-production-bv/PRD-v35.md` (version 35). Tests were written from v21/v23 on 14 Dec and partly updated on 25 Dec against v33.
- Tests were being edited by the test-writing session on 25 Dec up to 14:38 UTC: read live again before any change (Rule 129).
- Lane limits: confirm labels, routes, settings, set-up; never run a test or judge a result.
- Walk scripts: `build/technician-production-bv/probe/`.

## Set-ups proven on the site (25 Dec 2026, own records only)
| What the tests need | Proven? | How, in the site's own labels |
|---|---|---|
| A technician | Yes | Settings → Staff → New Staff Member; first name, last name, email, Role Technician, a department, Location, Time Clock on (Technician turns on by itself) |
| Sign in as that technician | Yes | the invitation mail → Accept Invitation → "Set credentials to start using ShopView" → Login; after that email + password on the sign-in page |
| A clock record of an exact length, for anybody | Yes | Reports → Timesheet Activities → New: Select Staff, Work Order, Line, Start, End typed like "Dec 24, 2026 11:00 PM". No sign-in as the technician needed. Across midnight it makes two records |
| A line marked Complete | Yes | needs a Tech story; the last line also needs the Mileage |
| Technician deactivated | Yes | staff window → Deactivate Account, no question asked |
| Technician deleted after CLOCKED work | **No, the site refuses** | Delete is grey: "This staff can't be deleted, they have tasks records history."; from a window opened before the clocking: "Staff is being used elsewhere. Please try to resolve this." |
| Technician deleted after being only ASSIGNED | Yes | Delete → "Are you sure you want to delete this staff member?" → Delete; the report shows "Deleted technician" (after up to 30 seconds) |
| A labor rate of a chosen price | Yes | Settings → Labor Rates → New Labor Rate: Name, Rate; belongs to the active location |

Tests that delete a clocked technician (state the site does not allow, Rule 126): C10006211, C10006212, C10006269, C10006282, C10006283, C10006345, C10006363, C10006379, C10006458. C10006270 and C10006271 use an assigned, never-clocked technician and are fine.
