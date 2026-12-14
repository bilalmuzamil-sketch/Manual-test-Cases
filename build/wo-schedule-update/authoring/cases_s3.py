"""Story 3 - Color column and sort (SV-13653)."""
from wsr_lib import C, fig, NOT_TESTABLE
from common import *

S = "S3"
SEARCH_ALL = 'Type "§" in Search.'
OPEN = [OPEN_WO, CLICK_ALL, LIST, SEARCH_ALL]
OPEN_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."],
          ['Only the work orders of customers whose names start with "§" are listed.']]
FOUR = ['Have a customer named "§ Customer A" with a work order colored Red (set with Change color).',
        'Have a customer named "§ Customer B" with a work order colored Blue.',
        'Have a customer named "§ Customer C" with a work order that has No color.',
        'Have a customer named "§ Customer D" with a work order colored Light Blue.']
HEADER = "Click the Color column header (the narrow first column with no header text)."

C("S3-01", S, "The List's first column is a narrow Color column with no header text",
  [WO_EDIT, WIDE, FOUR[0]],
  OPEN,
  OPEN_R[:3] + [["The first column of the List is a narrow column with no header text.",
                 'The row of "§ Customer A" shows its red stripe in that column.']],
  ["S3-R1", "S10-R9"], pics=fig(22))
C("S3-02", S, "The Color column cannot be hidden in Column Selection",
  [WO_EDIT, WIDE],
  [OPEN_WO, CLICK_ALL, LIST, "Open Column Selection on the List."],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."],
   ["The Color column cannot be turned off: it is either not listed or listed without a way to hide it."]],
  ["S3-R1"])
C("S3-03", S, "Pointing at the Color header shows Sort by color",
  [WO_EDIT, WIDE],
  [OPEN_WO, CLICK_ALL, LIST, "Point at the Color column header (the narrow first column)."],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ['A tooltip reads "Sort by color".']],
  ["S3-R2"])
C("S3-04", S, "First click on the Color header sorts by the color order",
  [WO_EDIT, WIDE, ORDER_DEFAULT] + FOUR,
  OPEN + [HEADER],
  OPEN_R + [["The rows read, top to bottom: § Customer B (Blue), § Customer A (Red), § Customer D (Light Blue), § Customer C (No color)."]],
  ["S3-R3", "S3-R5"], pics=fig(22, 23))
C("S3-05", S, "Second click reverses the color sort with No color still last",
  [WO_EDIT, WIDE, ORDER_DEFAULT] + FOUR,
  OPEN + [HEADER, HEADER, HEADER],
  OPEN_R + [["The Blue row is first."],
            ["The rows read, top to bottom: § Customer D (Light Blue), § Customer A (Red), § Customer B (Blue), § Customer C (No color)."],
            ["The order goes back to Blue, Red, Light Blue, then No color."]],
  ["S3-R4", "S3-R5"], pics=fig(24, 25))
C("S3-06", S, "Within one color the rows sort by customer, then newest start date",
  [WO_EDIT, WIDE,
   'Have a customer named "§ Alpha" with two work orders, both colored Blue: the first started earlier, the second started later.',
   'Have a customer named "§ Bravo" with one work order colored Blue.'],
  OPEN + [HEADER],
  OPEN_R + [["The rows read, top to bottom: § Alpha's later-started work order, § Alpha's earlier-started work order, then § Bravo's work order."]],
  ["S3-R6"])
C("S3-07", S, "Changing a color while sorted by color moves the row to its new group",
  [WO_EDIT, WIDE, ORDER_DEFAULT] + FOUR,
  OPEN + [HEADER, 'Click the ⋯ in the row of "§ Customer B" (last column; it shows when you point at the row).', CHANGE_COLOR, "Click Brown.", SAVE],
  OPEN_R + [["The Blue row of § Customer B is first."], ["The row's menu opens."], ['The "Change color" dialog opens.'], ["Brown carries the check."],
            ['A toast reads "Color updated."',
             "The rows now read: § Customer A (Red), § Customer B (Brown), § Customer D (Light Blue), § Customer C (No color)."]],
  ["S3-R7"])
C("S3-08", S, "Changing the color order while sorted by color re-sorts the List",
  [signin(WOV, WOE, SCV, SCE), WIDE, ORDER_DEFAULT] + FOUR,
  OPEN + [HEADER, 'Click the ⋯ in the row of "§ Customer C" (last column; it shows when you point at the row).', CHANGE_COLOR,
          "Drag Light Blue by its handle to the top of the list.", "Click Cancel."],
  OPEN_R + [["The Blue row of § Customer B is first."], ["The row's menu opens."], ['The "Change color" dialog opens.'], ["Light Blue moves to the top."],
            ["The dialog closes.",
             "The List re-sorts: § Customer D (Light Blue), § Customer B (Blue), § Customer A (Red), § Customer C (No color)."]],
  ["S3-R8", "S2-R11"])
C("S3-09", S, "The List does not open sorted by color",
  [WO_EDIT, WIDE] + FOUR[:2],
  OPEN,
  OPEN_R[:3] + [["The Color column header shows no sort indicator.", "The rows are not grouped by color.",
                 "Another column header carries the List's sort indicator, as the List opens by default."]],
  ["S3-R9"])
C("S3-10", S, "The List has no color filter",
  [WO_EDIT, WIDE],
  [OPEN_WO, CLICK_ALL, LIST, "Open the List's filters."],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ["No filter for color is offered."]],
  ["S3-N1", "OOS-NOFILTER"])

NOT_TESTABLE["S3-E1"] = ("needs the location's color order to fail to load while the List itself loads; a manual tester has no way to make "
                         "only that read fail. For the developers' or the automation owner's check.")
