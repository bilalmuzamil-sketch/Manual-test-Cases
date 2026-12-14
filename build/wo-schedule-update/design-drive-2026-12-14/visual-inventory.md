# Visual inventory, 14 Dec 2026

Every design picture (106) with its look notes and the cases that carry it as an attached picture. {'COVERED': 105, 'NOT-TESTABLE': 1}.

| # | Board | State | Caption | Cases | Verdict |
|---|---|---|---|---|---|
| 1 | Main.dc.html | Production (main @ 5 | List rows have no color and no ⋯ menu. | D-01, D-08, S1-05 | COVERED |
| 2 | Main.dc.html | After: this build | Each row shows its work order color as a left stripe and tint. | D-01, D-27, S1-01, S1-02 | COVERED |
| 3 | list-colors-menu.dc.html | After: this build | The row ⋯ menu now has Change color. | D-02, D-27, S1-11 | COVERED |
| 4 | list-colors-menu.dc.html | After: this build | Change color opens the shop color list. | D-03, S1-15, S2-01, S2-05 | COVERED |
| 5 | list-colors-pick.dc.html | After: this build | Click Rush to pick it. | D-03, S2-02, S2-03 | COVERED |
| 6 | list-colors-pick.dc.html | After: this build | Save: the row turns red and a toast confirms. | D-03, S1-01, S2-03 | COVERED |
| 7 | list-colors-tip.dc.html | New, no before exist | Point at or tap a row’s stripe: a color the shop has not renamed reads Work order color: L | D-04, S1-06 | COVERED |
| 8 | list-colors-tip.dc.html | New, no before exist | Point at or tap a row’s stripe: a renamed color reads the shop’s name with the color, here | D-04, S1-09, S1-10 | COVERED |
| 9 | list-colors-tip.dc.html | New, no before exist | Same on a Board card’s stripe: Rush (Red). | D-04, S4-04 | COVERED |
| 10 | color-list-10.dc.html | New, no before exist | 10 colors in the shop order, then No color, always last. | D-03, S1-15, S2-01, S2-05 | COVERED |
| 11 | color-list-rename.dc.html | New, no before exist | Hover a color to show its pencil. | D-05, S2-11 | COVERED |
| 12 | color-list-rename.dc.html | New, no before exist | Click the pencil and type the new name. | D-05, S2-11, S2-13 | COVERED |
| 13 | color-list-order.dc.html | New, no before exist | Enter saves the name: Light Blue is now Comeback. | D-05, D-28, S2-13 | COVERED |
| 14 | color-list-order.dc.html | New, no before exist | Drag a color by its handle to change the order. | D-06, S2-06 | COVERED |
| 15 | color-list-readonly.dc.html | New, no before exist | Rush moves to the top. The Reset order link appears. | D-06, D-90, S2-06, S2-10 | COVERED |
| 16 | color-list-readonly.dc.html | New, no before exist | User without Schedule Create and Edit: the same order, Rush first and Comeback, with no ha | D-07, S2-21 | COVERED |
| 17 | color-list-default.dc.html | New, no before exist | Ready for pickup is renamed to Green, its default name. | S2-24 | COVERED |
| 18 | color-list-default.dc.html | New, no before exist | Enter: the row reads Green, the default, not Green (Green). | S2-24 | COVERED |
| 19 | color-list-default.dc.html | New, no before exist | The stripe reads Work order color: Green, as for a color the shop never renamed. | D-04, S2-24 | COVERED |
| 20 | color-list-race.dc.html | New, no before exist | Two users name Light Blue for the first time at the same moment. This user’s name, Return  | D-93, S2-22 | COVERED |
| 21 | color-list-race.dc.html | New, no before exist | The other user’s save is refused: Return visit is back in the field, with Someone else jus | D-93, S2-22 | COVERED |
| 22 | list-sort-asc.dc.html | Production (main @ 5 | No Color column. | D-01, D-08, S1-05 | COVERED |
| 23 | list-sort-asc.dc.html | After: this build | Color column at the far left. Header click sorts ascending: Rush first. | D-08, S3-01, S3-04 | COVERED |
| 24 | list-sort-desc.dc.html | After: this build | End of the ascending list: No color last. | D-08, S3-04 | COVERED |
| 25 | list-sort-desc.dc.html | After: this build | Click again: descending, Comeback first. | D-08, S3-05 | COVERED |
| 26 | list-sort-desc-end.dc.html | After: this build | End of the descending list: No color still last. | D-08, S3-05 | COVERED |
| 27 | board-tech-board.dc.html | Production (main @ 5 | Board cards have no color. | D-09, S4-03 | COVERED |
| 28 | board-tech-board.dc.html | After: this build | The same cards show their work order color. | D-09, S4-01 | COVERED |
| 29 | board-tech-board-menu.dc.html | Production (main @ 5 | Card ⋯ menu: Assign lead technician only. | D-10 | COVERED |
| 30 | board-tech-board-menu.dc.html | After: this build | Card ⋯ menu adds Add technician and Change color. | D-10, S4-06 | COVERED |
| 31 | board-tech-tech.dc.html | Production (main @ 5 | Tech View rows have no color. | D-11, S4-03 | COVERED |
| 32 | board-tech-tech.dc.html | After: this build | Rows show their work order color. | D-11, S4-02 | COVERED |
| 33 | board-tech-tech-menu.dc.html | Production (main @ 5 | Row ⋯ menu: Assign lead technician only. | D-11 | COVERED |
| 34 | board-tech-tech-menu.dc.html | After: this build | Row ⋯ menu adds Add technician and Change color. | D-11, S4-07 | COVERED |
| 35 | schedule-sync-options.dc.html | Production (main @ 5 | View options have no color sync setting. | D-12 | COVERED |
| 36 | schedule-sync-options.dc.html | After: this build | Sync colors with work orders, off by default. | D-12, S5-01 | COVERED |
| 37 | schedule-sync-on.dc.html | After: this build | Toggled on. | D-12, S5-02 | COVERED |
| 38 | schedule-sync-on.dc.html | After: this build | User without Settings access: switch disabled, Set by your manager. | D-13, S5-19 | COVERED |
| 39 | schedule-sync-recolor.dc.html | After: this build | Open the North Range Brush Control shift (S2-15824). | D-14, S5-07 | COVERED |
| 40 | schedule-sync-recolor.dc.html | After: this build | The color menu stays fully inside the window, in the shop order with Rush first. Pick Rush | D-14, D-28, S10-02, S2-18, S5-07, S5-14 | COVERED |
| 41 | schedule-sync-follow.dc.html | After: this build | Before the recolor: Monday holds another S2-15824 shift, in Sublet orange. | S5-05 | COVERED |
| 42 | schedule-sync-follow.dc.html | After: this build | After: Friday’s shift is Rush red. | D-15, S5-05 | COVERED |
| 43 | schedule-sync-follow.dc.html | After: this build | After: Monday’s S2-15824 shift repaints Rush red too, from today on. | S5-05 | COVERED |
| 44 | schedule-sync-undo.dc.html | After: this build | Before Undo, Sync on: the North Range Brush Control shift (S2-15824) is now Rush. The toas | D-15, S5-07, S5-15 | COVERED |
| 45 | schedule-sync-undo.dc.html | After: this build | After Undo: the toast is gone and the shift card reads Sublet again. It matches the first  | S5-15 | COVERED |
| 46 | schedule-sync-undo.dc.html | After: this build | After Undo: Monday’s S2-15824 shift is Sublet orange again. It matches the Before the reco | S5-15 | COVERED |
| 47 | schedule-sync-undo.dc.html | After: this build | After Undo: work order S2-15824 is Sublet orange again on the List. | S5-15 | COVERED |
| 48 | lead-tech-drop.dc.html | Production (main @ 5 | A drop books the shift right away. No lead question. | D-16 | COVERED |
| 49 | lead-tech-drop.dc.html | After: this build | S2-15412, lead Scott Thomas, dropped on Carmen Harvey: Schedule work order asks first, Sch | D-16, S6-01 | COVERED |
| 50 | lead-tech-current.dc.html | After: this build | The sidebar shows S2-15576’s real lead, Leah Mcfarland. Dropped on Leah: no lead question, | S6-20, S6-33 | COVERED |
| 51 | lead-tech-menu.dc.html | After: this build | After Schedule on Carmen Harvey, the toasts stack without overlap: Shift scheduled. with U | D-16, S6-03 | COVERED |
| 52 | lead-tech-menu.dc.html | After: this build | Board card ⋯ menu: Reassign lead technician. | D-10, D-17 | COVERED |
| 53 | lead-tech-pick.dc.html | After: this build | Pick the new lead. | D-17 | COVERED |
| 54 | lead-tech-shifts.dc.html | Production (main @ 5 | Production asks to clear the old lead’s shifts: Keep or Clear only. | D-17, S6-28 | COVERED |
| 55 | lead-tech-shifts.dc.html | After: this build | Move upcoming shifts to Louis Wilson? Move Shifts, Keep Shifts, or clear instead. | D-17, S6-14 | COVERED |
| 56 | lead-tech-toast.dc.html | After: this build | Board, after Move Shifts: S2-16901 sits in Louis Wilson’s column, with Moved 1 upcoming sh | D-17, S6-14 | COVERED |
| 57 | lead-tech-list.dc.html | After: this build | List row ⋯ menu: Reassign lead technician. | D-02, D-18, S1-11, S1-19, S6-13 | COVERED |
| 58 | lead-tech-list.dc.html | After: this build | Move upcoming shifts to Louis Wilson? Cancel, Keep Shifts or Move Shifts. | D-18, S6-13 | COVERED |
| 59 | lead-tech-list.dc.html | After: this build | After Move Shifts: Lead technician changed, then Moved 1 upcoming shift to Louis Wilson. | D-18, S1-19, S6-13 | COVERED |
| 60 | lead-tech-unassign.dc.html | After: this build | List row ⋯ menu: Unassign, on S2-16901, whose lead Lisa Morales has an upcoming shift. | D-02, D-19, S1-20, S6-31 | COVERED |
| 61 | lead-tech-unassign.dc.html | After: this build | Unassign asks Board View’s question: Clear Lisa Morales’s scheduled shifts? Cancel, Keep S | D-19, S6-31 | COVERED |
| 62 | lead-tech-move-lead.dc.html | After: this build | S2-15576’s shift, booked on Carmen Harvey, dragged onto Leah Mcfarland, the work order’s l | D-20, S6-35 | COVERED |
| 63 | lead-tech-move-lead.dc.html | After: this build | Reassign shift confirms the new time only: Cancel or Reassign. Nothing is asked about the  | D-20, S6-35 | COVERED |
| 64 | lead-tech-reassign-shift.dc.html | After: this build | North Range Brush Control, lead Scott Thomas, dragged onto Louis Wilson: Reassign shift, w | D-20, S6-08 | COVERED |
| 65 | lead-tech-reassign-shift.dc.html | After: this build | Week view: the Valley Cross Fence Co. series banner dragged onto Carmen Harvey opens Reass | D-21, S6-10 | COVERED |
| 66 | lead-tech-locked.dc.html | New, no before exist | List row ⋯ menu on Invoiced S2-9473: the lead items and Add technician are locked, Invoice | D-22, S1-16 | COVERED |
| 67 | add-tech-window.dc.html | New, no before exist | Card ⋯ menu: Add technician. | D-23, S7-02 | COVERED |
| 68 | add-tech-window.dc.html | New, no before exist | Lead and On all lines rows are disabled. Everyone else can be checked. | D-23, D-29, S7-01, S7-09 | COVERED |
| 69 | add-tech-confirm.dc.html | New, no before exist | Two checked. The button reads Add 2 Technicians. | D-23, D-29, S7-08, S7-11 | COVERED |
| 70 | add-tech-confirm.dc.html | New, no before exist | One save: Added Carmen Harvey and Scott Thomas to 2 lines. | D-23, S7-10, S7-11 | COVERED |
| 71 | add-tech-list-states.dc.html | New, no before exist | While technicians load, the list shows a spinner. Shown by holding the request in the test |  | NOT-TESTABLE |
| 72 | add-tech-list-states.dc.html | New, no before exist | A search with no match: No technicians match “zzz”. | D-24, D-92, S7-05 | COVERED |
| 73 | add-tech-list-states.dc.html | New, no before exist | No technician to offer: No technicians to assign. Shown by returning an empty list in the  | S7-06 | COVERED |
| 74 | add-tech-errors.dc.html | New, no before exist | Technicians fail to load: Couldn’t load technicians. with Retry, beside the standard error | S7-21 | COVERED |
| 75 | add-tech-errors.dc.html | New, no before exist | S2-18980 has no open lines: This work order has no open lines to add a technician to. Noth | S7-18 | COVERED |
| 76 | schedule-fixes-hours.dc.html | Production (main @ 5 | Technician rows show working hours only. | D-25, S8-09 | COVERED |
| 77 | schedule-fixes-hours.dc.html | After: this build | Each row adds booked / available hours. Over-booked reads orange: Scott Thomas 1.5 / 0h, + | D-25, S8-01, S8-06 | COVERED |
| 78 | schedule-fixes-capacity.dc.html | After: this build | Capacity tooltip, Monday: 7h assigned / 99h capacity, Scott 7h / 12h, the same as his row. | S8-04 | COVERED |
| 79 | schedule-fixes-capacity.dc.html | After: this build | Capacity card, same moment: 7h assigned / 99h capacity, Scott T. 7h / 12h. Shifts only; th | S8-04 | COVERED |
| 80 | schedule-fixes-over.dc.html | Production (main @ 5 | No Start Time. Hours stop at what is left: + is disabled. | D-26, S8-11 | COVERED |
| 81 | schedule-fixes-over.dc.html | After: this build | Hours + can go past: 0.5h over what’s left to schedule. | D-26, S8-11, S8-12 | COVERED |
| 82 | schedule-fixes-carry.dc.html | After: this build | Dropped at 2 PM: Start Time 2:00 PM, shifts across working days. | D-26, D-91, S8-13, S8-17 | COVERED |
| 83 | schedule-fixes-carry.dc.html | After: this build | The first shift starts at 2 PM Friday. Toasts stack without overlap. | S8-17 | COVERED |
| 84 | schedule-fixes-carry-mon.dc.html | After: this build | The rest carries to Monday, the next working day. | S8-17 | COVERED |
| 85 | schedule-fixes-more.dc.html | Production (main @ 5 | Rows in +N more can’t be dragged out. | S8-20 | COVERED |
| 86 | schedule-fixes-more.dc.html | After: this build | Drag a shift out of +N more. | S8-19 | COVERED |
| 87 | schedule-fixes-more-after.dc.html | After: this build | Dropped on Tuesday. Toast: Shift moved to Tue, Dec 8. | S8-19 | COVERED |
| 88 | schedule-fixes-note-typing.dc.html | After: this build | A long note on the Bear Creek Tree Services shift (E08015): the field scrolls and Save and | S8-22 | COVERED |
| 89 | schedule-fixes-note.dc.html | Production (main @ 5 | Production: the saved note on the open card. | S8-21 | COVERED |
| 90 | schedule-fixes-note.dc.html | After: this build | The same shift: the saved note shows on the open card right away, with Note saved. | S8-21 | COVERED |
| 91 | schedule-fixes-nothing-free.dc.html | New, no before exist | Week view, dropped on Scott Thomas’s fully booked Monday: Nothing is free that day. Starts | S8-16 | COVERED |
| 92 | schedule-fixes-figures.dc.html | New, no before exist | With no business hours set, technicians with no working hours show booked only: Leah Mcfar | S8-07 | COVERED |
| 93 | schedule-fixes-figures.dc.html | New, no before exist | Time booked to the Service department with no technician: 2h unassigned. It never adds to  | S8-08 | COVERED |
| 94 | outside-module-menu.dc.html | Production (main @ 5 | The ShopHub and AccountingHub icon tiles on the old pale blue. | S10-08 | COVERED |
| 95 | outside-module-menu.dc.html | After: this build | The icon tiles draw a step deeper. The menu is the same on every screen, AccountingHub inc | S10-08 | COVERED |
| 96 | outside-explore.dc.html | Production (main @ 5 | The selected item in the side menu (Dashboard) on the old pale blue. | S10-08 | COVERED |
| 97 | outside-explore.dc.html | After: this build | The selected item draws a step deeper. | S10-08 | COVERED |
| 98 | outside-sync-chip.dc.html | Production (main @ 5 | The Won’t sync to ShopView chip on the old light gray. | S10-08 | COVERED |
| 99 | outside-sync-chip.dc.html | After: this build | The chip’s gray background draws a step deeper. | S10-08 | COVERED |
| 100 | dark-mode-list.dc.html | After: this build, d | List with colors. | S9-01 | COVERED |
| 101 | dark-mode-list.dc.html | After: this build, d | Change color open. | S9-04 | COVERED |
| 102 | dark-mode-board.dc.html | After: this build, d | Board with colors and the ⋯ menu. | S9-02 | COVERED |
| 103 | dark-mode-board.dc.html | After: this build, d | Tech View with colors. | S9-02 | COVERED |
| 104 | dark-mode-schedule.dc.html | After: this build, d | Schedule with synced colors. | S9-03 | COVERED |
| 105 | dark-mode-schedule.dc.html | After: this build, d | View options with Sync colors on. | S9-08 | COVERED |
| 106 | dark-mode-schedule.dc.html | After: this build, d | Over-booked row in the warning tone: Scott Thomas 1.5 / 0h, +1.5h. | S9-07 | COVERED |
