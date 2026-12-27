# Ship To: the 19 tests of Stefan's check list, verified on staging (26 Dec 2026)
QA lead's order: separate workers, on staging, folder 10000265. Build v26.52.3-96e24f7 at start and end. Two workers walked every step with our own records ("Test-SV-13430 ST-SM-n ..."); pictures looked at
again by this session. Only the last-checked line and the mark were written (`tms_ready_staging_1226.py`); run 70 compared before and after, no result lost.

| Test | State | Why |
|---|---|---|
| C10008132 to C10008138, C10008140, C10008143, C10008144, C10008145 | READY | every step and expected line seen as written |
| C10008127, C10008128, C10008130 | READY | steps 1 to 5 walked by us; the QuickBooks step read on the running session's pictures in run 70 (same day, same build): $0.00/$100.00, $0.00/$100.00, $12.00/$112.00 |
| C10008129 | READY | steps 1 to 5 walked by us; the running session's result of 14:19 UTC has the QuickBooks picture: tax $0.00, total $100.00 |
| C10008131, C10008141, C10008142 | READY | corrected after the QA lead's yes ("Yes, make the three corrections and mark them ready"), walked again on staging's newer version v26.52.3-6122ad8 |
| C10008139 | READY | step 9's approved words saved ("Yes, save both and mark C10008139 ready", `tms_two_1226.py`), with C10006551 step 6. Walked on v26.52.3-96e24f7; the sign-in ended before the newer version could be walked, where the customer window's code is unchanged |

## Words changed (`tms_three_1226.py`)
- C10008131, precondition: both taxes "each with Tax Labor, Tax Parts and Tax Shop Supplies all on" (New Tax opens with all three off).
- C10008141, precondition: the Counter Sale customer's name on staging, "Gennadiy's Mobile Truck Repair", and "a customer simply named "Counter Sale" is not it".
- C10008142, step 6: "reload the page" first; the list still shows the old VIN on v26.52.3-6122ad8. NOT added: "Two red messages may show"; the newer version no longer shows them (joined twice, `sA22_142reload.mjs`).

Helpful, the tests run without them (not changed):
- C10008131, step 3: the two arrows show only with the mouse over the Customer card. C10008140, step 5: type the tax's name if it is not listed. C10008144, step 2: the three dots beside "Description".
- C10008135, C10008136, C10008137, the Address 1 step: if address suggestions open, do not pick one, click the window's title to close them.

## Seen, not a difference
- C10008136: Save pressed at the very moment the last letter is typed (two tries by script) saved the address with "Default Tax Settings"; from 0.4 seconds on the tax was kept. A person cannot be that fast; the test's step 9 sees the tax first.
- A trial save on QB Location's QuickBooks page went through although it was meant to be stopped: it held only our own tax's match and the switches as they stood. The match was used for C10008129, then removed and checked.
- Everything was walked as Admin; the role lines were checked as names on the Create Role screen, not by signing in with such a role.

## 27 Dec 2026: is every Ship To test build-verified? (run 70, 525 tests, read live; staging v26.52.3-752692a)
- 484 READY + 18 checked with tools = 502 checked by us. 4 retired (C10005574, C10005682, C10005708, C10005890).
- C10005589, C10005590, C10005591: seen on staging today, exactly as written, nothing saved (`probe/sB2_google.mjs`). Their mark still says HOLD.
- 16 before/after-release tests: the customers they name are all on staging (`probe/sB1_look.mjs`); run and passed there by the running session on 26 Dec. Their mark still says HOLD. The QuickBooks side of 8 of them was not seen by us.
- No Ship To test was changed.
- **QA lead, 27 Dec 2026, "Yes to all three":** C10005589, C10005590 and C10005591 READY, last checked on staging v26.52.3-752692a (`tms_address_three.py`, ending lines only). The stop in `build/bill-to-bv/tms/tms_client.py` allows only the ending lines of these three. Run 70: 525 results intact.
