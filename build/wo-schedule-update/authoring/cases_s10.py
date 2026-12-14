"""Story 10 - Release day (SV-13660). Every before-and-after case follows Rule 141 (the same location, the same user, the same app time-zone
setting and browser time zone on both sides, the before screenshot opened side by side with the after screen, both screenshots kept) and
Rule 149 (both sides on staging: before the feature is deployed to staging, and after it is deployed there)."""
from wsr_lib import C, fig, PRE_REL
from common import *

S = "S10"
def before(what):
    return (f"On staging, before this feature is deployed to staging: at the test location, signed in as this same user, write down the app's time-zone "
            f"setting and your browser's time zone, then {what} Save the screenshot.")
SAME = ("On staging, after this feature is deployed to staging, sign in at the same location as the same user, with the same app time-zone "
        "setting and the same browser time zone written down before.")
SAME_R = ["You are signed in at the same location as the same user, with both time zones the same as before."]
SIDE = "Open the before screenshot side by side with the screen."
SHOT = "Take a screenshot of the screen and keep both screenshots together."
SHOT_R = ["Both screenshots are saved for the record."]

C("S10-01", S, "Existing shifts keep their saved color once the feature is on staging",
  [ALL, WIDE, techs("A"), cust(), wo(lead="A", lines=1),
   "On staging, before this feature is deployed there, have five shifts for § Tech A on this work order next month, each at 12:00 noon, colored Blue, Teal, Amber, Violet and Grey (the names the color list uses before this feature).",
   before("open the Schedule in Week view on the week that holds those five shifts and take a screenshot.")],
  [SAME, SCHED, "Click Week in the Schedule toolbar.", "Go to the week that holds the five shifts.", SIDE, SHOT],
  [SAME_R, ["The Schedule opens."], ["Week view shows."], ["The five shifts show."],
   ["Each shift still has the same color it had before: Blue is still blue, Teal is the green one, Amber the yellow one, Violet the purple one, Grey the gray one.",
    "No shift became No color and none took another color."], SHOT_R],
  ["S10-R1", "S10-N1"], marker=PRE_REL)
C("S10-02", S, "Seven existing colors draw a step deeper once the feature is on staging",
  [ALL, WIDE, LIGHT, techs("A"), cust(), wo(lead="A", lines=1),
   "On staging, before this feature is deployed there, have seven shifts for § Tech A on this work order next month, each at 12:00 noon, colored Blue, Teal, Amber, Violet, Pink, Grey and Cyan.",
   before("open the Schedule in Week view on that week and take a screenshot.")],
  [SAME, SCHED, "Click Week in the Schedule toolbar.", "Go to the week that holds the seven shifts.", SIDE, SHOT],
  [SAME_R, ["The Schedule opens."], ["Week view shows."], ["The seven shifts show."],
   ["Blue, Green (was Teal), Yellow (was Amber), Purple (was Violet), Pink, Gray (was Grey) and Light Blue (was Cyan) each draw a step deeper than in the before screenshot, matching the attached picture."],
   SHOT_R],
  ["S10-R2"], marker=PRE_REL, pics=fig(39))
C("S10-03", S, "Colors the shop never renamed show their new default names",
  [ALL, WIDE, techs("A"), cust(), wo(lead="A", lines=1), "On staging, before this feature is deployed there, have a shift for § Tech A on this work order next month at 12:00 noon.",
   "Make sure nobody at this location has ever renamed a color.",
   before("open that shift, open its color list and take a screenshot of the names.")],
  [SAME, SCHED, "Go to the shift's week.", "Click the shift to open it.", "Open the shift's color list.", SIDE, SHOT],
  [SAME_R, ["The Schedule opens."], ["The shift shows."], ["The shift card opens."],
   ["The list reads Green where it read Teal, Yellow where it read Amber, Purple where it read Violet, Light Blue where it read Cyan, and Gray where it read Grey.",
    "Blue and Pink keep their names."], ["The names differ from the before screenshot only as above."], SHOT_R],
  ["S10-R3"], marker=PRE_REL)
