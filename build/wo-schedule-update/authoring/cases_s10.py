"""Story 10 - Release day (SV-13660). The before-and-after cases run on staging (Rule 151, amended 14 Dec 2026; QA lead "5. OK", 15 Dec 2026):
the "before" pictures were taken on staging on 14 Dec 2026, before this feature was deployed there, with the records named below
(build/wo-schedule-update/staging-before-2026-12-14/BEFORE-STATE.md). The tester signs in as the same user, at the same location, with the
same browser time zone, after the feature is deployed to staging, and compares the screen with the attached picture (Rule 141, Rule 149)."""
from wsr_lib import C, fig, PRE_REL
from common import *

S = "S10"
STG = "build/wo-schedule-update/staging-before-2026-12-14/attach/"
LETH, DVI, HD = "Staging Lethbridge - 4310", "DVI Test", "Staging Heavy Duty - 9919"
PERMS = "its role has Work orders → View, Work orders → Create & Edit, Schedule → View, Schedule → Create & Edit and Settings → App Settings"
def admin(loc):
    return (f'Sign in as the DEV MODE "Admin" user (Admin Shopview, the user the attached before picture was taken with; {PERMS}) on staging '
            f"(app.staging.shopview.com), after this feature is deployed to staging, at {loc} (profile menu → Change Location).")
def tz(loc):
    return {LETH: f"Set your computer's time zone to Mountain Time (America/Edmonton), the time zone of {LETH}.",
            DVI: f"Set your computer's time zone to Fiji (Pacific/Fiji), the time zone of {DVI}.",
            HD: f"Set your computer's time zone to Mountain Time (America/Edmonton), the time zone of {HD}."}[loc]
def recs(n, wo, loc):
    return (f'Have technician "WSR-S10-{n} Tech A", customer "WSR-S10-{n} Customer" and work order {wo} for that customer at {loc}, created on staging '
            f'on 14 Dec 2026: Approved, one approved line "WSR-S10-{n} Line 1", led by WSR-S10-{n} Tech A.')
def pic(name, what, loc, tzname, user="the DEV MODE Admin user (Admin Shopview)"):
    return (f'The attached picture "{name}" shows {what} on staging on 14 Dec 2026, before this feature was deployed there: {loc}, signed in as '
            f"{user}, light mode, browser time zone {tzname}.")
SIDE = "Open the attached before picture side by side with the screen."
SHOT = "Take a screenshot of the screen."
SHOT_R = ["The screenshot is saved for the record."]

C("S10-01", S, "Existing shifts keep their saved color once the feature is on staging",
  [admin(LETH), WIDE, LIGHT, tz(LETH), recs(1, "S3-43753", LETH),
   "WSR-S10-1 Tech A has five shifts on that work order, each 12:00 PM to 1:00 PM, colored before this feature reached staging: Monday January 11, 2027 Blue, Tuesday January 12 Teal, Wednesday January 13 Amber, Thursday January 14 Violet and Friday January 15 Grey.",
   pic("before-schedule-week-jan-11-17.png", "the Schedule in Week view, January 11 – 17, 2027, with the WSR-S10-1 Tech A row and its five shifts", LETH, "America/Edmonton")],
  [SCHED, "Click Week in the Schedule toolbar.", "Go to the week of January 11 – 17, 2027.", SIDE, SHOT],
  [["The Schedule opens."], ["Week view shows."], ["The five shifts of WSR-S10-1 Tech A show."],
   ["Each shift still has the same color it had in the before picture: Blue is still blue, Teal is the green one, Amber the yellow one, Violet the purple one, Grey the gray one.",
    "No shift became No color and none took another color."], SHOT_R],
  ["S10-R1", "S10-N1"], pics=[STG + "before-schedule-week-jan-11-17.png"])
