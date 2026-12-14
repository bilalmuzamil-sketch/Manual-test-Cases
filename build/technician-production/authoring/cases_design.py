"""Design - how it looks (Rules 126, 133). One "Design: " case per screen and state the design draws, with its pictures attached; the
checklist lines 6 (widths 1440/1536), 9 (stress names) and 10 (layout stays put); and the held design-version cases for every
design-vs-PRD difference (Rule 130), each waiting on its own part of PO question 1. Expected results follow the PRD where it speaks;
where the PRD is silent on the look, the design is the source (Rule 126). Figure numbers are the entries of the two
DESIGN-IMAGE-TRANSCRIPTION files (fig(n) attaches design figure n)."""
from tp_lib import C, fig, PO_HOLD
from common import *

S = "DESIGN"
W1600 = "Use a desktop browser window 1,600 px wide with the sidebar open, in light mode."
WIDE = "Use a desktop browser window about 1,920 px wide with the sidebar open, in light mode."
DARK = "Use a desktop browser window about 1,700 px wide with the sidebar open, in dark mode."
TWO_LOC = signin(PA, FULL, where="at two locations, § Location-A and § Location-B")
DEFAULT_COLS = "Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on)."
SHOT = "Take a screenshot of the table."
SHOT_R = ["You have a picture of where every column header and the Totals row sit."]
SAME = ("Compared with the screenshot, every column header keeps its place and its width, and the Totals row and the Subtotal "
        "column stay where they were.")

# Three rows and Totals: § Ana +0.50 (green), § Ben -0.50 (red), Unassigned +1.00 with a long dash in ELR.
BASE = [techs("Ana", "Ben"), cust(),
        wo(est="2.00", labor="200.00", parts="50.00"), clocked(("Ana", "1.50")), complete(),
        wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ben", "1.50"), line="Line 2"), complete("Line 2"),
        wo(num="3", line="Line 3", est="1.00", labor="100.00", parts="", extra="with no technician assigned and nobody clocked into it"),
        complete("Line 3")]
BASE_ROWS = ["Unassigned is the first row: Estimated Hrs 1.00, Clocked Hrs 0.00, Labor Delta +1.00, ELR a long dash (—), Subtotal $100.00.",
             "§ Ana: Labor Delta +0.50 in green, ELR $133.33/hr, Subtotal $250.00. § Ben: Labor Delta -0.50 in red, ELR $66.67/hr, "
             "Subtotal $100.00."]
# § Ana with a clocked line, a line nobody clocked and a long customer name.
LINES = [techs("Ana"), 'Have a customer named "§ Customer with a long company name for the cut-off test".',
         'Have work order 1 for "§ Customer with a long company name for the cut-off test" at this location with three approved lines: '
         '"§ Line 1 Replace both hoses at the upper radiator pipe" (Estimated time 1.00 hours, labor $100.00, parts $20.00), '
         '"§ Line 2" (Estimated time 1.00 hours, labor $100.00, no parts) and "§ Line 3" (Estimated time 1.00 hours, labor $100.00, no parts).',
         '§ Ana clocked into "§ Line 1 Replace both hoses at the upper radiator pipe" for exactly 0.75 hours and into "§ Line 2" for exactly '
         "1.00 hour today " + CLOCK_HOW + ".",
         '"§ Line 3" is assigned to § Ana and nobody clocked it.',
         "All three lines are marked Complete today."]
def many_lines(name="Ana", n=30):
    return (f"§ {name} has {n} counted work order lines finished this month (each clocked " + CLOCK_HOW + " and marked Complete), "
            "enough that the expanded lines fill more than one screen.")
NINE = ["Have nine technicians, \"§ Ana\", \"§ Ben\", \"§ Cal\", \"§ Dee\", \"§ Eva\", \"§ Fay\", \"§ Gus\", \"§ Hal\" and \"§ Ivy\": active "
        "staff members at this location with Time Clock on.", cust(),
        'Have work order 1 for "§ Customer" at this location with nine approved lines (Estimated time 1.00 hours, labor $100.00 each), '
        "each assigned to a different one of the nine technicians, nobody clocked into them, all marked Complete today."]
def me(*perms):
    return (f'Sign in as "§ Ana", a technician at this location whose staff record has Time Clock on, whose role has {join(list(perms))}.')
PROFILE, MTS = "Click your name at the top right.", "Click My Timesheets."
OPEN_MTS_R = [["The profile menu opens."], ["My Timesheets opens."]]
MY_LINE = [cust(), wo(est="2.00", labor="200.00", parts="", extra="Tech time 1.50 hours"), clocked(("Ana", "2.25")), complete()]

# ---- Find the report, page frame, info icon (boards Main, find-report-open, overview) ---------------------------------------------
C("D-01", S, "Design: Technician Production sits third in Performance, highlighted when open",
  [REP, DESK],
  OPEN2,
  [["The Reports menu opens.", "Under Performance, Technician Production is third, right after Technician Efficiency, with its own icon "
    "(the briefcase with a clock) that no other report in the menu uses."],
   ["The report opens.", "In the left menu, the Technician Production item and its icon turn blue, as in the attached picture."]],
  ["S1-R1", "S1-R2"], pics=fig(0, 1, 2))