C("S10-04", S, "A color renamed before the feature reached staging keeps its name",
  [ALL, WIDE, techs("A"), cust(), wo(lead="A", lines=1), "On staging, before this feature is deployed there, have a shift for § Tech A on this work order next month at 12:00 noon.",
   'On staging, before this feature is deployed there, rename Teal to "§ Ready" in the Schedule\'s color names.',
   before("open that shift, open its color list and take a screenshot of the names.")],
  [SAME, SCHED, "Go to the shift's week.", "Click the shift to open it.", "Open the shift's color list.", SIDE, SHOT],
  [SAME_R, ["The Schedule opens."], ["The shift shows."], ["The shift card opens."],
   ['The color that was Teal still reads "§ Ready", not Green.'], ["The name matches the before screenshot."], SHOT_R],
  ["S10-R4"], marker=PRE_REL)
C("S10-05", S, "Red, Orange and Brown are new colors that can be picked and renamed",
  [signin(WOV, WOE, SCV, SCE), WIDE, LIGHT, cust(), wo()],
  [OPEN_WO, CLICK_ALL, LIST, SEARCH, ROW_MENU, CHANGE_COLOR, "Click Brown.", SAVE, ROW_MENU, CHANGE_COLOR, "Click the pencil on the Orange row.",
   "Select the text in the name field.", 'Type "§ Sublet".', "Press Enter."],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ['Only the work order of "§ Customer" is listed.'],
   ["The row's menu opens."], ["Red, Orange and Brown are in the list."], ["Brown carries the check."],
   ['A toast reads "Color updated."', "The row shows a brown stripe (design value #664732) and a light brown tint (#f2e8e0)."], ["The row's menu opens."],
   ['The "Change color" dialog opens.'], ['The name field opens, filled with "Orange".'], ["The text is selected."], ['The field reads "§ Sublet".'],
   ['The Orange row reads "§ Sublet".']],
  ["S10-R5", "CC-BROWN", "CC-ORANGE"])
C("S10-06", S, "Work orders start with No color even when their shifts were colored",
  [ALL, WIDE, techs("A"), cust(), wo(lead="A", lines=1),
   "On staging, before this feature is deployed there, have a shift for § Tech A on this work order next month at 12:00 noon, colored Violet.",
   before("open Work Orders, find this work order on the List and take a screenshot of its row.")],
  [SAME, OPEN_WO, CLICK_ALL, LIST, SEARCH, SIDE, SHOT],
  [SAME_R, ["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."],
   ["The row has no stripe and no tint: the work order has No color, although its shift is Purple."],
   ["Apart from the new Color column and ⋯, the row matches the before screenshot."], SHOT_R],
  ["S10-R7", "KD-NOBACKFILL", "S10-N1"], marker=PRE_REL)
C("S10-07", S, "AccountingHub's Cash flow bars and Bank Match panel read clearly",
  [signin("AccountingHub access") .replace("has AccountingHub access", "can open AccountingHub"), WIDE, LIGHT,
   "Use the staging environment with an AccountingHub company that holds real bank and revenue data."],
  ["Switch to AccountingHub with the module menu.", 'Open the "Revenue, profit & cash" chart.', "Open Bank Match."],
  [["AccountingHub opens."],
   ["The Cash flow bars (design value #0796bc) are a clearly different color from Revenue (#257cff), Gross profit (#16b364) and Net income (#f79009)."],
   ["The text on Bank Match's gray panel (#e9edf3) is easy to read."]],
  ["S10-R12", "AH-2"])
C("S10-08", S, "The module menu tiles and AccountingHub's chip and selected item draw deeper",
  [ALL, WIDE, LIGHT,
   before("open the module menu and take a screenshot, then in AccountingHub take a screenshot of the Explore AccountingHub page and of a record showing the \"Won't sync to ShopView\" chip.")],
  [SAME, "Open the module menu at the top of the screen.", "Switch to AccountingHub.", "Open the Explore AccountingHub page.",
   "Open a record that shows the sync status chip.", SIDE, SHOT],
  [SAME_R, ["The ShopHub and AccountingHub icon tiles draw a step deeper than in the before screenshot, matching the attached picture."],
   ["AccountingHub opens.", "The module menu's tiles are the same deeper color here too."],
   ["The selected item in the side menu draws a step deeper than before, matching the attached picture."],
   ["The sync status chip's gray background draws a step deeper, matching the attached picture."],
   ["Each change matches its attached after picture and nothing else on these screens changed."], SHOT_R],
  ["AH-2"], marker=PRE_REL, pics=fig(93, 94, 95, 96, 97, 98))
