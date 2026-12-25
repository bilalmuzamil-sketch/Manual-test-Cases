# Draft questions 21-25 for Chris Ward - FM - Sales by Technician (NOT on his page yet; needs the QA lead's yes)
Each is a difference between PRD v33 (25 Dec 2026) and technical plan v1 (Confluence 1102970919, 25 Dec 2026). No test is held: the tests follow the PRD.

**21. Old forgotten clock-outs on My Timesheets.** PRD S11-E1: a clock-in clocked out after 24 hours or more is not counted. Plan (D23, Known limits): My Timesheets follows a saved "Forgotten" mark, so an entry closed before ShopView began saving that mark still counts. Example: a 30-hour clock-in closed before the mark existed adds 30.00 to WO Hours.
A (recommended): accept it for those old entries and add one line to the PRD; Timesheet Activities already shows them the same way. B: leave them out as well.

**22. A clock-in of 24 hours or more that a manager corrected.** PRD S4-E2 speaks of an entry "flagged as a forgotten clock-out"; S6-R14a tags every clock-in of 24 hours or more. Plan (D23): the report goes by length. Example: a manager corrects an entry to 26 hours. Timesheet Activities then shows no "Forgotten" tag, but this report still does.
A (recommended): no tag once a manager has corrected the times, as on Timesheet Activities. B: keep the tag on every clock-in of 24 hours or more.

**23. Clock records the plan ignores.** PRD S4-R8 and S4-E7: every clock record on a line counts, whatever location it was made at; another organization's staff go to Unassigned. Plan (Known limits): a clock record whose location is missing or belongs to another organization is ignored.
A (recommended): accept it as a rare data fault and name it in the PRD as an exception. B: count those records.

**24. Figures up to 30 seconds old.** PRD S9-E1: the report always shows current data. Plan (D1, Known limits): a screen opened again within 30 seconds can show the previous figures.
A (recommended): accept up to 30 seconds and say so in the PRD. B: always load fresh figures when the screen opens.

**25. Numbers without a location prefix.** PRD S6-R9, S8-R4: the number shows with its location prefix, for example "S2-12305". Plan (Known limits): a work order or invoice saved without a prefixed number shows the bare number, for example "12305".
A (recommended): accept it for old records and add it to the PRD. B: add the prefix when showing it.

Not a question: the plan protects CSV text cells against being read as spreadsheet formulas (a name starting with =, +, - or @). The PRD is silent; no test of ours uses such a name.