C("D-02", S, "Design: The report page looks as in the design on first opening",
  [REP, DESK, FRESH, DEFAULT_COLS] + BASE,
  OPEN2,
  [["The Reports menu opens."],
   ['The title "Technician Production" has a grey info icon beside it; the Invoiced and Completed tabs and the filter chips sit under it, '
    "the chips light blue with blue text, as in the attached picture.",
    'The chips read "Date: This month", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians" and '
    '"Labor Rate: All labor rates" (and the Location chip names the current location, if the account has more than one).',
    "The headers, left to right: the expand-all double chevron, Technician with a small dark ▲, Date, Work Order, Customer, WO Line, "
    "Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Labor Earned, Parts Earned, Subtotal. No header wraps onto a second line.",
    "Collapsed rows show a › chevron before the bold name; Subtotal is bold on every row.",
    BASE_ROWS[0], BASE_ROWS[1],
    "The Totals row closes the table, all bold: Estimated Hrs 4.00, Clocked Hrs 3.00, Labor Delta +1.00 in green, Subtotal $450.00."]],
  ["S2-R1", "S2-R2", "S2-R3", "S2-R9", "S7-R7", "S7-R10", "S7-R14", "T-DASH"], pics=fig(3, 5))
C("D-03", S, "Design: The info icon turns blue and shows a dark tooltip",
  [REP, DESK],
  OPEN2 + ["Point at the info icon beside the title."],
  OPEN2_R + [["The icon turns blue.",
              'A dark grey box with slightly rounded corners and white text shows "Hours and sales per technician. Shared lines split by '
              'clocked time. Lines nobody clocked go to the assigned technician. Credits not included."',
              "The box has no arrow and sits over the tabs and the first chips, as in the attached picture."]],
  ["S1-R5"], pics=fig(4))
C("D-04", S, "Design: The active tab is blue with a blue underline",
  [REP, DESK, FRESH] + BASE,
  OPEN2 + [INV_TAB],
  OPEN2_R + [["The Invoiced tab is active: its label is blue with a 2 px blue underline as wide as the label; Completed is in the normal "
              "text colour with no underline.", "Neither label is in capitals.",
              'The money headers read "Labor Invoiced" and "Parts Invoiced"; Subtotal keeps its header.']],
  ["S3-R1", "S3-R2", "S3-R7", "S3-R8"], pics=fig(5, 6))
C("D-05", S, "Design: At 1,600 px the chips move to their own lines under the tabs",
  [REP, W1600] + BASE,
  OPEN2,
  OPEN2_R[:1] + [["The tabs sit on their own line under the title.",
                  "The chips sit under the tabs, left-aligned with the title, on two lines: Date, Hours, Lines, Technician and Labor Rate on "
                  "the first, Location on the second (or every chip on one line, if the test account has one location, so no Location chip).",
                  "No chip is hidden behind a scroll arrow and no chip overlaps another, as in the attached pictures."]],
  ["S5-R1", "S5-E3", "KD-WRAP"], pics=fig(3, 5, 16))

# ---- Filter panels (boards filters-*) ------------------------------------------------------------------------------------------------
C("D-06", S, "Design: The Date panel is a white list of radio options",
  [REP, DESK],
  OPEN2 + [DATE_CHIP],
  OPEN2_R + [["A white panel with rounded corners and a soft shadow opens, left-aligned under the Date chip, over the table.",
              "It lists Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year, Last year "
              "and Custom, each with a radio circle: the empty ones light grey outlines, This month filled blue."]],
  ["S5-R2"], pics=fig(9))
C("D-07", S, "Design: The Hours and Lines panels show two radio options each",
  [REP_FULL, DESK],
  OPEN2 + [HOURS_CHIP, CLOSE, LINES_CHIP],
  OPEN2_R + [['A small white panel with rounded corners and a shadow opens under the Hours chip: "Estimated time" with its radio filled '
              'blue (white centre dot), "Tech time" with an empty radio.'],
             ["The panel closes."],
             ['The same small white panel opens under the Lines chip: "All lines" filled blue, "Clocked lines only" empty.']],
  ["S5-R5", "S5-R6"], pics=fig(10, 12))
C("D-08", S, "Design: The Technician panel has a search box and blue checkboxes",
  [REP, DESK] + NINE,
  OPEN2 + [TECH_CHIP, 'Type "§ Ivy" in "Search technicians".'],
  OPEN2_R + [['A white panel with rounded corners and a shadow opens over the table, with a "Search technicians" box at the top.',
              "Under the select-all control, the nine technicians are listed A to Z, each with a square checkbox with a blue outline and a "
              "blue tick; the list scrolls inside the panel."],
             ["Only § Ivy is listed, still ticked."]],
  ["S5-R8", "S5-R20"], pics=fig(14))
C("D-09", S, "Design: The Labor Rate panel lists No labor rate first, then A to Z",
  [REP, DESK, techs("Ana"), labor_rate("Zeta rate", "150.00"), labor_rate("alpha rate", "120.00"), cust(),
   'Have work order 1 for "§ Customer" at this location with three approved lines, each Estimated time 1.00 hours and labor $100.00: '
   '"§ Line 1" on labor rate "§ Zeta rate", "§ Line 2" on "§ alpha rate" and "§ Line 3" with no labor rate.',
   "§ Ana clocked into each of the three lines for exactly 1.00 hour today " + CLOCK_HOW + ".", "All three lines are marked Complete today."],
  OPEN2 + [LR_CHIP],
  OPEN2_R + [['The same white panel opens: "No labor rate" first, then the labor rates A to Z, ignoring capitals, so "§ alpha rate" comes '
              'before "§ Zeta rate".', "Each name keeps its own capitals and every box is ticked blue."]],
  ["S5-R12"], pics=fig(15))
