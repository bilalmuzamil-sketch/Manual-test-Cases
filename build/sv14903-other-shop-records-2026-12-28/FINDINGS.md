# SV-14903 on Staging: another shop's records while one shop is open (28 Dec 2026)
PASSED. Comment 85104, label QAcomplete, Ready for Production (no "QA Complete" offered), QA assignee Bilal. Portal PR #597 (189d3b48), app v26.52.4-8ce4030. Checklist = comment 84976.
Recall: "portal two shops wrong shop email" -> reused shop A; made a second shop.
All 8 checks and the 3 "still works" checks passed; the table is in `c14903.txt`.
Numbers behind it: "Service Request Updated" emails today = 3 (20:25:58, 20:38:35, 20:38:46 UTC), all to shop B's inbox, 0 to shop A. S5001-5007 approved after switching. S5001-5002: one line authorized, one declined with the reason on the Notes tab. Signed estimate S5001-5004: the signature opens in shop B and is refused in shop A.
No "before": the ticket was found by reading code; it needs one customer at two shops and I have one shop on Production.
Gate: portal files unchanged since testing (md5 9edee9114335), ticket unchanged since 13:29 UTC, picture is a real attachment 720x1253, 12 table rows. Annotation check: 6 marks viewed full size, clean.

## Seen on the way, not part of this ticket, NOT filed (asked the QA lead)
Customer edits a service request and clicks Save: Location turns into "-" and Requested At changes, until the page is reloaded.
- Staging 3 of 3 (01:13 PM -> 08:13 PM). Production 2 of 2 (Dec 29 01:41 AM -> Dec 28 08:41 PM, request 925, shop Bilal-Trucks). So not new.
- Code: `updateServiceRequest` in the portal returns after `refresh()` without loading the location. No duplicate found in Jira (3 searches).
