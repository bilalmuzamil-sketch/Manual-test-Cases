# SV-14855 on Staging: portal access ends when the shop removes a staff member (28 Dec 2026)
Staging app v26.52.4-8ce4030, portal with PR #590 (d27c5e59). Before = Production portal (no fix), 20:38 UTC. API mode, no recording, no technical section. Checklist = comment 84860.
Recall: "portal staff deactivated", "impersonate portal team tools" -> reused the SV-12577 shops, logins and sign-on route.
**State: sections 1 to 4 PASS. Section 5 (Team Tools: Impersonate) NOT RUN, so no verdict is posted yet.**

| Check | Result |
|---|---|
| 1.1 staff opens Invoices, Payments, Manage Requests | PASS |
| 1.2 deactivate with the portal open, next click | PASS, login page after 1.6 s |
| 1.3 activate, open from ShopView again | PASS, 13 menu items |
| 1.4 deactivate, refresh User Settings, Payments, Payment Methods | PASS, login page on each |
| 1.5 permission taken off the role, next click; open from ShopView | PASS, signed out; "Login to Customer Portal failed" |
| 1.6 permission back on | PASS |
| 1.7 staff member deleted with the portal open | PASS, login page after 1.4 s |
| 2 staff who is also a customer | PASS: 14 invoices as staff; after deactivation still signed in, 1 invoice (own company), 0 payments, staff menu gone; reactivated = staff view back. Same when only the permission is removed |
| 3 one company turns portal access off | PASS: its invoices and saved links close at once, badges and lists after 3 to 9 s (2 of 2). The other company's estimate approved (S3001-1024) and a new request made (29) |
| 4 two shops | PASS: each shop shows only its own; access off at shop A = lands in shop B, A not listed and can't be chosen |
| Extra: 29 staff-only addresses, 7 changes by a former staff member | PASS: login page or own invoices; every change refused, settings unchanged |
| Extra: staff at A who is a customer at B | PASS |
| 5 Team Tools impersonate | NOT RUN: needs a sign-in for staging.teamtools.portal.shopview.com (Google). Cookies held are for staging.teamtools.shopview.com |

**Before (Production):** deactivated staff member refreshed the page and still had all 25 invoices of many customers.
Ready for section 5: active customer Tia TwoShops; staff ST1 (active) and ST2, ST4 (deactivated) in the shop "ZZAUTOTEST SV12577 US Shop".
Annotation check: 2 pictures, every mark viewed full size, clean.
Left on Staging: shop "ZZAUTOTEST Shop B", role "ZZAUTOTEST Portal role", staff ST1, ST2, ST4, customers A Fleet One/Two, B Fleet, B Other. Production test person put back to deactivated.

## 29 Dec 2026, 04:55 UTC: signed in to the portal Team Tools
Works, but the QA lead's user has Permissions "None", so there is no Impersonate action (the server returns no actions for users, contacts or clients). Holders of "Can Impersonate" + "Can Manage Permissions": Nemanja Djuric, Viktoria Videnovic (117 users read).
Asked Stefan V. and Nemanja in comment 85121, ticket moved to Blocked. Reminder set for 3 hours later. ST1 is active on the portal role and ready.

## Impersonate through the ShopView Team Tools (staging.teamtools.shopview.com, QA lead's link), 29 Dec 05:00 UTC
- Active ST1: ShopView opens with "Account Access Mode: Staff ST1", profile menu > Customer Portal opens the portal in the right shop (ZZAUTOTEST SV12577 US Shop) with the staff menu. PASS.
- Deactivated ST1: twice within about 4 minutes the button could still be clicked, but there was no access mode; the admin stayed themselves, also in the portal (their own shop, not ST1's). Later "Impersonate User" was greyed out. ST2 (deactivated the day before): greyed out. PASS (refused in all 4 tries).
- This site only lists staff. Customers can't be impersonated here, and the refusal message of part 5 step 2 belongs to the portal's Team Tools (`ImpersonationService`). So part 5 still needs "Can Impersonate" there.

## 29 Dec 05:06 UTC
Permission not granted yet. The QA lead is waiting on this ticket, so an interim results comment (what passed, one check open) is prepared; it is not an overall PASSED. Reminder every hour for the permission.
Posted 85122 (results so far, 11 rows, 2 pictures, sizes read back 720x683 and 720x608). When part 5 is done: edit 85122 to the final verdict with a dated note.

## Part 5 on a test copy of the merged code (29 Dec 05:10 to 05:16 UTC)
The permission can't be self-granted, so the real code was run locally: develop 189d3b48 (app/ identical to the repo), PHP 8.5, in-memory database, a stand-in for the paid Nova package (only passes values through).
- The portal's own tests: impersonation 22 of 22, StaffAccessTest 33 of 33. CI on the same commit: success.
- Own test, click > link > page: customer opens in shop A or B as clicked; active staff open; deactivated and deleted staff refused with "... does not have portal access. Enable portal access on their contact record first."; deactivated staff who is a customer sees only their own invoice.
- Control on the code before the fix (b0d5372f): deactivated, deleted and staff+customer all opened with all invoices. So the test can fail.
Comments reordered at the QA lead's request: 85121 = what passed, 85122 = what is still open (the click on Staging). Ticket Blocked.

## Result (29 Dec 05:21 UTC): PASSED, approved by the QA lead
"Yes, mark SV-14855 as Passed and move it". 85121 = green result with how the impersonate part was checked; 85122 = what to recheck on Staging. Label QAcomplete, QA assignee Mudassir unchanged. Moved Blocked > Ready to Fix > In Progress > Code Review > TESTING QA > QA Complete > Ready for Production (Blocked has no direct way).
Gate: app v26.52.4-8ce4030 and portal files unchanged, both comments read back (17 rows, 2 pictures with sizes).

## 29 Dec 2026, 08:10 UTC: part 5 clicked on Staging, PASSED (comment 85139)
Stefan V. granted "Can Impersonate" (85138). On screen in the portal Team Tools: Tia from Users (opens in shop A) and from Contacts per shop (A and B, right each time); ST1 active = opens with staff menu and all customers; ST1 deactivated, ST3 and ST5 (deleted) = refused, "Staff ST1 does not have portal access. Enable portal access on their contact record first."; ST2 (deactivated, also a customer) = customer view, 1 invoice. Matches the test copy result.
85122 got a dated pointer line. Status stays Ready for Production. The reminder was deleted. ST1 left deactivated. "Manage Permissions" was also granted and was not used.
Annotation check: 3 marks viewed full size, clean; the email address on the Team Tools page is blanked out.
