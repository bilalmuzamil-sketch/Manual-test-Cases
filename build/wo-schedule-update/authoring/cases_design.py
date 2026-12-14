"""Design - how it looks (Rule 126). One "Design: " case per screen and state the design draws, with its pictures attached, plus the
checklist lines 6, 9 and 10 (widths, stress names, layout stays put) and the held design-version cases for every design-vs-PRD difference
(Rule 130). Expected results follow the PRD where it speaks; where the PRD is silent on the look, the design is the source (Rule 126)."""
from wsr_lib import C, fig, PO_HOLD, COLOR_ROW, COLORS
from common import *

S = "DESIGN"
F = lambda *n: fig(*[x - 1 for x in n])          # design entry numbers as in DESIGN-IMAGE-TRANSCRIPTION (1-based)
EDITOR = signin(WOV, WOE, SCV, SCE)
OPEN_L = [OPEN_WO, CLICK_ALL, LIST, SEARCH]
OPEN_L_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ['Only "§ Customer" work orders show.']]
OPEN_B = [OPEN_WO, CLICK_ALL, BOARD, SEARCH]
OPEN_B_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["Board View shows."], ['Only "§ Customer" work orders show.']]
COL_WOS = ('Have eleven work orders for "§ Customer" in Approved status: ten colored with Change color, one in each color (Blue, Green, Red, '
           'Yellow, Purple, Orange, Pink, Gray, Brown, Light Blue), and one left at No color.')
def light(c): r = COLOR_ROW[c]; return f"{c}: stripe {r[3]}, tint {r[1]}"
LIGHTS = "; ".join(light(c) for c in COLORS)
TOMORROW = "Go to tomorrow with the forward arrow next to Today."
SHIFT_TMR = lambda col: f"Have a shift for § Tech A on this whole work order tomorrow at 12:00 noon, colored {col} with the shift's color list."
OPEN_SHIFT = "Click the shift to open it."
COLOR_LIST = "Open the shift's color list."
DRAG = "Drag the work order's card from the Schedule sidebar."
CREATE = "Click the Create button on the drop card."
REASSIGN = 'Click "Reassign lead technician".'
ADD_TECH = 'Click "Add technician".'
EST2 = ('Have a work order for "§ Customer" in Approved status, led by "§ Tech A", with two approved lines whose labor adds up to 2 hours, '
        "and no shifts on the Schedule.")
HOURS_A = "Give § Tech A working hours of 8:00 AM to 4:00 PM (8 hours) on every weekday."
TOMORROW_WD = "Use a weekday as \"tomorrow\": if tomorrow is a Saturday or Sunday, run this test on another day."

# ---- List ---------------------------------------------------------------------------------------------------------------------------
C("D-01", S, "Design: List rows show a 4 px color stripe and a fading tint",
  [WO_EDIT, WIDE, LIGHT, cust(), COL_WOS],
  OPEN_L,
  OPEN_L_R[:3] + [["The eleven work orders show.",
                   "Each colored row has a 4 px stripe at its left edge and a tint of its color, solid to the Customer cell's right edge and "
                   "fading out by the Asset cell's right edge, as in the attached picture.",
                   f"Design values (light mode): {LIGHTS}.",
                   "The No color row has no stripe and no tint: it looks like a row did before the release."]],
  ["S1-R1", "S1-R2", "CC-LIST", "CC-NOROW"] + ["CC-" + c.upper().replace(" ", "") for c in COLORS], pics=F(1, 2))
C("D-02", S, "Design: The List row ⋯ menu lists its four items in order",
  [WO_EDIT, WIDE, LIGHT, techs("A"), cust(), wo(lead="A")],
  OPEN_L + ["Point at the work order's row.", ROW_MENU, 'Point at "Unassign".'],
  OPEN_L_R + [["The ⋯ shows in the row's last column."],
              ["A white menu with a shadow opens, right-aligned under the ⋯.",
               'It lists "Reassign lead technician", "Add technician", "Unassign" (in red text) and "Change color", in that order.'],
              ['"Unassign" gets a pale pink band.']],
  ["S1-R5"], pics=F(3, 57, 60))
