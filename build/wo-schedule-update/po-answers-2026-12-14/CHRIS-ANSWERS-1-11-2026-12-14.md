# Chris Ward's answers to the WO/Schedule question page, copied verbatim (read 14 Dec 2026)

Page https://claude.ai/artifact/MKfmv6xrwcYoVZ4fLyX5Cu, database answers/u_lN27UdEKyPOrfdXGWTexdQ/log (QA lead: "Chris has responded"). The page shows the answerer's name; the service gave no name to this session, the id is kept.

## Question 1: A user who cannot view work orders drops a work order: which card?
- Answered 2026-12-14T17:00:01.000Z: **(a)** The permission card: "You don’t have permission to change the lead technician." with only "Schedule shift only" and Cancel, as the permission sentence in Story 6 says.
- Note: "This is what the build does today. S6-E3 gets reworded in the PRD to point to S6-N1 when the user also lacks 'Work orders → Create & Edit'."
- Held cases: 10006095 (keys S6-36)

## Question 2: "Reset order" or "Reset Order"?
- Answered 2026-12-14T17:00:02.000Z: **(a)** "Reset Order", as the design draws it (Title Case like the buttons); the PRD wording is a description.
- Note: "The app's global button style capitalizes every button word; section 8 already says buttons render in Title Case. No build change."
- Held cases: 10006193 (keys D-90)

## Question 3: "Start time" or "Start Time" on the drop card?
- Answered 2026-12-14T17:00:03.000Z: **(b)** "Start time", exactly as the PRD writes it; the design changes to match.
- Note: ""Start time", as the PRD says. The build already shows it, and the app's existing Schedule fields use the same label (shift detail card, event form). Field labels are not capitalized like buttons. The design board is corrected; no build change."
- Held cases: 10006194 (keys D-91)

## Question 4: Does the no-match message end with a full stop?
- Answered 2026-12-14T17:00:04.000Z: **(a)** Yes: "No technicians match “zzz”.", as the PRD writes it, like "No technicians to assign."
- Note: "The build shows it without the full stop today; a developer adds it."
- Held cases: 10006195 (keys D-92)

## Question 5: Rename clash: is there also a red error toast?
- Answered 2026-12-14T17:00:05.000Z: **(a)** Only the message under the list, as the PRD says; no toast.
- Note: "The build also shows the app's default red error toast today; a developer silences it for this one case."
- Held cases: 10006196 (keys D-93)

## Question 6: Dropping a work order with no time left to schedule
- Answered 2026-12-14T17:00:06.000Z: **(b)** The drop is refused with a message saying there is nothing left to schedule, as SV-9356 asks.
- Note: "The drop is refused with an info message: "Nothing left to schedule. There’s no estimated time left to book." The app has done this since SV-9232, so the drop is no longer silent, which is what SV-9356 asked for. The PRD adds it as a requirement. No build change."
- Held cases: 10006142 (keys S8-24)

## Question 7: Saving with nothing changed: what should happen?
- Answered 2026-12-14T17:00:07.000Z: **(a)** Nothing changes and nothing is shown: no error, no message, and no "Move upcoming shifts" question, as when Save is pressed with the same color.
- Note: "Applies to all three: unchanged color name, the current lead picked again, unchanged shift note. No save is sent. A developer makes sure all three skip the save."
- Held cases: 10006485, 10006489, 10006490, 10006491, 10006493 (keys S2-30, S6-38, S6-39, S6-40, S8-25)

## Question 8: With Sync on, picking the color that is already set
- Answered 2026-12-14T17:00:08.000Z: **(a)** Yes. Saving the work order's own color recolors its shifts from today on (the dialog still closes with no message), and picking a shift's own color sets its work order and its later shifts to that color.
- Note: "New developer work: today a same-color pick does nothing. Still no message."
- Held cases: 10006487, 10006488 (keys S5-29, S5-30)

## Question 9: How does a shop undo Add technician?
- Answered 2026-12-14T17:00:09.000Z: **(a)** Line by line on the work order screen, as today: open each line and remove the technician from Technicians.
- Note: "No Undo. The PRD will say this."
- Held cases: 10006492 (keys S7-23)

## Question 10: Which screens show a work order's color?
- Answered 2026-12-14T17:00:10.000Z: **(a)** No. Only the List, Board View, Tech View and the Schedule's shifts show it; the work order screen, Print Work Order and the sidebar card stay as they are.
- Note: "Out of Scope adds the work order screen, Print Work Order and the Schedule sidebar card, and the goal sentence is narrowed to the four places."
- Held cases: 10006494, 10006495 (keys INV-07, INV-08)

## Question 11: "No per-line technician cap" and "at most 50 technicians"
- Answered 2026-12-14T17:00:11.000Z: **(a)** Yes. 50 is the line's own limit; Add technician adds no lower cap of its own, and a save past 50 is refused with "A line can have at most 50 technicians."
- Note: "S7-R7 is reworded so the two lines cannot be read as a contradiction."
- Held cases: none (keys none)