C("D-10", S, "Design: The Location panel ticks the current location only",
  [TWO_LOC, DESK, "Sign in at § Location-A."],
  OPEN2 + [LOC_CHIP],
  OPEN2_R + [["The Location chip shows § Location-A, shortened with three dots if it does not fit.",
              "A white panel opens: § Location-A has a blue-outlined box with a blue tick; § Location-B has an empty light grey box."]],
  ["S5-R18"], pics=fig(16))
C("D-11", S, "Design: Without Full View the Hours panel shows one option",
  [signin(PA, TECHV, lacks=FULL), DESK],
  OPEN2 + [HOURS_CHIP],
  OPEN2_R + [['A small white card opens under the Hours chip with one option, "Estimated time", its radio filled blue.',
              '"Tech time" is not offered.']],
  ["S5-N1"], pics=fig(44))

# ---- Technician lines (boards expand-*) -----------------------------------------------------------------------------------------------
C("D-12", S, "Design: Expanded lines show blue links, colored deltas and a bold Subtotal",
  [REP_ALL, DESK, DEFAULT_COLS] + LINES,
  OPEN2 + [expand("Ana")],
  OPEN2_R + [["§ Ana's chevron turns blue and points down.",
              "Each line row has no chevron and a blank Technician cell; its first text is the date in the Date column, newest first.",
              "Work order numbers and the customer name are blue; the long customer name and long WO Line are cut with three dots.",
              "Labor Delta reads +0.25 in green on the first line and 0.00 in the normal text colour, with no sign, on the second.",
              "Line values are not bold, except Subtotal, which is bold on every row."]],
  ["S6-R1", "S6-R6", "S6-R7", "S6-R15a", "S6-R16", "S6-R17"], pics=fig(7, 17))
C("D-13", S, "Design: The Not clocked tag is small grey text with no pill",
  [REP, DESK] + LINES,
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['On the "§ Line 3" row, the Technician cell reads "Not clocked" in small grey text, with no pill and no fill.',
              "That line reads Clocked Hrs 0.00, Labor Delta +1.00 in green and a long dash (—) in ELR."]],
  ["S6-R14", "S10-R6", "S6-R10"], pics=fig(19, 21, 31))
C("D-14", S, "Design: Pointing at a cut-off cell shows its full text in a dark box",
  [REP, DESK] + LINES,
  OPEN2 + [expand("Ana"), 'Point at the cut-off WO Line "§ Line 1 Replace both hoses at the upper radiator pipe".'],
  OPEN2_R + [["§ Ana's lines show."],
             ["The row gets a light grey highlight across its full width.",
              "A dark grey box with white text shows the full WO Line under the cell, over the next row, as in the attached pictures."]],
  ["S6-R17"], pics=fig(23, 24))
C("D-15", S, "Design: Negative money shows in brackets in the normal text colour",
  [REP, DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" at this location with one approved line, "§ Line 1": Estimated time 1.00 hours, no labor, '
   "and one part credited back (quantity -1 at $17.61), so the work order's parts net -$17.61.",
   clocked(("Ana", "1.00")), complete(), invoiced("1")],
  OPEN2 + [INV_TAB],
  OPEN2_R + [["§ Ana's Parts Invoiced reads (-$17.61) and Subtotal (-$17.61), in the normal text colour, not red; the Subtotal one is bold."]],
  ["SC-4", "COL-PARTS"], pics=fig(25))
C("D-16", S, "Design: The pinned technician row covers the lines scrolled under it",
  [REP, DESK, techs("Ana", "Ben"), many_lines("Ana"), "§ Ben has one counted line finished this month."],
  OPEN2 + [expand("Ana"), "Scroll down through § Ana's lines."],
  OPEN2_R + [["§ Ana's lines show."],
             ["The § Ana row stays fixed under the column headers on a solid background, with its chevron pointing down; the lines "
              "scrolling under it do not show through, as in the attached pictures."]],
  ["S6-R3", "S6-R4"], pics=fig(18, 19, 20))
C("D-17", S, "Design: Expand all shows every technician's lines, Unassigned first",
  [REP, DESK] + BASE,
  OPEN2 + ["Click the double chevron in the column header row."],
  OPEN2_R + [["The header icon turns into a double chevron pointing up.",
              'Every technician is expanded, starting with Unassigned and its "§ Line 3", whose ELR is a long dash (—).']],
  ["S6-R2"], pics=fig(22))

# ---- Columns and sorting (boards columns-*) -------------------------------------------------------------------------------------------
C("D-18", S, "Design: Column Selection shows on and off toggles",
  [REP, DESK, DEFAULT_COLS] + BASE,
  OPEN2 + [COLSEL],
  OPEN2_R + [["A white panel with a shadow opens, right-aligned under the Column Selection icon, over the right-hand columns.",
              "Jobs and Billed Labor Rate are off: white knob on the left, light grey track. Every other column is on: blue knob on the "
              "right, light blue track.", "Technician and Location are not in the list."]],
  ["S7-R2", "S7-R3", "S7-R5"], pics=fig(26))
