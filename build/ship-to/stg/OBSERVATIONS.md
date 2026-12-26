# Things seen on Staging during the Ship To run that no step checks (26 Dec 2026)
- Opening Add Address, the list of taxes twice answered "Ooooops! An error occurred" (GET /api/taxes, HTTP 500; 11:07 and 13:15 UTC, request ids d3547863-ee25-… and b3c7212d-d488-4dec-8644-1c4d2428b745). The same step worked in the repeat and in several hundred other openings; my own eight browsers kept the site busy both times. The list is not new with Ship To.
- A work order made on the Schedule in Lindsay Perez's row has Lead Technician "Debra Garcia" (S2-52689, S2-54892). Not Ship To; not compared with production.
- A printed credit names its invoice "INV-S-53840" while the invoice itself is "INV-S2-53840" (location letter missing). Not Ship To; not compared with production.
- QA 2 US (QuickBooks): the custom rate "California" is filed under Alabama Department of Revenue; "California Dept rate" (8%, California) was added 26 Dec for test 10007902.
- "Quebec" without the accent finds nothing in State/Province; the customer's own address field does the same (26 Dec 15:15 UTC), so it is not Ship To.
