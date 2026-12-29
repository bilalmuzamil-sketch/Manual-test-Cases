# SV-15185: Location turns into "-" after saving a service request (29 Dec 2026)
Found while testing SV-14903, on Staging and Production. Filed at the QA lead's request after an independent worker tried to disprove it (its verdict: real, display only, low).
- Saves: Production 7 of 7 (requests 925, 926, 927, 928), Staging 11 of 11 (27, 33, 34, 24). Cancel is fine (2 of 2). Phone and computer width the same.
- The worker corrected the first wording: Requested At only changes when the computer's time zone differs from the shop's; any Save does it, even with no change.
- Stored data is fine. Cause: ServiceRequestsService.php L206-207 returns the page without the location (`workplace: null`); Show.vue L115 and L123. Since SV-5963 (PR #258). Not from SV-14903.
- Searched Jira about 20 ways, all statuses: no duplicate. Nearest: SV-6847 (Done), location clears while creating a request.
- Expected behaviour: Confluence 148570120 v8 (quotes in locbug.txt). No written rule for the time zone, and the ticket says so.
Annotation check: 4 marks, 4 close-ups viewed, clean. Learning check: see LESSONS-INDEX (time zone).