C("D-19", S, "Design: Turning on Jobs and Billed Labor Rate keeps Subtotal at the right",
  [REP, DESK, DEFAULT_COLS] + BASE,
  OPEN2 + [COLSEL, "Turn on Jobs.", "Turn on Billed Labor Rate.", CLOSE],
  OPEN2_R + [["The Column Selection panel opens."], ["The Jobs column shows whole numbers, right-aligned."],
             ["The Billed Labor Rate column shows; it is blank on every technician row."],
             ["The table is now wider than the window and scrolls sideways.",
              "Subtotal stays at the right edge, bold, with the column before it passing under it."]],
  ["S7-R5", "S7-R6", "S7-R8", "S6-R13", "S7-N1"], pics=fig(27, 28))
C("D-20", S, "Design: Scrolled sideways, only Subtotal stays in view",
  [REP, DESK, "Make sure every column is turned on in Column Selection."] + BASE,
  OPEN2 + ["Scroll the table all the way to the right."],
  OPEN2_R + [["The other columns pass under Subtotal, which stays pinned at the right edge, bold in the header, every row and Totals.",
              "The Technician column and the Totals label scroll away with the other columns, as in the attached picture."]],
  ["S7-R7", "S7-R8"], pics=fig(28, 29))
C("D-21", S, "Design: A Location column appears when both locations are selected",
  [TWO_LOC, DESK, "Sign in at § Location-A."] + [techs("Ana"), cust()] +
  ['Have work order 1 for "§ Customer" at § Location-A and work order 2 for "§ Customer" at § Location-B, each with one approved line '
   "(Estimated time 1.00 hours, labor $100.00), § Ana clocked into each for exactly 1.00 hour today " + CLOCK_HOW + ", both lines marked "
   "Complete today."],
  OPEN2 + [LOC_CHIP, "Tick § Location-B.", CLOSE, expand("Ana")],
  OPEN2_R + [["The Location panel opens."], ["Both locations are ticked."],
             ["A Location column shows between WO Line and Estimated Hrs."],
             ["Each line shows its location, cut with three dots if long.",
              "The § Location-A work order number is blue; the § Location-B number is plain text in the normal colour.",
              "The customer name is blue on both lines."]],
  ["S7-R3", "S6-N3", "S6-R15a"], pics=fig(30, 31))
C("D-22", S, "Design: The sort arrow shows only on the sorted header",
  [REP, DESK] + BASE,
  OPEN2 + ["Click the Subtotal column header.", "Click the Subtotal column header again."],
  OPEN2_R + [["A small dark ▼ shows beside Subtotal; Technician has no arrow.",
              "Unassigned stays first; § Ana ($250.00) comes before § Ben ($100.00)."],
             ["A small dark ▲ shows beside Subtotal.", "Unassigned stays first; § Ben comes before § Ana."]],
  ["S7-R13", "S7-R15", "S7-R16"], pics=fig(32, 33))
C("D-23", S, "Design: At 1,920 px Customer widens and no line hides behind Totals",
  [REP, WIDE, DEFAULT_COLS] + LINES,
  OPEN2 + ["Click the double chevron in the column header row."],
  OPEN2_R + [["The header icon is a double chevron pointing up.",
              "The Customer column is about 190 px wide, so more of the long customer name shows before it is cut; the WO Line column "
              "takes the rest.", "The last line ends above the Totals row; no row is half hidden behind it."]],
  ["S7-R23"], pics=fig(34))

# ---- Exports (boards exports-*) -------------------------------------------------------------------------------------------------------
SUM_PDF, EXP_PDF = 'Click "Download Summary (PDF)".', 'Click "Download Expanded View (PDF)".'
SUM_CSV, EXP_CSV = 'Click "Download Summary (CSV)".', 'Click "Download Expanded View (CSV)".'
OPEN_FILE = "Open the downloaded file."
OPEN_CSV = "Open the downloaded file in a spreadsheet app."
C("D-24", S, "Design: The three-dot menu lists four downloads with no icons",
  [REP, DESK],
  OPEN2 + [MORE],
  OPEN2_R + [["A menu drops from the three dots, right-aligned under them, over the chips and headers.",
              'It lists, in plain dark text with no icons and no dividers: "Download Summary (PDF)", "Download Expanded View (PDF)", '
              '"Download Summary (CSV)", "Download Expanded View (CSV)".']],
  ["S8-R1"], pics=fig(35))
C("D-25", S, "Design: The Summary PDF reads like the screen",
  [REP, DESK, DEFAULT_COLS] + BASE,
  OPEN2 + [MORE, SUM_PDF, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ['A toast shows "Success" with "Data exported successfully."'],
             ['The PDF is landscape. "Technician Production Report" is the large bold title, with the ShopView logo; the company name and '
              'the location name follow, then "Date Range:", "Tab: Completed", "Hours: Estimated time", "Lines: All lines" and '
              '"Locations:" with the labels bold and the values regular.',
              "Rows alternate white and a very light blue-grey. Technician names and numbers are bold on technician rows; numbers are "
              "right-aligned.",
              "Labor Delta is green for § Ana's +0.50 and red for § Ben's -0.50; ELR reads $133.33/hr, and a long dash (—) for Unassigned.",
              "Subtotal is bold in the header, every row and Totals, as on the screen.",
              'The footer reads "Software Powered by ShopView" and "Page 1 of" with the page count.']],
  ["S8-R8", "S8-R9", "S8-R12", "S8-R14", "S8-R19", "MSG-2"], pics=fig(36, 37))