C("D-03", S, "Design: The Change color dialog and a saved color look as in the design",
  [EDITOR, WIDE, LIGHT, cust(), wo(), ORDER_DEFAULT, NAMES_DEFAULT],
  OPEN_L + [ROW_MENU, CHANGE_COLOR, "Click Red.", SAVE],
  OPEN_L_R + [["The row's menu opens."],
              ['A dialog titled "Change color" opens in the middle of the screen over the dimmed List, with the work order number under the '
               "title and a blue × at the top right.",
               'The hint reads "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it."',
               "Ten color rows show as white boxes with a light border, each starting with a gray six-dot handle and a color dot: Blue, Green, Red, "
               "Yellow, Purple, Orange, Pink, Gray, Brown, Light Blue.",
               '"No color" is last, with no handle and "always last" in gray at its right. As the current color it has a dashed blue outline, '
               "a pale fill and a blue check.",
               "Cancel (gray) and Save (blue) sit at the bottom right."],
              ["The Red row has a solid blue outline, a pale blue fill and a blue check at its right.", '"No color" loses its outline and check.'],
              ["The dialog closes.", 'A green toast at the bottom right reads "Color updated." with a Close button and no Undo.',
               "The row now has a red stripe and a red tint.",
               "The column headings, the column widths and the row's height stay where they were: only the row's color changed."]],
  ["S2-R1", "S2-R2", "S2-R3", "S2-R4", "S2-R5", "S2-R8", "S2-R10", "M1"], pics=F(4, 5, 6, 10))
C("D-04", S, "Design: The color stripe tooltip sits on the row beside the stripe",
  [EDITOR, WIDE, LIGHT, cust(),
   'Have two work orders for "§ Customer" in Approved status: one colored Light Blue and one colored Pink (set with Change color).',
   'Make sure Light Blue has not been renamed, and that Pink has been renamed to "§ Fleet" in the Change color list.'],
  OPEN_L + ["Point at the stripe of the Light Blue row.", "Point at the stripe of the Pink row.", BOARD, "Point at the stripe of the Pink card."],
  OPEN_L_R + [['"Work order color: Light Blue" shows in a dark gray box with white text, on the row just right of the stripe, as in the attached picture.'],
              ['"§ Fleet (Pink)" shows in the same dark gray box beside the stripe.', "The work order does not open."],
              ["Board View shows."],
              ['"§ Fleet (Pink)" shows in the same dark gray box inside the card, over its asset line.', "The work order does not open."]],
  ["S1-R3", "S1-R4", "S4-R2"], pics=F(7, 8, 9, 19))
C("D-05", S, "Design: Renaming a color shows a pencil, a field and a check button",
  [EDITOR, WIDE, LIGHT, cust(), wo(), NAMES_DEFAULT],
  OPEN_L + [ROW_MENU, CHANGE_COLOR, "Point at the Light Blue row.", "Click the pencil on the Light Blue row.", 'Type "§ Comeback" in place of the name.',
            "Press Enter."],
  OPEN_L_R + [["The row's menu opens."], ['The "Change color" dialog opens.'],
              ["The Light Blue row gets a gray outline and a light gray fill, and a gray pencil shows at its right end."],
              ['A name field opens in place holding "Light Blue", with a blue focus outline and a solid blue check button at its right.',
               "The row keeps its handle and its light blue dot; the row is a little taller than the others."],
              ['The field reads "§ Comeback".'],
              ['The row reads "§ Comeback" with its light blue dot, as in the attached picture.', "No toast or message shows."]],
  ["S2-R12", "S2-R13"], pics=F(11, 12, 13))
C("D-06", S, "Design: Dragging a color shows a faded copy, then the Reset order link",
  [EDITOR, WIDE, LIGHT, cust(), wo(), ORDER_DEFAULT],
  OPEN_L + [ROW_MENU, CHANGE_COLOR, "Press and hold the handle of the Red row.", "Move the pointer above the Blue row, still holding the button.",
            "Release the mouse button."],
  OPEN_L_R + [["The row's menu opens."], ['The "Change color" dialog opens with Blue first and no "Reset order" link.'],
              ["The Red row is picked up."],
              ["A faded copy of the Red row with a blue outline shows in the place it would drop into."],
              ["Red is now first in the list.",
               'A "Reset order" link shows left-aligned under the "No color" row, above the buttons.']],
  ["S2-R6", "S2-R9"], pics=F(14, 15))
