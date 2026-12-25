# Technician Production: 25 tests that cannot be made as written (25 Dec 2026, v26.50.1-9c5014a, QA site sv13755)

**DONE on 25 Dec 2026 after the QA lead's yes; see "Second round" in `build/technician-production-bv/PROJECT-STATE.md`. The rest of this file is the proposal as he read it.**
**Corrected later the same day: C10006217 CAN be made by hand, and the part discount of C10006260, C10006440 and C10008061 needs a second line on the job; see "third round" there.**

Nothing in these tests was changed. Each line: what the screen refuses, and the proposed set-up. The expected result stays unless said.

| Tests | What cannot be done | Proposal |
|---|---|---|
| C10006211, C10006212, C10006282, C10006283, C10006345, C10006363, C10006379, C10006458 | Delete is grey for a technician who has clocked | The technician is only assigned to the line, nobody clocks it, then deleted (proven; the report shows "Deleted technician"). C10006211 also: Clocked Hrs 3.00 becomes 0.00 |
| C10006269 | The same, and the test is about a clocked share | On hold, "covered by automated tests" (needs the developer's yes) or retire |
| C10006260, C10006440, C10008061 | A part with quantity -1 is refused | A $100.00 part with a $117.61 part discount (accepted, nets -$17.61) |
| C10006242, C10006243 | Internal and no-charge work orders are closed, never invoiced; an internal line has no labor price | "closed today (Close Work Order)" instead of "invoiced today"; drop "labor $200.00" in C10006242 |
| C10006251 | At another location the work order is not in any list | Clock in at A with Clock In, change location to B, profile menu → Clock Out & Logout there; then set the record to exactly 2.00 hours at A (proven) |
| C10006287 | No organization-wide labor rate on the screen | Rate-M belongs to Location-A |
| C10006388 | A finished line cannot be clocked a day later | Ana clocked it yesterday, before it was marked Complete; the status is called "Authorized", not "In Progress" (steps and expected) |
| C10006198, C10006205 | Needs another organization; only one can be reached on the QA site | Run on staging: move to "To be Run On Staging" |
| C10006217 | A labor discount above the labor price is accepted, but the work order shows labor $0.00, not -$45.00 | On hold until it is clear how a line can bill negative labor |
| C10006255 | A labor fee on a work order with $0.00 labor is always $0.00 | Retire or hold |
| C10006303 | A line cannot carry another location's rate | Retire or hold |
| C10006326 | A work order needs a customer | Retire or hold |
| C10006351 | All new numbers have five digits | Retire or hold |
| C10008098 | No organization-wide labor rate on the screen | Retire or hold |