C("S10-02", S, "Seven existing colors draw a step deeper once the feature is on staging",
  [admin(LETH), WIDE, LIGHT, tz(LETH), recs(2, "S3-43754", LETH),
   "WSR-S10-2 Tech A has seven shifts on that work order, each 12:00 PM to 1:00 PM, colored before this feature reached staging: Monday January 18, 2027 Blue, Tuesday January 19 Teal, Wednesday January 20 Amber, Thursday January 21 Violet, Friday January 22 Pink, Saturday January 23 Grey and Sunday January 24 Cyan.",
   pic("before-schedule-week-jan-18-24.png", "the Schedule in Week view, January 18 – 24, 2027, with the WSR-S10-2 Tech A row and its seven shifts", LETH, "America/Edmonton")],
  [SCHED, "Click Week in the Schedule toolbar.", "Go to the week of January 18 – 24, 2027.", SIDE, SHOT],
  [["The Schedule opens."], ["Week view shows."], ["The seven shifts of WSR-S10-2 Tech A show."],
   ["Blue, Green (was Teal), Yellow (was Amber), Purple (was Violet), Pink, Gray (was Grey) and Light Blue (was Cyan) each draw a step deeper than in the before picture, matching the attached design picture."],
   SHOT_R],
  ["S10-R2"], pics=[STG + "before-schedule-week-jan-18-24.png"] + fig(39))
C("S10-03", S, "Colors the shop never renamed show their new default names",
  [admin(LETH), WIDE, LIGHT, tz(LETH), recs(3, "S3-43755", LETH),
   "WSR-S10-3 Tech A has one shift on that work order on Tuesday January 12, 2027, 12:00 PM to 1:00 PM, in the default color.",
   f"Make sure no color is renamed at {LETH}: in the before picture every color in the list shows its plain name.",
   pic("before-color-list-lethbridge.png", "the WSR-S10-3 Tech A shift opened with its color list open: Blue, Teal, Violet, Pink, Cyan, Amber, Grey", LETH, "America/Edmonton")],
  [SCHED, "Go to the week of January 11 – 17, 2027.", "Click the WSR-S10-3 Tech A shift on Tuesday January 12 to open it.", "Open the shift's color list.", SIDE, SHOT],
  [["The Schedule opens."], ["The shift shows."], ["The shift card opens."],
   ["The list reads Green where it read Teal, Yellow where it read Amber, Purple where it read Violet, Light Blue where it read Cyan, and Gray where it read Grey.",
    "Blue and Pink keep their names."], ["The names differ from the before picture only as above."], SHOT_R],
  ["S10-R3"], pics=[STG + "before-color-list-lethbridge.png"])
C("S10-04", S, "A color renamed before the feature reached staging keeps its name",
  [admin(DVI), WIDE, LIGHT, tz(DVI), recs(4, "S1-43757", DVI),
   "WSR-S10-4 Tech A has one shift on that work order on Tuesday January 12, 2027, 12:00 PM to 1:00 PM Fiji time, in the default color.",
   f'Teal was renamed to "WSR-S10-4 Ready" in the Schedule\'s color names at {DVI} on 14 Dec 2026, before this feature reached staging.',
   pic("before-color-list-dvi-test.png", 'the WSR-S10-4 Tech A shift opened with its color list open: Blue, WSR-S10-4 Ready, Violet, Pink, Cyan, Amber, Grey', DVI, "Pacific/Fiji")],
  [SCHED, "Go to the week of January 11 – 17, 2027.", "Click the WSR-S10-4 Tech A shift on Tuesday January 12 to open it.", "Open the shift's color list.", SIDE, SHOT],
  [["The Schedule opens."], ["The shift shows."], ["The shift card opens."],
   ['The color that was Teal still reads "WSR-S10-4 Ready", not Green.'], ["The name matches the before picture."], SHOT_R],
  ["S10-R4"], pics=[STG + "before-color-list-dvi-test.png"])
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
  [admin(LETH), WIDE, LIGHT, tz(LETH), recs(6, "S3-43756", LETH),
   "WSR-S10-6 Tech A has one shift on that work order on Wednesday January 13, 2027, 12:00 PM to 1:00 PM, colored Violet before this feature reached staging.",
   pic("before-work-orders-list-row.png", 'Work Orders, All tab, List, searched "WSR-S10-6 Customer": one row, S3-43756, Approved', LETH, "America/Edmonton")],
  [OPEN_WO, CLICK_ALL, LIST, 'Type "WSR-S10-6 Customer" in Search.', SIDE, SHOT],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ["Only S3-43756 is listed."],
   ["The row has no stripe and no tint: the work order has No color, although its shift is Purple.",
    "Apart from the new Color column and ⋯, the row matches the before picture."], SHOT_R],
  ["S10-R7", "KD-NOBACKFILL", "S10-N1"], pics=[STG + "before-work-orders-list-row.png"])