C("D-07", S, "Design: Without Schedule Create & Edit the list has no handles or pencils",
  [signin(WOV, WOE, lacks=SCE), WIDE, LIGHT, cust(), wo()],
  OPEN_L + [ROW_MENU, CHANGE_COLOR, "Point at the Red row."],
  OPEN_L_R + [["The row's menu opens."],
              ['The hint reads only "Pick a color."',
               "No row has a handle: each color dot stays where it was, with blank space at its left.",
               "The rows run the dialog's full width, the same width as for a user who can reorder.",
               'No "Reset order" link shows.'],
              ["No pencil shows on the Red row."]],
  ["S2-N1", "S2-R17"], pics=F(16))
C("D-08", S, "Design: The Color column is a narrow first column with no header text",
  [WO_EDIT, WIDE, LIGHT, cust(), COL_WOS, ORDER_DEFAULT, NAMES_DEFAULT],
  OPEN_L + ["Point at the header of the first column.", "Click the header of the first column.", "Click the header of the first column again."],
  OPEN_L_R + [["The first column, left of On Site, is a narrow column with no header text.", '"Sort by color" shows.'],
              ["An up arrow shows in the column's header.", "The rows run in the color order, Blue first, with the No color row last.",
               "The column headings and the column widths stay where they were: only the row order changed."],
              ["The arrow points down.", "Light Blue is first and the No color row is still last.",
               "The column headings and the column widths still stay where they were."]],
  ["S3-R1", "S3-R2", "S3-R3", "S3-R4", "S3-R5"], pics=F(22, 23, 24, 25, 26))

# ---- Board View and Tech View ---------------------------------------------------------------------------------------------------------
C("D-09", S, "Design: Board View cards show a stripe and a tint across the left half",
  [WO_EDIT, WIDE, LIGHT, cust(), COL_WOS],
  OPEN_B,
  OPEN_B_R[:3] + [["Each colored card has a 4 px stripe at its left edge, rounded with the card's corner, and a tint of its color across the "
                   "left half: solid for the first 15% of the card and fading to clear at the card's middle, as in the attached picture.",
                   f"Design values (light mode): {LIGHTS}.",
                   "The No color card has no stripe and no tint."]],
  ["S4-R1", "CC-BOARD", "CC-NOROW"], pics=F(27, 28))
C("D-10", S, "Design: The Board card ⋯ menu adds Add technician and Change color",
  [WO_EDIT, WIDE, LIGHT, techs("A"), cust(), wo(lead="A")],
  OPEN_B + [CARD_MENU],
  OPEN_B_R + [["A white menu with a shadow opens below the ⋯ and reaches left over the card.",
               'It lists "Reassign lead technician", "Add technician", "Unassign" (in red text) and "Change color", in that order.']],
  ["S4-R3"], pics=F(29, 30, 52))
C("D-11", S, "Design: Tech View rows show the stripe left of the drag handle",
  [WO_EDIT, WIDE, LIGHT, techs("A"), cust(),
   'Have eleven work orders for "§ Customer" in Approved status, all led by "§ Tech A": ten colored with Change color, one in each color '
   "(Blue, Green, Red, Yellow, Purple, Orange, Pink, Gray, Brown, Light Blue), and one left at No color."],
  [OPEN_WO, CLICK_ALL, TECH, SEARCH, TROW_MENU],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["Tech View shows."],
   ["Each colored row has a 4 px stripe at its very left edge, left of the row's drag handle, and a tint of its color, solid to the Customer "
    "cell's right edge and fading out by the Asset cell's right edge.", "The No color row has no stripe and no tint."],
   ["A white menu with a shadow opens, right-aligned under the ⋯.",
    'It lists "Reassign lead technician", "Add technician", "Unassign" (in red text) and "Change color", in that order.']],
  ["S4-R1", "S4-R3", "CC-TECH", "CC-NOROW"], pics=F(31, 32, 33, 34))

