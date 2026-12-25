# FM - Sales by Technician: first look, 25 Dec 2026 (nothing changed in TMS)

Triggered by Chris's message of 25 Dec, 14:16 UTC (new build on sv13755). New since our update the same morning: PRD v29 -> v33 (diff in sources/), first technical plan (Confluence 1102970919 v1, saved; NOT yet read in full), questions 15-20 answered (all option a), 20 of 20 PRD review answers (questions 1-11, wording fixes T1-T9).

Wrong as written against v33:
- C10006413 (S11-18): a clock running under 24 h now COUNTS (S11-E1b); open or closed after 24 h does not (S11-E1).
- C10006411 (S11-16): one date picked = last range stays (S11-N3), not "no card".
- C10006410 (S11-15): rule S11-N2 removed -> remove the test.
- C10006290 (S5-19): deleted rate shows under its old name (S5-R14); "Deleted labor rate" only when the record is gone (S5-R14a).
- C10006475 (D-50): name on every line, "Not clocked" in Clock Status (S8-R4a).
- C10006316 (S6-13): role also needs Invoicing & Payments View and Work Orders View (S6-R15).
- C10006202 (S1-06): tab title ends "| ShopView" (S1-R4).
- C10006267 (S4-24): needs 24 h or more, plus the Forgotten tag and tooltip (S4-E2, S6-R14a).
Smaller: C10006262 (same time zone, S4-R20), C10008057 (a few cents, S4-E10), C10006259 (part fee, S4-R16), C10006362 title (Expanded only, S8-R6), C10006321 (S6-N2).
Hold ends: C10008062 (q16), C10008063 (q17); C10008064 (q19) -> automated only.
New behaviour without a test: Forgotten tag on report / PDF / CSV; My Timesheets mark, strike-through, tooltip; hours only inside the range (S11-R5); unavailable location in a link (S5-N6); link always names the location (S5-R21); unused deleted rate not listed; new technicians after tab, Hours, Lines (S5-E1); invoice number without either of the two other rights; "All locations" = all the user can open (S8-R12); Tech time refused "Access denied." (S9-N1, was not testable by hand).
Next: full pass with the technical plan (Rules 119, 122, 134, 144, 156), once the QA lead says how (V1/V2, full pass).
