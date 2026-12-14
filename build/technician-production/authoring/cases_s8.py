"""Story 8 - Exports (SV-13761)."""
from tp_lib import C, fig, HOLD
from common import *

S = "S8"
TWO_LOC = signin(PA, FULL, where="at two locations, § Location-A and § Location-B")
SUM_PDF, EXP_PDF = 'Click "Download Summary (PDF)".', 'Click "Download Expanded View (PDF)".'
SUM_CSV, EXP_CSV = 'Click "Download Summary (CSV)".', 'Click "Download Expanded View (CSV)".'
OPEN_FILE = "Open the downloaded file."
TWO = [techs("Ana", "Ben"), cust(),
       wo(est="2.00", labor="200.00", parts="50.00"), clocked(("Ana", "1.50")), complete(),
       wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ben", "1.50"), line="Line 2"), complete("Line 2")]

C("S8-01", S, "The three-dot menu offers four downloads",
  [REP, DESK],
  OPEN2 + [MORE],
  OPEN2_R + [['The menu offers "Download Summary (PDF)", "Download Expanded View (PDF)", "Download Summary (CSV)" and '
              '"Download Expanded View (CSV)".']],
  ["S8-R1"], pics=fig(35))
C("S8-02", S, "The Summary PDF holds technician rows and Totals with the screen's figures",
  [REP, DESK] + TWO,
  OPEN2 + [MORE, SUM_PDF, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ['A toast shows "Success" with "Data exported successfully." and a PDF downloads.'],
             ['The PDF is titled "Technician Production Report" and is landscape.',
              "It holds the § Ana row, the § Ben row and Totals with the same figures as the screen, and no line rows.",
              "It has no Date, Work Order, Customer, WO Line, Location or Billed Labor Rate column."]],
  ["S8-R2", "S8-R3", "S8-R5", "S8-R8", "S8-R14", "S8-R19", "MSG-2"], pics=fig(36, 37))
C("S8-03", S, "The Expanded PDF holds every line under its technician",
  [REP, DESK] + TWO,
  OPEN2 + [MORE, EXP_PDF, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A PDF downloads."],
             ['"§ Line 1" is under § Ana and "§ Line 2" under § Ben, with the same figures as the screen when expanded.',
              'The number column is headed "Work Order" and shows each work order\'s location-prefixed number.']],
  ["S8-R2", "S8-R4"], pics=fig(39, 40))
C("S8-04", S, "The Expanded CSV on Invoiced shows the Invoice column",
  [REP, DESK] + TWO + [invoiced("1"), invoiced("2")],
  OPEN2 + [INV_TAB, MORE, EXP_CSV, OPEN_FILE],
  OPEN2_R + [["The Invoiced tab shows."], ["The menu opens."], ["A CSV downloads."],
             ['The number column is headed "Invoice" and shows each line\'s location-prefixed invoice number.',
              'The money columns are headed "Labor Invoiced" and "Parts Invoiced".']],
  ["S8-R4", "S8-R3"], pics=fig(38))
C("S8-05", S, "An export follows the screen's filters, sort and shown columns",
  [signin(PA, FULL), DESK] + TWO,
  OPEN2 + [HOURS_CHIP, 'Click "Tech time".', COLSEL, "Turn off Labor Delta.", CLOSE, "Click the Subtotal column header.", MORE, SUM_CSV,
           OPEN_FILE],
  OPEN2_R + [["The Hours panel opens."], ['The hours column reads "Tech Hrs".'], ["The Column Selection list opens."],
             ["Labor Delta disappears."], ["The list closes."], ["The table sorts by Subtotal, § Ana first."], ["The menu opens."],
             ["A CSV downloads."],
             ['The CSV has a "Tech Hrs" column and no Labor Delta column, with the rest in the screen\'s order.',
              "§ Ana's row comes before § Ben's, as on screen.", 'Its header lines include "Hours: Tech time".']],
  ["S8-R3", "S8-R4", "S8-R9"])
C("S8-06", S, "Location is in the export only when it covers two or more locations",
  [TWO_LOC, DESK] + TWO,
  OPEN2 + [MORE, EXP_CSV, OPEN_FILE, LOC_CHIP, 'Click "All locations".', CLOSE, MORE, EXP_CSV, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."], ["It has no Location column."], ["The Location panel opens."],
             ["Both locations are selected."], ["The Location column shows."], ["The menu opens."], ["A second CSV downloads."],
             ["It has a Location column."]],
  ["S8-R6"], pics=fig(41))
C("S8-07", S, "Unassigned is the first row in an export, then Deleted technician",
  [REP, DESK, techs("Ana", "Dan"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), '"§ Line 2" is assigned to nobody and nobody clocked it.',
   complete("Line 2"),
   wo(num="3", line="Line 3", est="1.00", labor="100.00", parts=""), clocked(("Dan", "1.00"), line="Line 3"), complete("Line 3"),
   "After that work, the staff record of § Dan was deleted (Settings → Staff, Delete)."],
  OPEN2 + [MORE, SUM_PDF, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A PDF downloads."],
             ['The rows read "Unassigned", then "Deleted technician", then § Ana, labelled as on screen.']],
  ["S8-R7"], pics=fig(47, 48))
C("S8-08", S, "Export header lines name the range, tab, hours, lines and locations",
  [REP, DESK, MIDDAY] + TWO,
  OPEN2 + [MORE, SUM_PDF, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A PDF downloads."],
             ['The header lines read, in order: "Date Range:" with this month\'s first and last day (in January 2026 it would read '
              '"Date Range: Jan 1, 2026 - Jan 31, 2026"), "Tab: Completed", "Hours: Estimated time", "Lines: All lines", then the '
              "Locations line naming this location."]],
  ["S8-R9", "S8-R12"], pics=fig(36))
C("S8-09", S, "A narrowed Technician filter adds a Technicians line",
  [REP, DESK] + TWO,
  OPEN2 + NARROW("Ben") + [MORE, SUM_CSV, OPEN_FILE],
  OPEN2_R + only_r("Ben") + [["The menu opens."], ["A CSV downloads."],
                             ['After the Lines line the header has a "Technicians:" line naming § Ben only.']],
  ["S8-R10", "S8-R13"])
C("S8-10", S, "A narrowed Labor Rate filter adds a Labor Rates line",
  [REP, DESK, techs("Ana"), cust(), labor_rate("Rate-B", "100.00"), labor_rate("Rate-A", "150.00"), labor_rate("Rate-C", "90.00"),
   wo(est="1.00", labor="100.00", parts="", extra="on labor rate § Rate-B"), clocked(("Ana", "1.00")), complete()],
  OPEN2 + [LR_CHIP, "Clear § Rate-C.", CLOSE, MORE, SUM_PDF, OPEN_FILE],
  OPEN2_R + [["The Labor Rate panel opens."], ["§ Rate-C is not selected."], ["The panel closes."], ["The menu opens."],
             ["A PDF downloads."],
             ['A "Labor Rates:" line lists "No labor rate" first, then § Rate-A and § Rate-B, and does not name § Rate-C.']],
  ["S8-R11"])
C("S8-11", S, "The Locations line names the covered locations",
  [TWO_LOC, DESK] + TWO,
  OPEN2 + [LOC_CHIP, 'Click "All locations".', CLOSE, MORE, SUM_CSV, OPEN_FILE],
  OPEN2_R + [["The Location panel opens."], ["Both locations are selected."], ["The panel closes."], ["The menu opens."],
             ["A CSV downloads."],
             ['The last header line reads "Locations: All locations".']],
  ["S8-R12"])
C("S8-12", S, "The CSV repeats the PDF's header lines word for word",
  [REP, DESK] + TWO,
  OPEN2 + [MORE, SUM_PDF, MORE, SUM_CSV, "Open both downloaded files."],
  OPEN2_R + [["The menu opens."], ["A PDF downloads."], ["The menu opens."], ["A CSV downloads."],
             ["The header lines above the CSV's table read word for word as the PDF's."]],
  ["S8-R13"])
C("S8-13", S, "The PDF shows bold rows, coloured Labor Delta and ELR per hour",
  [REP, DESK] + TWO,
  OPEN2 + [MORE, EXP_PDF, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A PDF downloads."],
             ["Technician rows and the Subtotal column are bold.", "§ Ana's Labor Delta +0.50 is green and § Ben's -0.50 is red.",
              "ELR reads like $133.33/hr."]],
  ["S8-R14"], pics=fig(37, 40))
C("S8-14", S, "The CSV holds plain numbers with signed Labor Delta",
  [REP, DESK, techs("Ana", "Ben", "Cal"), cust(),
   wo(est="2.00", labor="1500.00", parts="50.00"), clocked(("Ana", "1.50")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ben", "1.50"), line="Line 2"), complete("Line 2"),
   wo(num="3", line="Line 3", est="1.00", labor="100.00", parts=""), clocked(("Cal", "1.00"), line="Line 3"), complete("Line 3")],
  OPEN2 + [MORE, SUM_CSV, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."],
             ['§ Ana\'s Labor Earned reads 1500.00 with no "$" and no thousands separator; ELR reads 1000.00 with no "/hr".',
              "Labor Delta reads +0.50 for § Ana, -0.50 for § Ben and 0.00 for § Cal."]],
  ["S8-R15"], pics=fig(38))
C("S8-15", S, "In the CSV a figure with no value is an empty cell",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), assigned("Ana"), complete()],
  OPEN2 + [MORE, EXP_CSV, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."], ['"§ Line 1"\'s ELR cell is empty (the screen shows a dash).']],
  ["S8-R16"], pics=fig(38))
C("S8-16", S, "Exports trim spaces around text values",
  [REP, DESK, techs("Ana"), 'Have a customer named "  § Spaced Customer  " (with two spaces before and after the name).',
   wo(est="1.00", labor="100.00", parts="", customer="Spaced Customer"), clocked(("Ana", "1.00")), complete()],
  OPEN2 + [MORE, EXP_CSV, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."],
             ["The Customer cell reads the name with no spaces before or after it, as the screen shows it."]],
  ["S8-R17"])
C("S8-17", S, "File names carry the preset or the custom dates",
  [REP, DESK] + TWO,
  OPEN2 + [MORE, SUM_PDF, DATE_CHIP, 'Click "Custom".', "Pick the first day of this month as the start date.",
           "Pick today as the end date.", MORE, EXP_CSV],
  OPEN2_R + [["The menu opens."], ["The file is named technician-production-summary-this_month.pdf."], ["The Date panel opens."],
             ["The calendar for a custom range shows."], ["The start date is set."], ["The range is applied."], ["The menu opens."],
             ["The file is named technician-production-expanded- followed by the start and end dates and .csv (for example, for "
              "February 2026, technician-production-expanded-2026-02-01_2026-02-28.csv)."]],
  ["S8-R18"])
C("S8-18", S, "The success toast fades after 5 seconds",
  [REP, DESK] + TWO,
  OPEN2 + [MORE, SUM_CSV],
  OPEN2_R + [["The menu opens."], ['A toast shows "Success" with "Data exported successfully." and fades after about 5 seconds.']],
  ["S8-R19", "MSG-2"])
C("S8-19", S, "A running export shows a spinner and cannot be clicked again",
  [REP, DESK, "Use a location with about a year of work, so an export takes a few seconds."],
  OPEN2 + [DATE_CHIP, 'Click "Last year".', MORE, EXP_CSV, "Click the same menu item again while it runs."],
  OPEN2_R + [["The Date panel opens."], ["The report shows last year."], ["The menu opens."],
             ["The menu item shows a spinner while the file is made."], ["Nothing happens: only one file downloads."]],
  ["S8-R20"])
C("S8-20", S, "An export with no rows makes no file and warns",
  [REP, DESK, "Make sure nothing was finished or invoiced at this location next month (pick a month with no work)."],
  OPEN2 + [DATE_CHIP, 'Click "Custom".', "Pick the first day of next month as the start date.", "Pick the last day of next month as the end date.",
           MORE, SUM_CSV],
  OPEN2_R + [["The Date panel opens."], ["The calendar for a custom range shows."], ["The start date is set."],
             ['The table shows "No record matches these filters".'], ["The menu opens."],
             ['No file downloads. A warning toast shows "Empty export" with "Export didn\'t yield any results" and fades after about '
              "5 seconds."]],
  ["S8-N1", "MSG-3"], pics=fig(42))
C("S8-21", S, "A PDF over 1,000 rows is refused",
  [REP, DESK, "Use a location with about a year of work (well over 1,000 technician and line rows when expanded)."],
  OPEN2 + [DATE_CHIP, 'Click "Last year".', MORE, EXP_PDF],
  OPEN2_R + [["The Date panel opens."], ["The report shows last year."], ["The menu opens."],
             ["No file downloads. A red toast shows \"This report is too large for PDF. Export it as CSV, or narrow the filters, then "
              "try again.\" and fades after about 5 seconds."]],
  ["S8-N2", "MSG-4"], pics=fig(41))
C("S8-22", S, "A CSV over 50,000 rows is refused",
  [REP, DESK, "Use a location and date range whose expanded report has over 50,000 rows."],
  OPEN2 + [MORE, EXP_CSV],
  OPEN2_R + [["The menu opens."],
             ['No file downloads. The message "This report is too large to export. Narrow the date range or filters, then try again." '
              "shows."]],
  ["S8-N3", "MSG-5"], marker=HOLD("needs over 50,000 rows of seeded work, which no test location holds yet"))
C("S8-23", S, "The Expanded CSV starts with Unassigned, then Deleted technician",
  [REP, DESK, techs("Ana", "Dan"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), '"§ Line 2" is assigned to nobody and nobody clocked it.',
   complete("Line 2"),
   wo(num="3", line="Line 3", est="1.00", labor="100.00", parts=""), clocked(("Dan", "1.00"), line="Line 3"), complete("Line 3"),
   "After that work, the staff record of § Dan was deleted (Settings → Staff, Delete)."],
  OPEN2 + [MORE, EXP_CSV, OPEN_FILE],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."],
             ['Below the header lines, the first technician row reads "Unassigned", followed by "§ Line 2".',
              'The next technician row reads "Deleted technician", followed by "§ Line 3", then § Ana\'s row and "§ Line 1".']],
  ["S8-R7", "S8-R2"], pics=fig(40))