# ---- Schedule: Sync and shift colors ---------------------------------------------------------------------------------------------------
C("D-12", S, "Design: The Sync colors switch sits in View options with its caption",
  [ALL, WIDE, LIGHT, sync(False)],
  [SCHED, VIEWOPT, 'Turn on "Sync colors with work orders".', 'Turn off "Sync colors with work orders".'],
  [["The Schedule opens."],
   ['A white panel with a shadow drops from View options and shows "Sync colors with work orders" with, in small gray text under it, '
    '"Changing a color on the schedule or on a work order updates the other."',
    "The switch is off: a gray track with the knob on the left."],
   ["The switch shows blue with the knob on the right, the same as the other View options switches."],
   ["The switch is off again: gray track, knob on the left."]],
  ["S5-R1"], pics=F(35, 36, 37))
C("D-13", S, "Design: Without Settings access the Sync switch is faded with a note",
  [signin(SCV, SCE, lacks=SET), WIDE, LIGHT, 'Make sure "Sync colors with work orders" is on at this location (turned on by a user with Settings access).'],
  [SCHED, VIEWOPT],
  [["The Schedule opens."],
   ['The "Sync colors with work orders" switch shows on but faded (a lighter blue), and its label is grayer than the other labels.',
    '"Set by your manager" shows under the caption.', "The other View options switches look as usual."]],
  ["S5-N1", "M4"], pics=F(38))
C("D-14", S, "Design: A shift's color list stays inside the window, No color first",
  [EDITOR, WIDE, LIGHT, TZ, techs("A"), cust(), wo(lead="A"), sync(False), NAMES_DEFAULT, ORDER_DEFAULT, SHIFT_TMR("Orange")],
  [SCHED, TOMORROW, OPEN_SHIFT, COLOR_LIST],
  [["The Schedule opens."], ["Tomorrow shows."], ["The shift's card opens beside the shift as a white card with a shadow."],
   ["The list stays fully inside the window and clear of the app header at the top.",
    '"No color" is first, then Blue, Green, Red, Yellow, Purple, Orange, Pink, Gray, Brown, Light Blue.',
    "Orange, the current color, has a light gray background."]],
  ["S5-R11", "S5-R13"], pics=F(39, 40))
C("D-15", S, "Design: A recolored shift shows its fill, left border and text in red",
  [EDITOR, WIDE, LIGHT, TZ, techs("A"), cust(), wo(lead="A"), sync(False), SHIFT_TMR("Orange")],
  [SCHED, TOMORROW, OPEN_SHIFT, COLOR_LIST, "Click Red."],
  [["The Schedule opens."], ["Tomorrow shows."], ["The shift's card opens."], ["The color list opens."],
   ['A white toast card with a shadow at the bottom right reads "Shift color updated." with an Undo button and a ×; it does not cover the shift card.',
    f"The shift shows a pale red fill ({COLOR_ROW['Red'][1]}), a red left border ({COLOR_ROW['Red'][3]}) and red title text ({COLOR_ROW['Red'][2]})."]],
  ["S5-R12", "M2", "CC-RED"], pics=F(42, 44))

# ---- Schedule: lead technician ---------------------------------------------------------------------------------------------------------
C("D-16", S, "Design: The Schedule work order card and its two messages",
  [WO_SCHED, WIDE, LIGHT, TZ, techs("A", "B"), cust(), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, "Drop it onto § Tech B's cell for tomorrow.", 'Click "Schedule".', CREATE],
  [["The Schedule opens."], ["The card moves with the pointer."],
   ['The page dims and a white card with rounded corners, titled "Schedule work order", asks to schedule this work order on § Tech B on '
    'tomorrow\'s day, with the note "Schedule also makes § Tech B the work order’s lead technician."',
    'Its buttons read "Cancel", "Schedule shift only" and "Schedule", in sentence case as written.'],
   ["The drop card opens."],
   ["Two white toast cards stack at the bottom right with a small gap between them, neither covering the other:",
    'first "Shift scheduled." with Undo, then "§ Tech B is now the lead technician." with a × and no Undo.']],
  ["S6-R2", "S6-R3", "S6-R6", "S6-R6a", "M5"], pics=F(48, 49, 51))