C("S10-07", S, "AccountingHub's Cash flow bars and Bank Match panel read clearly",
  [signin("AccountingHub access") .replace("has AccountingHub access", "can open AccountingHub"), WIDE, LIGHT,
   "Use the staging environment with an AccountingHub company that holds real bank and revenue data."],
  ["Switch to AccountingHub with the module menu.", 'Open the "Revenue, profit & cash" chart.', "Open Bank Match."],
  [["AccountingHub opens."],
   ["The Cash flow bars (design value #0796bc) are a clearly different color from Revenue (#257cff), Gross profit (#16b364) and Net income (#f79009)."],
   ["The text on Bank Match's gray panel (#e9edf3) is easy to read."]],
  ["S10-R12", "AH-2"])
C("S10-08", S, "The module menu tiles, AccountingHub's selected item and chip draw deeper",
  [admin(LETH), LIGHT, tz(LETH),
   pic("before-module-menu-shophub.png", "the module menu opened from ShopHub", LETH, "America/Edmonton"),
   pic("before-module-menu-accountinghub.png", "the module menu opened from AccountingHub", "AccountingHub (its header shows no location)", "America/Edmonton"),
   pic("before-accountinghub-dashboard.png", 'the AccountingHub Dashboard with "Dashboard" selected in the side menu', "AccountingHub", "America/Edmonton"),
   pic("before-new-bill-chip.png", '"New bill" in AccountingHub, not saved, with the "Won\'t sync to ShopView" chip beside its title', "AccountingHub", "America/Edmonton")],
  ["Open the module menu at the top of the screen.", "Click AccountingHub.", "Open the module menu at the top of the screen.", "Press Escape.",
   "Click Dashboard in the side menu.", "Click Bills in the side menu.", "Click New bill.", SIDE, SHOT],
  [["The ShopHub and AccountingHub icon tiles draw a step deeper than in the before picture of the module menu opened from ShopHub, matching the design picture of the deeper tiles."],
   ["AccountingHub opens."], ["The tiles are the same deeper color here too, a step deeper than in the before picture of the module menu opened from AccountingHub."],
   ["The module menu closes."],
   ["The selected item (Dashboard) in the side menu draws a step deeper than in the before picture, matching the design picture of the deeper selected item."],
   ["The Bills list opens."],
   ["The \"Won't sync to ShopView\" chip's gray background draws a step deeper than in the before picture, matching the design picture of the deeper chip."],
   ["Nothing else on these screens differs from the before pictures."], SHOT_R],
  ["AH-2"], pics=[STG + p for p in ("before-module-menu-shophub.png", "before-module-menu-accountinghub.png",
                  "before-accountinghub-dashboard.png", "before-new-bill-chip.png")] + fig(93, 94, 95, 96, 97, 98))
C("S10-09", S, "The Explore AccountingHub page's selected item draws deeper",
  [f'Sign in as the DEV MODE "Tech" user (Tech ShopView, the user the attached before picture was taken with) on staging (app.staging.shopview.com), after this feature is deployed to staging, at {HD}.',
   LIGHT, tz(HD),
   pic("before-explore-accountinghub-tech-user.png", "the Explore AccountingHub page", "AccountingHub (its header shows no location; the user's location is " + HD + ")", "America/Edmonton", user="the DEV MODE Tech user (Tech ShopView)")],
  ["Open the module menu at the top of the screen.", "Click AccountingHub.", SIDE, SHOT],
  [["The module menu opens."], ["The Explore AccountingHub page opens."],
   ["The selected item in the side menu draws a step deeper than in the before picture, matching the design picture of the deeper selected item.",
    "Nothing else on the page differs from the before picture."], SHOT_R],
  ["AH-2"], pics=[STG + "before-explore-accountinghub-tech-user.png"] + fig(95, 96))