C("D-26", S, "Design: The Expanded PDF shows each line in full under its technician",
  [REP, DESK, DEFAULT_COLS] + LINES,
  OPEN2 + [MORE, EXP_PDF, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A PDF downloads."],
             ["The § Ana row is bold across every number; her three lines follow in regular weight, with only Subtotal bold.",
              'The number column is headed "Work Order"; the long customer name and the long WO Line show in full, with no three dots.',
              '"Not clocked" shows in regular grey text in the Technician column of the "§ Line 3" line, with a long dash (—) in ELR.',
              "Labor Delta is green for a positive value and plain for 0.00."]],
  ["S8-R2", "S8-R4", "S8-R14", "S8-R17"], pics=fig(39))
C("D-27", S, "Design: The CSV files are plain grids with the filter lines on top",
  [REP, DESK, DEFAULT_COLS] + BASE,
  OPEN2 + [MORE, SUM_CSV, OPEN_CSV],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."],
             ['Row 1 starts with "Date Range:", then "Tab: Completed", "Hours: Estimated time", "Lines: All lines" and "Locations:"; there '
              "is no title, company or logo line.",
              "The column headers follow, then the rows as plain numbers: no $, no /hr, no thousands separators, no colour and no bold.",
              "Labor Delta keeps its sign (+0.50, -0.50); Unassigned's ELR is an empty cell."]],
  ["S8-R13", "S8-R15", "S8-R16"], pics=fig(38, 40))
C("D-28", S, "Design: The PDF-too-large message is a red toast with a warning icon",
  [REP, DESK, "Use a location with about a year of work (well over 1,000 technician and line rows when expanded)."],
  OPEN2 + [DATE_CHIP, 'Click "Last year".', MORE, EXP_PDF],
  OPEN2_R + [["The Date panel opens."], ["The report shows last year."], ["The menu opens."],
             ["No file downloads.",
              'A solid red toast with white text and a white warning triangle on its left shows "This report is too large for PDF. Export '
              'it as CSV, or narrow the filters, then try again." and fades after about 5 seconds.']],
  ["S8-N2", "MSG-4"], pics=fig(41))

C("D-48", S, "Design: The Invoiced Summary PDF uses the Invoiced headers",
  [REP, DESK, DEFAULT_COLS] + BASE + [invoiced("1"), invoiced("2"), invoiced("3")],
  OPEN2 + [INV_TAB, MORE, SUM_PDF, OPEN_FILE],
  OPEN2_R + [["The Invoiced tab shows."], ["The menu opens."], ["A PDF downloads."],
             ['The header lines read "Tab: Invoiced"; the money columns are headed "Labor Invoiced" and "Parts Invoiced", with the same '
              "look as the Completed PDF (zebra rows, green and red Labor Delta)."]],
  ["S8-R9", "S3-R7", "S8-R14"], pics=fig(37))
C("D-49", S, "Design: Each chip shows its current value and grows with it",
  [TWO_LOC, DESK, "Sign in at § Location-A."] + BASE,
  OPEN2 + [LINES_CHIP, 'Click "Clocked lines only".', CLOSE, LOC_CHIP, "Tick § Location-B.", CLOSE],
  OPEN2_R + [["The Lines panel opens."], ['The chip reads "Lines: Clocked lines only".'],
             ["The Lines chip is wider and pushes the Technician and Labor Rate chips to the right; no chip overlaps another."],
             ["The Location panel opens."], ["Both locations are ticked."],
             ['The chip reads "Location: All locations".']],
  ["S5-R6", "S5-R18", "S5-E3"], pics=fig(13, 30))

# ---- Empty and edge states (boards edge-*) --------------------------------------------------------------------------------------------
C("D-29", S, "Design: The empty state shows a magnifier and two lines of text",
  [REP, DESK, "Make sure nothing was finished or invoiced at this location next month (pick a month with no work)."],
  OPEN2 + [DATE_CHIP, 'Click "Custom".', "Pick the first day of next month as the start date.", "Pick the last day of next month as the end date."],
  OPEN2_R + [["The Date panel opens."], ["The calendar for a custom range shows."], ["The start date is set."],
             ["The column headers stay; there are no rows and no Totals row.",
              'Under the headers, centred: a magnifier in a grey circle, "No record matches these filters" in dark text and "Try changing '
              'filters to widen your results." in grey.', 'There is no "Clear all filters" button.']],
  ["S9-R1", "S2-N2", "MSG-1"], pics=fig(2, 42))
C("D-30", S, "Design: With every technician cleared, Clear all filters is an outlined button",
  [REP, DESK] + BASE,
  OPEN2 + [TECH_CHIP, "Untick every technician in the list.", CLOSE],
  OPEN2_R + [["The Technician panel opens."], ["Every technician is unticked."],
             ['The Technician chip reads "Technician: No technicians".',
              'The empty state shows "No record matches these filters" and "Try changing filters to widen your results.", with a white '
              '"Clear all filters" button with a thin outline and dark text under it.']],
  ["S5-N5", "S9-R2", "MSG-1"], pics=fig(43))
C("D-31", S, "Design: The Deleted technician row looks like any technician row",
  [REP, DESK, techs("Aaron", "Dan"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Aaron", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Dan", "1.00"), line="Line 2"), complete("Line 2"),
   "After that work, the staff record of § Dan was deleted (Settings → Staff, Delete)."],
  OPEN2 + [TECH_CHIP],
  [["The Reports menu opens."],
   ['"Deleted technician" sits right after Unassigned, bold like every name, with a › chevron, no special colour and no icon.'],
   ['In the panel, "Deleted technician" is listed after "Unassigned" and before § Aaron, ticked like the others.']],
  ["S2-R5", "S2-R6", "S5-R8"], pics=fig(46, 47, 48))