C("D-17", S, "Design: Board View's Move upcoming shifts question has the clear link",
  [WO_SCHED, WIDE, LIGHT, TZ, techs("A", "B"), cust(), wo(lead="A"), "Have one shift for § Tech A on this whole work order tomorrow at 12:00 noon."],
  OPEN_B + [CARD_MENU, REASSIGN, "Click § Tech B.", 'Click "Move Shifts".'],
  OPEN_B_R + [["The card's menu opens."], ["The technician list opens."],
              ['A question titled "Move upcoming shifts to § Tech B?" opens in front of the faded technician list, reading '
               '"§ Tech A has 1 upcoming shift on this work order."',
               'Its buttons read "Cancel", "Keep Shifts" and "Move Shifts" (Title Case, like every button), with the blue "Move Shifts" at the far right.',
               'A red "Clear shifts instead" link sits under the text, left-aligned.'],
              ['A green toast reads "Moved 1 upcoming shift to § Tech B."', "It sits above the lead-change toast and the two do not overlap."]],
  ["S6-R12", "S6-R13", "S6-R14", "M8"], pics=F(52, 53, 54, 55, 56))
C("D-18", S, "Design: The List's Move upcoming shifts question has no clear link",
  [WO_SCHED, WIDE, LIGHT, TZ, techs("A", "B"), cust(), wo(lead="A"), "Have one shift for § Tech A on this whole work order tomorrow at 12:00 noon."],
  OPEN_L + [ROW_MENU, REASSIGN, "Click § Tech B.", 'Click "Move Shifts".'],
  OPEN_L_R + [["The row's menu opens."], ["The technician list opens."],
              ['A question titled "Move upcoming shifts to § Tech B?" opens in front of the faded technician list, reading '
               '"§ Tech A has 1 upcoming shift on the Schedule for this work order. Shifts that have started or ended stay with § Tech A."',
               'Its buttons read "Cancel", "Keep Shifts" and "Move Shifts".', 'No "Clear shifts instead" link shows.'],
              ['Two green toasts of the same width stack with a small gap: "Lead technician changed." and "Moved 1 upcoming shift to § Tech B."',
               "Neither toast has an Undo button."]],
  ["S6-R10", "S6-R11", "M16", "M8"], pics=F(57, 58, 59))
C("D-19", S, "Design: Unassign on the List asks the clear-shifts question",
  [WO_SCHED, WIDE, LIGHT, TZ, techs("A"), cust(), wo(lead="A"), "Have one shift for § Tech A on this whole work order tomorrow at 12:00 noon."],
  OPEN_L + [ROW_MENU, 'Click "Unassign".', 'Click "Keep Shifts".'],
  OPEN_L_R + [["The row's menu opens."],
              ['One dialog over the dimmed List asks "Clear § Tech A’s scheduled shifts?" with "Cancel", "Keep Shifts" and "Clear Shifts".',
               "Apostrophes show as curly ones (’), not straight ones."],
              ['A green toast reads "Lead technician removed."']],
  ["S6-E1", "S1-R9", "M17"], pics=F(60, 61))
C("D-20", S, "Design: Reassign shift shows the time change and the lead note",
  [WO_SCHED, WIDE, LIGHT, TZ, techs("A", "B"), cust(), wo(lead="A"),
   "Have a shift for § Tech A on this whole work order tomorrow from 12:00 noon to 2:00 PM."],
  [SCHED, TOMORROW, "Drag the shift onto § Tech B's row at 12:30 PM."],
  [["The Schedule opens."], ["Tomorrow shows."],
   ['The page dims and a card titled "Reassign shift" opens in the middle, stating the time change from 12:00 PM – 2:00 PM to 12:30 PM – 2:30 PM.',
    'Its note reads "Reassign also makes § Tech B the work order’s lead technician."',
    'Its buttons read "Cancel", "Reassign shift only" and "Reassign", in sentence case as written.']],
  ["S6-R8", "S6-R9"], pics=F(62, 63, 64))
C("D-21", S, "Design: Reassign series says every day of the job moves",
  [WO_SCHED, WIDE, LIGHT, TZ, techs("A", "B"), cust(), wo(lead="A"),
   "Have a series for § Tech A on this whole work order that runs from this Friday to next Tuesday, starting at 12:00 noon "
   "(book it from the drop card so it carries across working days)."],
  [SCHED, "Click Week in the Schedule toolbar.", "Drag the series banner onto § Tech B's row."],
  [["The Schedule opens."], ["Week view shows the series as one banner."],
   ['A card titled "Reassign series" asks "Move this recurring job to § Tech B?"',
    'It reads "Every day of this job moves with it, including days outside this week. The days themselves do not change."',
    'Its note reads "Reassign also makes § Tech B the work order’s lead technician."',
    'Its buttons read "Cancel", "Reassign shift only" and "Reassign".']],
  ["S6-R8", "S6-R9"], pics=F(65))
