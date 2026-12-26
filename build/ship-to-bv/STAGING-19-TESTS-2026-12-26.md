# Ship To: the 19 tests of Stefan's check list, verified on staging (26 Dec 2026)
QA lead's order: separate workers, on staging, folder 10000265. Build v26.52.3-96e24f7 at start and end. Two workers walked every step with our own records ("Test-SV-13430 ST-SM-n ..."); pictures looked at
again by this session. Only the last-checked line and the mark were written (`tms_ready_staging_1226.py`); run 70 compared before and after, no result lost.

| Test | State | Why |
|---|---|---|
| C10008132 to C10008138, C10008140, C10008143, C10008144, C10008145 | READY | every step and expected line seen as written |
| C10008127, C10008128, C10008130 | READY | steps 1 to 5 walked by us; the QuickBooks step read on the running session's pictures in run 70 (same day, same build): $0.00/$100.00, $0.00/$100.00, $12.00/$112.00 |
| C10008129 | waits | steps 1 to 5 walked, credit CMMQ123-5002 (customer ST-SM-3 Shop 8ra2, QB Location); the running session has no result with a QuickBooks picture yet |
| C10008131 | waits for a yes | the two taxes are not said to have Tax Labor, Tax Parts and Tax Shop Supplies on; New Tax opens with all three off and step 1 then shows $0.00 instead of $12.00 |
| C10008139 | waits | step 9's new words were approved on 26 Dec 13:03 UTC in the running session but are not in the live test; same for C10006551 step 6. The site does what the requirement says (Story 1 Error Handling) |
| C10008141 | waits for a yes | names the QA site's Counter Sale customer only; on staging it is "Gennadiy's Mobile Truck Repair", and two ordinary customers are called "Counter Sale" |
| C10008142 | waits for a yes | after step 5 the Assets list keeps the old VIN until the page is reloaded; two red messages show while the shared asset is made, the sharing works |

## Words proposed (nothing written)
Needed: 
- C10008131, precondition: `Have two taxes created for this test: "ST-SM-5 HST"` becomes `Have two taxes created for this test, each with Tax Labor, Tax Parts and Tax Shop Supplies all on: "ST-SM-5 HST"`.
- C10008141, precondition: `(on the QA site sv13430 it is listed as "Bowline Energy Services")` becomes `(on staging it is listed as "Gennadiy's Mobile Truck Repair", on the QA site sv13430 as "Bowline Energy Services"; a customer simply named "Counter Sale" is not it)`.
- C10008142, step 6: `(Assets tab, then the asset's row)` becomes `(reload the page, Assets tab, then the asset's row)`; precondition, after `then "Are You Sure?".` add `Two red messages may show; reload the page.`
Helpful, the tests run without them:
- C10008131, step 3: the two arrows show only with the mouse over the Customer card. C10008140, step 5: type the tax's name if it is not listed. C10008144, step 2: the three dots beside "Description".
- C10008135, C10008136, C10008137, the Address 1 step: if address suggestions open, do not pick one, click the window's title to close them.

## Seen, not a difference
- C10008136: Save pressed at the very moment the last letter is typed (two tries by script) saved the address with "Default Tax Settings"; from 0.4 seconds on the tax was kept. A person cannot be that fast; the test's step 9 sees the tax first.
- A trial save on QB Location's QuickBooks page went through although it was meant to be stopped: it held only our own tax's match and the switches as they stood. The match was used for C10008129, then removed and checked.
- Everything was walked as Admin; the role lines were checked as names on the Create Role screen, not by signing in with such a role.