# ---- Dark mode (boards dark-*) ---------------------------------------------------------------------------------------------------------
C("D-32", S, "Design: In dark mode the report, chips and tabs look as in the design",
  [REP, DARK] + BASE,
  OPEN2,
  [["The Reports menu opens."],
   ["The page, header, sidebar, toolbar, column headers and rows are dark navy with white text; nothing stays light.",
    "The filter chips are dark navy with white text and white icons.",
    "The Completed tab is blue with a blue underline, and Technician Production is blue in the left menu.",
    "§ Ana's +0.50 is green and § Ben's -0.50 is red; Subtotal stays bold."]],
  ["S10-R4", "S10-R5", "S3-R2"], pics=fig(49))
C("D-33", S, "Design: In dark mode the panels and the export menu are dark cards",
  [signin(PA, FULL), DARK],
  OPEN2 + [HOURS_CHIP, CLOSE, TECH_CHIP, CLOSE, MORE],
  OPEN2_R + [["A dark card with white text and a faint border opens; the selected radio is filled blue, the other a grey outline."],
             ["The panel closes."],
             ["A dark card opens; the search box has a light grey outline and the checkboxes are blue with white ticks."],
             ["The panel closes."],
             ["The export menu is a dark card with white text and a faint border, right-aligned under the three dots."]],
  ["S10-R4"], pics=fig(50, 51, 53))
C("D-34", S, "Design: In dark mode expanded lines keep blue links and a bold Subtotal",
  [REP_ALL, DARK] + LINES,
  OPEN2 + [expand("Ana")],
  OPEN2_R + [["Work order numbers and the customer name are blue; \"Not clocked\" is small grey text.",
              "Subtotal is bold white on every line; positive Labor Delta is green.",
              "The rows take the dark background; the pinned Subtotal column takes the same background as its row."]],
  ["S10-R4", "S10-R6"], pics=fig(52))

# ---- My Timesheets (boards ts-*) -------------------------------------------------------------------------------------------------------
C("D-35", S, "Design: The My Timesheets card has three bordered sections side by side",
  [me(FULL), DESK] + MY_LINE,
  [PROFILE, MTS],
  OPEN_MTS_R[:1] + [["Under the title and the Date Range chip, a white card with rounded corners and a thin grey border shows three "
                     "equal sections side by side, divided by thin vertical lines.",
                     'Each section title ("Clocked Hours", "Completed Hours", "Invoiced Hours") is large, bold and black; the row labels '
                     "are small and regular; the figures are right-aligned in grey with two decimals.",
                     'A thin line separates "Tech Time" from "Estimated Time" in the Completed and Invoiced sections.',
                     "The card has no dollars, icons or captions."]],
  ["S11-R1", "S11-R2", "S11-R9", "S11-R10", "S11-R12"], pics=fig(54, 55, 56))
C("D-36", S, "Design: The My Timesheets Totals row is bold and matches WO Hours",
  [me(FULL), DESK] + MY_LINE,
  [PROFILE, MTS, "Scroll to the bottom of the table."],
  OPEN_MTS_R + [['The Totals row is bold; its WO Hours reads 2.25, the same as "WO Hours" on the card.']],
  ["S11-R4", "S11-R5"], pics=fig(56))
C("D-37", S, "Design: In dark mode the My Timesheets card is a dark card",
  [me(FULL), "Use a desktop browser window about 1,700 px wide, in dark mode."] + MY_LINE,
  [PROFILE, MTS],
  OPEN_MTS_R[:1] + [["The card has a dark background with a light grey border and light grey dividers; the titles and labels are white.",
                     "The Date Range chip is dark navy with white text."]],
  ["S11-R2", "S10-R4"], pics=fig(57))
C("D-38", S, "Design: At phone width the card's sections stack with dividers",
  [me(FULL), "Use a phone-width browser window, 390 px wide, in light mode."] + MY_LINE,
  ["Open the menu with the three-line icon at the top left.", MTS],
  [["The menu opens."],
   ["The card spans the full width; Clocked Hours, Completed Hours and Invoiced Hours stack top to bottom with a full-width divider line "
    "between them.", "The table follows below the card and continues off the right edge."]],
  ["S11-R14"], pics=fig(58))
C("D-39", S, "Design: With Tech view the card shows one row per section",
  [me(TECHV), DESK] + MY_LINE,
  [PROFILE, MTS],
  OPEN_MTS_R[:1] + [['Clocked Hours shows "WO Hours"; Completed Hours and Invoiced Hours each show one row, "Tech Time", with no divider '
                     'under it and no "Estimated Time".', "The card is shorter than with Full View."]],
  ["S11-R8"], pics=fig(59))

# ---- Widths (checklist line 6) ---------------------------------------------------------------------------------------------------------
C("D-40", S, "Design: At 1,440 and 1,536 px the table scrolls with Subtotal in view",
  [REP, "Use a desktop browser window 1,440 px wide with the sidebar open, in light mode.", DEFAULT_COLS] + BASE,
  OPEN2 + ["Widen the window to 1,536 px."],
  OPEN2_R[:1] + [["The table scrolls sideways; Subtotal stays pinned at the right, in view.",
                  "No header wraps; every heading and value reads in full; the chips wrap under the tabs without overlapping."],
                 ["The same: the table still scrolls sideways with Subtotal in view, and nothing overlaps."]],
  ["S7-R10", "S7-R12", "S7-N1", "S5-E3", "DD-WIDTH"], pics=fig(3, 28))