C("D-22", S, "Design: On an Invoiced work order the lead items are grayed out",
  [WO_EDIT, WIDE, LIGHT, techs("A"), cust(), wo(lead="A", status="Invoiced")],
  OPEN_L + [ROW_MENU, 'Point at "Reassign lead technician".'],
  OPEN_L_R + [['"Reassign lead technician", "Add technician" and "Unassign" are grayed out.', '"Change color" stays in normal dark text and can be clicked.'],
              ['"Invoiced · can’t be reassigned" shows.']],
  ["S1-R7", "S1-R8", "S7-N2"], pics=F(66))

# ---- Add technician -----------------------------------------------------------------------------------------------------------------
C("D-23", S, "Design: Add technician grays out the lead and technicians on all lines",
  [WO_EDIT, WIDE, LIGHT, techs("A", "B", "C", "D"), cust(), wo(lead="A", desc='with "§ Tech B" already on both lines')],
  OPEN_B + [CARD_MENU, ADD_TECH, "Click § Tech C.", "Click § Tech D.", "Click the Add button."],
  OPEN_B_R + [["The card's menu opens."],
              ['A dialog titled "Add technician" opens over the dimmed board, with the work order number and "§ Customer" under the title and a '
               '"Search technicians" field.',
               '§ Tech A is grayed out as "Lead" and § Tech B as "On all lines"; their names and second lines are gray and they cannot be checked.',
               "The other technicians show in black text.", "The Add button is pale and disabled and reads Add technicians."],
              ["§ Tech C's row turns light blue with a check at its right edge.", "The button reads Add 1 technician."],
              ["§ Tech D's row turns light blue with a check too.", "The button reads Add 2 technicians."],
              ["The dialog closes.", 'A green toast reads "Added § Tech C and § Tech D to 2 lines." with no Undo; it may wrap onto two lines.']],
  ["S7-R1", "S7-R2", "S7-R3", "S7-R4", "S7-R5", "S7-R6", "M10"], pics=F(67, 68, 69, 70))
C("D-24", S, "Design: Add technician shows its no-match message in gray",
  [WO_EDIT, WIDE, LIGHT, techs("A"), cust(), wo(lead="A")],
  OPEN_B + [CARD_MENU, ADD_TECH, 'Type "zzz" in "Search technicians".'],
  OPEN_B_R + [["The card's menu opens."], ['The "Add technician" dialog opens.'],
              ['"No technicians match “zzz”." shows in gray, centered in the list area.', "The Add button is pale and disabled."]],
  ["S7-R2a", "M22"], pics=F(72))

# ---- Schedule improvements --------------------------------------------------------------------------------------------------------------
C("D-25", S, "Design: Technician rows add the hours line, over-booked in orange",
  [signin(SCV, SCE, WOV), WIDE, LIGHT, TZ, TOMORROW_WD, techs("A", "B"), HOURS_A,
   "Give § Tech B working hours of 8:00 AM to 4:00 PM (8 hours) on every weekday.", cust(), wo(lead="A"),
   'Make sure "Capacity Planning" is on in the Schedule\'s View options.',
   "Have shifts on this work order tomorrow: 5 hours for § Tech A (for example 8:00 AM to 1:00 PM) and 9.5 hours for § Tech B "
   "(for example 7:00 AM to 12:00 noon and 1:00 PM to 5:30 PM)."],
  [SCHED, "Click Day in the Schedule toolbar.", TOMORROW],
  [["The Schedule opens."], ["Day view shows."],
   ['Under each technician\'s name and role, a third line shows booked over available hours: § Tech A\'s reads "5 / 8h".',
    '§ Tech B\'s reads "9.5 / 8h · +1.5h", with a middle dot before the overage, in the orange warning tone (#b54708), not red.']],
  ["S8-R1", "S8-R4", "CC-WARN"], pics=F(76, 77))
C("D-26", S, "Design: The drop card shows Start time, Hours and a gray over-time note",
  [signin(SCV, SCE, WOV), WIDE, LIGHT, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), EST2],
  [SCHED, "Click Day in the Schedule toolbar.", TOMORROW, DRAG, "Drop it onto § Tech A's row at 2:00 PM.", "Click the Hours + twice."],
  [["The Schedule opens."], ["Day view shows."], ["Tomorrow shows."], ["The card moves with the pointer."],
   ["The drop card opens with the Entire work order and Choose lines tabs, a Start time field reading 2:00 PM and Hours at 2."],
   ['Hours reads 2.5 and "0.5h over what’s left to schedule" shows under Hours in gray text, not red or orange.']],
  ["S8-R7", "S8-R8", "S8-R9", "M19"], pics=F(80, 81, 82))

# ---- Widths, stress data (checklist lines 6 and 9) ---------------------------------------------------------------------------------------
C("D-27", S, "Design: The List with its Color column fits at 1440 and 1536 px wide",
  [WO_EDIT, LIGHT, cust(), COL_WOS],
  ["Set the browser window to 1440 px wide.", OPEN_WO, CLICK_ALL, LIST, SEARCH, ROW_MENU, "Press Escape.",
   "Set the browser window to 1536 px wide."],
  [["The window is 1440 px wide."], ["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."],
   ["The narrow Color column, On Site and the other column headings each show in full; no heading or cell text runs over the next column.",
    "Each row's stripe and tint stay inside the row."],
   ["The ⋯ menu opens fully inside the window."], ["The menu closes."],
   ["The same holds at 1536 px: every heading shows in full and nothing overlaps."]],
  ["S3-R1", "S1-R5", "DD-WIDTH"], pics=F(2, 3))
C("D-28", S, "Design: Long and special color names stay inside their rows everywhere",
  [EDITOR, WIDE, LIGHT, TZ, techs("A"), cust(), wo("colored Light Blue (set with Change color)", lead="A"), sync(False), NAMES_DEFAULT,
   SHIFT_TMR("Light Blue"),
   'Rename Brown in the Change color list to a 60-character name with spaces, for example "§ Waiting on the customer to approve the extra work"; '
   "type spaces and letters until the field holds 60 characters.",
   "Rename Pink to a name with special characters: type § R&D, then a double quote, an apostrophe, a less-than sign and a greater-than sign."],
  OPEN_L + [ROW_MENU, CHANGE_COLOR, "Click the pencil on the Light Blue row.",
            'Type a 60-character name with no spaces, for example "§-ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ", until the field is full.',
            "Press Enter.", "Click Cancel.", "Point at the stripe of the work order's row.", SCHED, TOMORROW, OPEN_SHIFT, COLOR_LIST],
  OPEN_L_R + [["The row's menu opens."], ['The "Change color" dialog opens.'], ["The name field opens."], ["The field holds 60 characters."],
              ["Each of the three names (no spaces, with spaces, special characters) shows in full, wrapped inside its own row, or shortened "
               "with three dots; none runs over the next row, the handle, the dot or the check.",
               "The special characters show exactly as typed."],
              ["The dialog closes."],
              ["The tooltip shows the long name followed by (Light Blue), inside the window; it is not cut off at the window's edge."],
              ["The Schedule opens."], ["Tomorrow shows."], ["The shift's card opens.", "Its color field shows the long name, wrapped or shortened inside the field."],
              ["Every name in the list stays inside its own row (wrapped or shortened with three dots) and the list stays inside the window."]],
  ["S2-R14", "S2-R15", "S1-R4", "S5-R11", "DD-STRESS"], pics=F(13, 40))
C("D-29", S, "Design: Long technician and customer names stay inside Add technician",
  [WO_EDIT, WIDE, LIGHT,
   'Have a technician whose full name has spaces and is about 50 characters long, for example "§ Maximiliana Christobelle Montgomery-Featherstone", '
   "and one whose name is about 40 characters with no spaces, for example \"§-Bartholomewsonandersonvanderbilt\": both active staff members at this "
   "location with Time Clock on and a Role other than Office User or Time Clock User.",
   'Have a customer whose name is about 60 characters, for example "§ Northern Plains Agricultural Equipment and Services".',
   "Have a work order for that customer in Approved status with 2 approved lines and no lead technician."],
  [OPEN_WO, CLICK_ALL, BOARD, 'Type "§ Northern" in Search.', CARD_MENU, ADD_TECH, "Click the technician with the long name with spaces.",
   "Click the technician with the long name with no spaces."],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["Board View shows."],
   ["The work order's card shows; its long customer name wraps or is shortened with three dots inside the card."],
   ["The card's menu opens."],
   ["The customer name under the dialog's title wraps or is shortened with three dots, and never runs over the search field.",
    "Each long technician name wraps or is shortened inside its own row; no row overlaps the next."],
   ["The row turns light blue and its check mark at the right edge is fully visible beside the long name."],
   ["The row turns light blue and its check mark is fully visible; the name does not push the check out of the row."]],
  ["S7-R1", "S7-R3", "DD-STRESS"], pics=F(68, 69))