# ---- Stress data (checklist line 9) ----------------------------------------------------------------------------------------------------
LONGS = ['Have a technician whose name has spaces and is about 50 characters long, for example "§ Maximiliana Christobelle '
         'Montgomery-Featherstone", and one whose name is about 40 characters with no spaces, for example "§-Bartholomewsonandersonvanderbilt": '
         "both active staff members at this location with Time Clock on.",
         'Have a customer named "§ R&D" followed by a double quote, an apostrophe, a less-than sign, a greater-than sign and the words '
         '"Fleet Services of the Northern Territories" (about 60 characters).',
         "Have work order 1 for that customer at this location with two approved lines, each Estimated time 1.00 hours and labor $100.00, "
         "one named with about 60 characters and no spaces, for example \"§-ReplaceUpperRadiatorHoseAndClampsAtTheEngineSide\".",
         "Each long-named technician clocked into one of the lines for exactly 1.00 hour today " + CLOCK_HOW + "; both lines are marked "
         "Complete today."]
C("D-41", S, "Design: Long and special names stay on one line on the report",
  [REP_ALL, DESK, DEFAULT_COLS] + LONGS,
  OPEN2 + ["Click the double chevron in the column header row.", "Point at the long customer name on a line."],
  OPEN2_R[:1] + [["Each long technician name stays on one line inside its cell, cut with three dots; no name runs over the next column or "
                  "the next row."],
                 ["The long customer name and the long WO Line with no spaces stay on one line, cut with three dots; every column is still "
                  "visible and keeps its width."],
                 ["The dark box shows the full customer name, with the ampersand, double quote, apostrophe, less-than and greater-than "
                  "signs exactly as typed."]],
  ["S6-R17", "S7-R11", "DD-STRESS"], pics=fig(17, 23))
C("D-42", S, "Design: Long names stay inside the filter panels",
  [REP, DESK] + LONGS + [labor_rate("Northern Territories heavy duty fleet rate with a long name", "150.00"),
   "Make sure one of the two lines carries that labor rate."],
  OPEN2 + [TECH_CHIP, CLOSE, LR_CHIP],
  OPEN2_R + [["Each long technician name wraps inside its own row or is cut with three dots; no name runs past the panel edge or over the "
              "next row, and every checkbox is still visible."],
             ["The panel closes."],
             ["The long labor rate name wraps inside its own row or is cut with three dots, inside the panel."]],
  ["S5-R8", "S5-R12", "DD-STRESS"], pics=fig(14, 15))
C("D-43", S, "Design: Long and special names show in full in the exports",
  [REP, DESK, DEFAULT_COLS] + LONGS,
  OPEN2 + [MORE, EXP_PDF, OPEN_FILE, MORE, EXP_CSV, OPEN_CSV],
  OPEN2_R + [["The menu opens."], ["A PDF downloads."],
             ["Every long name shows in full, wrapped inside its own cell; nothing runs over the next column or row, and every column is "
              "on the page.", "The special characters show exactly as typed."],
             ["The menu opens."], ["A CSV downloads."],
             ["Each name is in its own cell exactly as typed, special characters included, with no spaces added before or after."]],
  ["S8-R14", "S8-R17", "DD-STRESS"], pics=fig(39, 40))

# ---- Layout stays put (checklist line 10) ----------------------------------------------------------------------------------------------
C("D-44", S, "Design: Opening and closing a technician keeps every column in place",
  [REP, DESK, DEFAULT_COLS] + LINES,
  OPEN2 + [SHOT, expand("Ana"), expand("Ana")],
  OPEN2_R + [SHOT_R, ["§ Ana's lines show.", SAME], ["§ Ana's lines are hidden.", SAME]],
  ["S7-R11", "DD-LAYOUT"], pics=fig(3, 17))
C("D-45", S, "Design: Expand all and collapse all keep every column in place",
  [REP, DESK, DEFAULT_COLS] + BASE,
  OPEN2 + [SHOT, "Click the double chevron in the column header row.", "Click the double chevron in the column header row again."],
  OPEN2_R + [SHOT_R, ["Every technician is expanded.", SAME], ["Every technician is collapsed.", SAME]],
  ["S7-R11", "DD-LAYOUT"], pics=fig(3, 22))
C("D-46", S, "Design: Sorting keeps every column in place",
  [REP, DESK, DEFAULT_COLS] + BASE,
  OPEN2 + [SHOT, "Click the Subtotal column header.", "Click the Technician column header."],
  OPEN2_R + [SHOT_R, ["The rows sort by Subtotal.", SAME], ["The rows sort by Technician.", SAME]],
  ["S7-R11", "DD-LAYOUT"], pics=fig(3, 32, 33))
C("D-47", S, "Design: Changing a filter keeps every column in place",
  [REP_FULL, DESK, DEFAULT_COLS] + BASE,
  OPEN2 + [SHOT, HOURS_CHIP, 'Click "Tech time".', CLOSE],
  OPEN2_R + [SHOT_R, ["The Hours panel opens."], ['The hours column is headed "Tech Hrs".'],
             ["The panel is closed.", SAME, "The chips keep their places; only the Hours chip's width changes with its text."]],
  ["S7-R11", "S9-R7", "DD-LAYOUT"], pics=fig(3, 11, 13))