# ---- Held design versions (Rule 130): the design differs from the PRD; held until the PO rules --------------------------------------------
C("D-90", S, "Design: The color order link reads Reset Order with a capital O",
  [EDITOR, WIDE, LIGHT, cust(), wo(), ORDER_DEFAULT],
  OPEN_L + [ROW_MENU, CHANGE_COLOR, "Drag the Red row by its handle above the Blue row."],
  OPEN_L_R + [["The row's menu opens."], ['The "Change color" dialog opens.'],
              ['Red is first and the link under the "No color" row reads "Reset Order", with a capital O, as the design draws it.']],
  ["S2-R9"], pics=F(15), marker=PO_HOLD(2), held=True, design=True)
C("D-91", S, "Design: The drop card's start field is labelled Start Time",
  [signin(SCV, SCE, WOV), WIDE, LIGHT, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), EST2],
  [SCHED, "Click Day in the Schedule toolbar.", TOMORROW, DRAG, "Drop it onto § Tech A's row at 2:00 PM."],
  [["The Schedule opens."], ["Day view shows."], ["Tomorrow shows."], ["The card moves with the pointer."],
   ['The drop card\'s field above the time reads "Start Time", with a capital T, as the design draws it.']],
  ["S8-R9"], pics=F(82), marker=PO_HOLD(3), held=True, design=True)
C("D-92", S, "Design: The Add technician no-match message has no full stop",
  [WO_EDIT, WIDE, LIGHT, techs("A"), cust(), wo(lead="A")],
  OPEN_B + [CARD_MENU, ADD_TECH, 'Type "zzz" in "Search technicians".'],
  OPEN_B_R + [["The card's menu opens."], ['The "Add technician" dialog opens.'],
              ['"No technicians match “zzz”" shows, with no full stop at the end, as the design draws it.']],
  ["M22"], pics=F(72), marker=PO_HOLD(4), held=True, design=True)
C("D-93", S, "Design: A color rename race also shows a red error toast",
  ["Sign in as a user whose role has Work orders → View, Work orders → Create & Edit, Schedule → View and Schedule → Create & Edit, at the test location, "
   "in one browser; this is user 1.",
   "In a second browser (or a private window), sign in at the same location as a second user with the same permissions; this is user 2.",
   WIDE, LIGHT, cust(), wo(), NAMES_DEFAULT],
  ["As user 1, open the work order's Change color dialog from the List.", "As user 1, click the pencil on the Light Blue row.",
   "As user 2, open the same work order's Change color dialog from the List.", "As user 2, click the pencil on the Light Blue row.",
   'As user 1, type "§ Return visit" in place of the name.', "As user 1, press Enter.",
   'As user 2, type "§ Comeback" in place of the name.', "As user 2, press Enter."],
  [["User 1's dialog opens."], ["User 1's name field opens."], ["User 2's dialog opens."], ["User 2's name field opens."],
   ['User 1\'s field reads "§ Return visit".'], ['User 1\'s row reads "§ Return visit".'], ['User 2\'s field reads "§ Comeback".'],
   ['User 2\'s field shows "§ Return visit" again, with "Someone else just renamed this color. The current name is back in the field. Change it again to keep yours." '
    "under the list.",
    'A red toast at the bottom right also shows "Someone else just renamed that color.", "Please try again." and "Please try to resolve this." '
    "with Close, as the design draws it."]],
  ["S2-E1", "M3"], pics=F(20, 21), marker=PO_HOLD(5), held=True, design=True)

# every case above is a design case
import wsr_lib as _L
for _c in _L.CASES:
    if _c["sec"] == S: _c["design"] = True