# ---- Held design versions (Rule 130): the design differs from the PRD; held until the PO rules on question 1 ----------------------
C("D-50", S, "Design: The Expanded CSV shows Not clocked in the Technician column",
  [REP, DESK, DEFAULT_COLS] + LINES,
  OPEN2 + [MORE, EXP_CSV, OPEN_CSV],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."],
             ['The "§ Line 3" line reads "Not clocked" in the Technician column, with an empty ELR cell.',
              "The other lines leave the Technician column empty under their technician's row."]],
  ["S8-R4", "S8-R16", "S6-R14"], pics=fig(40))
C("D-90", S, "Design: The menu icon is a wrench and screwdriver",
  [REP, DESK],
  OPEN2,
  [["The Reports menu opens.", "Technician Production's menu icon is a wrench and screwdriver, as most of the design's pictures draw it."],
   ["The report opens."]],
  ["S1-R1", "S1-R2", "DD-ICON"], pics=fig(2, 3), marker=PO_HOLD(1), held=True)
C("D-91", S, "Design: At 1,600 px the default columns fit with no sideways scroll",
  [REP, W1600, DEFAULT_COLS] + BASE,
  OPEN2,
  OPEN2_R[:1] + [["Every default column shows in full with no sideways scroll, as the design draws it at 1,600 px."]],
  ["S7-R12", "DD-WIDTH"], pics=fig(3), marker=PO_HOLD(2), held=True)
C("D-92", S, "Design: On Completed the number column is headed Invoice",
  [REP_ALL, DESK, DEFAULT_COLS] + LINES,
  OPEN2 + [MORE, EXP_CSV, OPEN_CSV],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."],
             ['On the screen and in the file, the number column on the Completed tab is headed "Invoice", as most of the design\'s '
              "pictures draw it."]],
  ["S6-R9a", "S7-R4", "S8-R4", "DD-NUMCOL"], pics=fig(3, 39, 40), marker=PO_HOLD(3), held=True)
C("D-93", S, "Design: The filter panels show Select all and Clear selection",
  [REP, DESK] + NINE,
  OPEN2 + [TECH_CHIP],
  OPEN2_R + [['The top row reads "Select all" with the count of selected technicians beside it in grey (9 selected, with nine technicians), and '
              '"Clear selection" sits at the bottom of the panel, as the design draws it.']],
  ["S5-R8", "S5-R12", "S5-R18", "DD-SELALL"], pics=fig(14, 15, 48), marker=PO_HOLD(4), held=True)
C("D-94", S, "Design: Labor rates starting with a bracket come before an asterisk",
  [REP, DESK, techs("Ana"), labor_rate("(2025) rate", "150.00"), labor_rate("***old rate", "120.00"), cust(),
   'Have work order 1 for "§ Customer" at this location with two approved lines, each Estimated time 1.00 hours and labor $100.00, one '
   'on "§ (2025) rate" and one on "§ ***old rate".',
   "§ Ana clocked into both lines for exactly 1.00 hour today " + CLOCK_HOW + "; both lines are marked Complete today."],
  OPEN2 + [LR_CHIP],
  OPEN2_R + [['"§ (2025) rate" is listed before "§ ***old rate", as the design orders names that start with a bracket and an asterisk.']],
  ["S5-R12", "DD-ORDER"], pics=fig(15), marker=PO_HOLD(5), held=True)
C("D-95", S, "Design: With no matching records the Technician chip has no fill",
  [REP, DESK, "Use a test location where no work order line was marked Complete this month, so the report opens with no rows."],
  OPEN2,
  OPEN2_R[:1] + [['The "Technician Production" report opens on the Completed tab and reads "No record matches these filters".',
                  "The Technician chip has no fill (white, with dark text, icon and chevron), unlike the light blue chips beside it, as the "
                  "design draws it when no record matches."]],
  ["S5-R1", "DD-CHIP"], pics=fig(2, 42, 43), marker=PO_HOLD(6), held=True)
C("D-96", S, "Design: In the Summary PDF the Subtotal column is not bold",
  [REP, DESK, DEFAULT_COLS] + BASE,
  OPEN2 + [MORE, SUM_PDF, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A PDF downloads."],
             ["The Subtotal values are in regular weight, not bold, as the design draws the Summary PDF."]],
  ["S8-R14", "DD-PDFBOLD"], pics=fig(36, 37), marker=PO_HOLD(7), held=True)
C("D-97", S, "Design: The pinned technician row shows only the name and chevron",
  [REP, DESK, techs("Ana", "Ben"), many_lines("Ana"), "§ Ben has one counted line finished this month."],
  OPEN2 + [expand("Ana"), "Scroll down through § Ana's lines."],
  OPEN2_R + [["§ Ana's lines show."],
             ["The pinned § Ana row shows only the chevron and the name, in semi-bold dark grey, with no figures in the other columns, "
              "as the design draws it."]],
  ["S6-R3", "S2-R2", "DD-PINNED"], pics=fig(18, 19, 20, 52), marker=PO_HOLD(8), held=True)

# every case above is a design case
import tp_lib as _L
for _c in _L.CASES:
    if _c["sec"] == S: _c["design"] = True
