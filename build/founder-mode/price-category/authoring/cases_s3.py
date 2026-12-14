"""Story 3 - Fixed Rules, sortable columns (SV-10136). S3-01..S3-13 keep the existing TMS cases (cid given); S3-14 on are new (14 Dec 2026).

Record names carry the case's own prefix ("§" becomes e.g. PC-S3-4), so a case's rows sit next to each other in Part number and Category
order even at a location with other fixed rules. Cases that need an exact whole list (Fixed price order, counts, empty list, every rule
loaded) use their own location with no other fixed rules."""
from pc_lib import C, PIC, PO_HOLD, HOLD
from common import *

S = "S3"
FR = [PIC["fixed-rules-board"]]
BH = [PIC["behaviour-board"]]
CAT_ZA = [hdr("Category"), hdr("Category")]
ABC = [("§-A", "§ Alpha", "30.15"), ("§-B", "§ Bravo", "70.15"), ("§-C", "§ Charlie", "50.15")]


def cat_za_r(first="Charlie", mid="Bravo", last="Alpha", pre=""):
    return [["The list is in Category order, A to Z: " + f'the "§ {last}" row, then "§ {mid}", then "§ {first}". '
             "The Category header shows an up arrow."],
            ["The list is in Category order, Z to A: " + f'the "§ {first}" row, then "§ {mid}", then "§ {last}" (next to each other). '
             "The Category header shows a down arrow and the Part number header shows none."]]


KEPT_ZA = ('The list is still in Category order, Z to A: the "§ Charlie" row, then "§ Bravo", then "§ Alpha". '
           "The Category header still shows a down arrow.")
FRESH_AZ = ("The list is back in Part number order, A to Z, with an up arrow on the Part number header and no arrow on Category "
            "or Fixed price.")

# ---- the header click cycle -----------------------------------------------------------------------------------------------------
C("S3-01", S, "Category header sorts A to Z, then Z to A, then A to Z again",
  [SIGN, DESK] + rules([("§-X", "§ Charlie", "5.15"), ("§-Y", "§ Alpha", "6.15"), ("§-Z", "§ Bravo", "7.15")]),
  OPEN + [hdr("Category")] * 4,
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The rows are in Category order, A to Z: "§-Y" (§ Alpha), then "§-Z" (§ Bravo), then "§-X" (§ Charlie), next to each other.',
       "The Category header shows an up arrow. The Part number header no longer shows an arrow."],
      ['The order turns round, Z to A: "§-X" (§ Charlie), then "§-Z", then "§-Y".', "The Category header shows a down arrow."],
      ['The order is A to Z again, the same as after the first click: "§-Y", "§-Z", "§-X".', "The arrow points up again.",
       "The list does not go back to its Part number opening order."],
      ['The order turns round again, Z to A: "§-X", "§-Z", "§-Y", with a down arrow.']],
  ["S3-R2", "S3-R4", "S3-R5", "S3-R5a", "S3-R10", "S3-R11", "ARROW-DIR", "ARROW-TOGGLE", "KD-TOGGLE"], pics=FR, cid=154742)

C("S3-02", S, "Part number sort ignores capitals and puts numbers in counting order",
  [SIGN, DESK] + rules([("§-BRK-100", "§ Cat", "3.15"), ("§-brk-10", "§ Cat", "4.15"), ("§-BRK-9", "§ Cat", "5.15"),
                        ("§-Axle", "§ Cat", "6.15")]),
  OPEN + [hdr("Part number")],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED,
                'The four rows are next to each other in this order: "§-Axle", "§-BRK-9", "§-brk-10", "§-BRK-100" '
                "(9 before 10 before 100, and small and capital letters treated the same)."]] + [
      ['The order turns round: "§-BRK-100", "§-brk-10", "§-BRK-9", "§-Axle".', "The Part number header shows a down arrow."]],
  ["S3-R1", "S3-R6", "S3-R12", "S3-R5", "CMP-CASE", "CMP-NUM", "KD-NUMERIC"], pics=FR + BH, cid=154743)

C("S3-03", S, "Category sort ignores capitals and puts numbers in counting order",
  [SIGN, DESK] + rules([("§-P1", "§ bay 10", "3.15"), ("§-P2", "§ Bay 9", "4.15"), ("§-P3", "§ BAY 100", "5.15"),
                        ("§-P4", "§ axle", "6.15")]),
  OPEN + [hdr("Category")],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The four rows are next to each other in Category order: "§ axle", "§ Bay 9", "§ bay 10", "§ BAY 100" '
       "(9 before 10 before 100, and small and capital letters treated the same).", "The Category header shows an up arrow."]],
  ["S3-R2", "S3-R4", "S3-R7", "CMP-CASE", "CMP-NUM"], pics=FR, cid=154744)

C("S3-04", S, "Fixed price sorts by value: highest first, then lowest first",
  [SIGN_OWN, DESK] + rules([("§-A", "§ Cat", "9.15"), ("§-B", "§ Cat", "950.25"), ("§-C", "§ Cat", "99.99"),
                            ("§-D", "§ Cat", "250.55")]),
  OPEN + [hdr("Fixed price"), hdr("Fixed price")],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The rows are in price order, highest first: "§-B" $950.25, "§-D" $250.55, "§-C" $99.99, "§-A" $9.15.',
       "The Fixed price header shows a down arrow. The Part number header no longer shows an arrow.",
       "The order follows the amounts, not the printed text ($99.99 is not placed above $950.25)."],
      ['The order turns round, lowest first: "§-A" $9.15, "§-C" $99.99, "§-D" $250.55, "§-B" $950.25.',
       "The Fixed price header shows an up arrow."]],
  ["S3-R3", "S3-R4", "S3-R5", "S3-R8", "S3-R9", "KD-HIGHEST"], pics=FR, cid=154745)

C("S3-05", S, "Fixed Rules opens in Part number order A to Z with an up arrow",
  [SIGN, DESK, LEFT] + rules([("§-B", "§ Cat", "8.15"), ("§-A", "§ Cat", "9.15")]),
  OPEN + ["Move the mouse pointer off the table, onto an empty part of the page."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED, 'The "§-A" row is just above the "§-B" row.']] + [
      ["Only the Part number header shows an arrow (pointing up). The Category and Fixed price headers show no arrow."]],
  ["S3-R12", "S3-R11", "S3-R1", "ARROW-DIR"], pics=FR, cid=154746)

C("S3-06", S, "Every fixed rule loads and the sort covers the whole list",
  [SIGN_OWN, DESK,
   'Have a category named "§ Cat".',
   'Have 40 inventory parts at this location in category "§ Cat", numbered "§-01" to "§-40".',
   'Have a fixed rule at this location for each of the 40 parts: "§-40" at $555.55 and every other part at $10.15 (make them with '
   "Add fixed rule on the Fixed Rules tab; Save & add next keeps the dialog open for the next one)."],
  OPEN + [hdr("Fixed price"), "Scroll to the bottom of the list."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The first row is "§-40" at $555.55, although it was the last row in Part number order.',
       "The Fixed price header shows a down arrow."],
      ["The list ends after 40 rows. No loading indicator shows while you scroll: every rule was there when the tab opened."]],
  ["S3-R13", "S3-R14", "FO-LOADALL", "KD-FR-LOADALL"], cid=154747)

C("S3-07", S, "The Fixed Rules tab label has one space before the count",
  [SIGN_OWN, DESK] + rules([("§-A", "§ Cat", "5.15"), ("§-B", "§ Cat", "6.15"), ("§-C", "§ Cat", "7.15")])
  + ['Have one more inventory part at this location, "§-D" in category "§ Cat", with no fixed rule.'],
  OPEN + ["Click Add fixed rule.", 'Pick "§ Cat" in Category.', 'Pick "§-D" in Part.', "Type 8.15 in Fixed price.", "Click Save & close."],
  OPEN_R[:2] + [OPEN_R[2] + ["The tab label reads Fixed rules, one space, then the number of rules in brackets: (3). Capital letters "
                             "in the label are fine."]] + [
      ['The "New Fixed Rule" dialog opens.'], ['"§ Cat" shows in Category.'], ['"§-D" shows in Part.'], ["8.15 shows in Fixed price."],
      ["The dialog closes and the list shows four rules.", "The tab label now ends with one space and (4)."]],
  ["S3-R15", "S3-R16", "S3-R17", "TAB-LABELS", "TAB-CAPS"], marker=PO_HOLD(2), held=True, pics=FR + [PIC["tiered-pricing-fixed-rules-tab"]],
  cid=154748)

# ---- search ------------------------------------------------------------------------------------------------------------------------
C("S3-08", S, "Fixed Rules search filters the list and keeps the current sort",
  [SIGN, DESK] + rules([("§-A", "§ Cat", "30.15"), ("§-B", "§ Cat", "70.15"), ("§-C", "§ Cat", "50.15")]),
  OPEN + [hdr("Fixed price"), "Type PC-S3-8- in the search box.", "Clear the search box."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ["The list is in price order, highest first, with a down arrow on the Fixed price header."],
      ['Only the three "§" rules show, highest price first: "§-B" $70.15, "§-C" $50.15, "§-A" $30.15.',
       "The Fixed price header still shows a down arrow."],
      ["Every fixed rule of the location shows again, still in price order, highest first, with the down arrow on Fixed price."]],
  ["S3-R18", "OOS-SEARCH"], cid=154749)

C("S3-14", S, "Fixed Rules search matches a category or a price, ignoring capitals",
  [SIGN, DESK] + rules([("§-A", "§ Wipers", "16.73"), ("§-B", "§ Bulbs", "42.37")]),
  OPEN + ["Type pc-s3-14 wipers in the search box.", "Clear the search box.", "Type 42.37 in the search box."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The "§-A" rule shows (its category "§ Wipers" matches, small letters or not). The "§-B" rule does not show.'],
      ["Every fixed rule of the location shows again."],
      ['The "§-B" rule shows, because its price reads $42.37 on screen. Any other row that shows also has 42.37 in its part number, '
       'category or price. The "§-A" rule does not show.']],
  ["S3-R18"])

# ---- the sort belongs to the user until they leave -------------------------------------------------------------------------------
C("S3-12", S, "Fixed Rules keeps its sort after a rule is added",
  [SIGN_OWN, DESK] + rules([("§-A", "§ Cat", "30.15"), ("§-B", "§ Cat", "70.15"), ("§-C", "§ Cat", "50.15")])
  + ['Have one more inventory part at this location, "§-D" in category "§ Cat", with no fixed rule.'],
  OPEN + [hdr("Fixed price"), "Click Add fixed rule.", 'Pick "§ Cat" in Category.', 'Pick "§-D" in Part.', "Type 60.15 in Fixed price.",
          "Click Save & close."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The order is "§-B" $70.15, "§-C" $50.15, "§-A" $30.15, with a down arrow on Fixed price.'],
      ['The "New Fixed Rule" dialog opens.'], ['"§ Cat" shows in Category.'], ['"§-D" shows in Part.'], ["60.15 shows in Fixed price."],
      ["The dialog closes and the list reloads.",
       'The list is still in price order, highest first: "§-B" $70.15, "§-D" $60.15, "§-C" $50.15, "§-A" $30.15.',
       "The Fixed price header still shows a down arrow."]],
  ["S3-R12a", "KD-USERSORT", "T-RELOAD"], cid=573696)

C("S3-17", S, "Fixed Rules keeps its sort after a rule is edited",
  [SIGN_OWN, DESK] + rules([("§-A", "§ Cat", "30.15"), ("§-B", "§ Cat", "70.15"), ("§-C", "§ Cat", "50.15")]),
  OPEN + [hdr("Fixed price"), 'Click the "§-A" row.', "Change Fixed price to 90.15.", "Click Save & close."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The order is "§-B" $70.15, "§-C" $50.15, "§-A" $30.15, with a down arrow on Fixed price.'],
      ['The "Edit Fixed Rule" dialog opens for "§-A" with Fixed price 30.15.'], ["90.15 shows in Fixed price."],
      ["The dialog closes and the list reloads.",
       'The list is still in price order, highest first: "§-A" $90.15, "§-B" $70.15, "§-C" $50.15.',
       "The Fixed price header still shows a down arrow."]],
  ["S3-R12a", "KD-USERSORT", "T-RELOAD"])

C("S3-18", S, "Fixed Rules keeps its sort after a rule is deleted",
  [SIGN, DESK] + rules(ABC),
  OPEN + CAT_ZA + ['Click the "§-B" row.', "Click Delete.", "Click Delete in the confirmation."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + cat_za_r() + [
      ['The "Edit Fixed Rule" dialog opens for "§-B".'],
      ['A confirmation asks "Are you sure you want to delete this fixed rule?"'],
      ['The dialog closes and the list reloads without "§-B".',
       'The list is still in Category order, Z to A: the "§ Charlie" row just above the "§ Alpha" row. '
       "The Category header still shows a down arrow."]],
  ["S3-R12a", "KD-USERSORT", "T-RELOAD"])

C("S3-19", S, "Saving a fixed rule with nothing changed keeps the sort and the price",
  [SIGN, DESK] + rules(ABC),
  OPEN + CAT_ZA + ['Click the "§-B" row.', "Click Save & close without changing anything."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + cat_za_r() + [
      ['The "Edit Fixed Rule" dialog opens for "§-B" with Fixed price 70.15.'],
      ["The dialog closes.", KEPT_ZA, 'The "§-B" row still shows $70.15.']],
  ["S3-R12a", "KD-USERSORT"])

C("S3-13", S, "Fixed Rules goes back to Part number A to Z after you leave and come back",
  [SIGN, DESK] + rules(ABC),
  OPEN + CAT_ZA + ["Click Categories in the Parts group of the Settings menu.", "Click Pricing in the Parts group of the Settings menu.",
                   "Click the Fixed Rules tab."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + cat_za_r() + [
      ["The Categories page opens."], ["The Pricing page opens."], [FRESH_AZ]],
  ["S3-R12a", "T-FRESH", "KD-TOGGLE"], cid=573697)

C("S3-15", S, "Refreshing the browser resets the sort and keeps the search term",
  [SIGN, DESK] + rules(ABC),
  OPEN + CAT_ZA + ["Type PC-S3-15- in the search box.", "Refresh the browser page.", "Click the Fixed Rules tab if it is not already open."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + cat_za_r() + [
      ['Only the three "§" rules show, still in Category order, Z to A.'], ["The Pricing page reloads."],
      ['The search box still holds PC-S3-15- and only the three "§" rules show.',
       'They are in Part number order, A to Z: "§-A", "§-B", "§-C", with an up arrow on the Part number header and no arrow on '
       "Category."]],
  ["S3-R12a", "T-FRESH"])

C("S3-16", S, "Going Back to Pricing resets the sort and keeps the search term",
  [SIGN, DESK] + rules(ABC),
  OPEN + CAT_ZA + ["Type PC-S3-16- in the search box.", "Click Categories in the Parts group of the Settings menu.",
                   "Click the browser's Back button.", "Click the Fixed Rules tab if it is not already open."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + cat_za_r() + [
      ['Only the three "§" rules show, still in Category order, Z to A.'], ["The Categories page opens."], ["The Pricing page opens again."],
      ['The search box still holds PC-S3-16- and only the three "§" rules show.',
       'They are in Part number order, A to Z: "§-A", "§-B", "§-C", with an up arrow on the Part number header and no arrow on '
       "Category."]],
  ["S3-R12a", "T-FRESH"])

C("S3-20", S, "Switching to the Matrices tab and back keeps the Fixed Rules sort",
  [SIGN_FIN, DESK] + rules(ABC),
  OPEN + CAT_ZA + ['Click the matrices tab ("Matrices", or "Pricing matrices" on a build without Tiered Pricing).',
                   "Click the Fixed Rules tab."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + cat_za_r() + [
      ["The matrices list shows."], [KEPT_ZA]],
  ["S3-R12c", "T-TABSWITCH"])

C("S3-21", S, "Switching to the Tiers tab and back keeps the Fixed Rules sort",
  [SIGN_FIN, DESK, "Use a build that has Tiered Pricing (the Pricing page has a Tiers tab)."] + rules(ABC),
  OPEN + CAT_ZA + ["Click the Tiers tab.", "Click the Fixed Rules tab."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + cat_za_r() + [
      ["The Tiers list shows."], [KEPT_ZA]],
  ["S3-R12c", "T-TABSWITCH"], marker=PO_HOLD(3), held=True)

C("S3-23", S, "The Matrices and Fixed Rules tabs share one search term",
  [SIGN_FIN, DESK] + rules(ABC),
  OPEN + ["Type PC-S3-23- in the search box.", 'Click the matrices tab ("Matrices", or "Pricing matrices" on a build without Tiered Pricing).',
          "Clear the search box.", "Click the Fixed Rules tab."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['Only the three "§" rules show.'],
      ["The matrices list shows. Its search box holds PC-S3-23- and the list is filtered by it."],
      ["The search box is empty and every matrix shows."],
      ["The Fixed Rules search box is empty too, and every fixed rule of the location shows."]],
  ["S3-R18"], marker=PO_HOLD(4), held=True)

C("S3-22", S, "Switching location keeps the Fixed Rules sort",
  [signin(SP, where="at two locations: the test location and a second location"), DESK,
   'Have categories named "§ Alpha" and "§ Bravo".',
   'Have inventory parts at the test location: "§-A1" (category "§ Alpha") and "§-A2" (category "§ Bravo"), each with a fixed rule '
   "at $5.15 (Add fixed rule on the Fixed Rules tab).",
   'Have inventory parts at the second location: "§-B1" (category "§ Alpha") and "§-B2" (category "§ Bravo"), each with a fixed rule '
   "at $6.15."],
  OPEN + CAT_ZA + ["Switch to the second location with the location picker in the top bar."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The list is in Category order, A to Z: "§-A1" (§ Alpha) just above "§-A2" (§ Bravo), with an up arrow on Category.'],
      ['The order turns round: "§-A2" just above "§-A1", with a down arrow on Category.'],
      ["The list now shows the second location's fixed rules.",
       'It is still in Category order, Z to A: "§-B2" (§ Bravo) just above "§-B1" (§ Alpha), with the down arrow on Category.']],
  ["S3-R12a"])

C("S3-26", S, "Clicking Part number while another column is sorted sorts A to Z",
  [SIGN_OWN, DESK] + rules([("§-A", "§ Cat", "10.15"), ("§-B", "§ Cat", "90.15"), ("§-C", "§ Cat", "50.15")]),
  OPEN + [hdr("Fixed price"), hdr("Part number")],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ['The order is "§-B" $90.15, "§-C" $50.15, "§-A" $10.15, with a down arrow on Fixed price only.'],
      ['The order is "§-A", "§-B", "§-C" (A to Z), with an up arrow on Part number.', "Fixed price no longer shows an arrow."]],
  ["S3-R4", "S3-R10", "S3-R11"])

C("S3-27", S, "Pointing at an unsorted header shows a faint arrow as a hint",
  [SIGN, DESK] + rules([("§-A", "§ Cat", "5.15")]),
  OPEN + ["Point the mouse at the Category column header without clicking.", "Move the mouse pointer off the table headers."],
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED]] + [
      ["A faint arrow shows on the Category header as a hint.", "The list order does not change."],
      ["The faint arrow on Category disappears. Only the Part number header shows an arrow."]],
  ["ARROW-REST"])

# ---- states ------------------------------------------------------------------------------------------------------------------------
C("S3-09", S, "Fixed Rules shows a loading indicator and cannot be used until loaded",
  [signin(SP, where="at a location that already has several thousand fixed rules (the largest shop has 8,994)"),
   "Use a desktop browser window about 1,600 px wide on a normal office connection.",
   "This needs a location that already holds thousands of fixed rules: the inventory import cannot set fixed prices, so they cannot "
   "be made quickly by hand."],
  ["Open Settings.", "Click Pricing in the Parts group of the Settings menu.", "Click the Fixed Rules tab.",
   "While the loading indicator shows, click the Category column header.", "While the loading indicator still shows, click the search box.",
   "Wait until the loading indicator disappears.", hdr("Fixed price"), "Scroll to the bottom of the list."],
  OPEN_R[:2] + [["A loading indicator shows on the Fixed Rules tab while the rules load."],
                ["Nothing happens: the header does not respond and no arrow moves."],
                ["Nothing happens: the search box does not take the cursor."],
                ["The whole list shows at once, in Part number order, A to Z, with an up arrow on the Part number header."],
                ["The highest-priced rule of the location is the first row, with a down arrow on Fixed price."],
                ["No loading indicator shows while you scroll: every rule was loaded when the tab opened."]],
  ["S3-R19", "S3-R13", "S3-R14", "AS-SIZE", "AS-QA"], marker=HOLD("needs a location with thousands of fixed rules, which cannot be made "
                                                                   "by hand"), cid=154750)

C("S3-10", S, "An empty Fixed Rules list still shows three sortable headers",
  [signin(SP, where='at a location named "§ Location" that has no fixed rules'), DESK],
  OPEN + [hdr("Category"), hdr("Fixed price")],
  OPEN_R[:2] + [["The Fixed Rules tab opens with no rows and the table's usual empty state.",
                 "The three headers Part number, Category and Fixed price still show."]] + [
      ["The Category header shows an up arrow. The empty state stays."],
      ["The Fixed price header shows a down arrow. The empty state stays."]],
  ["S3-N1"], cid=154751)

C("S3-11", S, "Every fixed rule shows its category in both Category sort directions",
  [SIGN_OWN, DESK] + rules([("§-A", "§ Alpha", "5.15"), ("§-B", "§ Bravo", "6.15"), ("§-C", "§ Charlie", "7.15")]),
  OPEN + CAT_ZA,
  OPEN_R[:2] + [OPEN_R[2] + [OPENS_SORTED, "The tab lists the three rules, each with its category."]] + [
      ['The three rules show in Category order, A to Z, with "§ Alpha" first and "§ Charlie" last. No row has an empty Category.'],
      ['The three rules show in Category order, Z to A, with "§ Charlie" first and "§ Alpha" last. No row has an empty Category.']],
  ["S3-R12b", "T-FIXEDRULE"], cid=573695)

C("S3-24", S, "Without 'Settings - Parts' the Pricing page cannot be opened",
  ["Sign in as a user whose role does not have 'Settings - Parts' (on Roles & Permissions the Parts setting is off), at the test location.",
   DESK, "Have a second user whose role has 'Settings - Parts', at the test location (the control)."],
  ["Open Settings.", "Look in the Parts group of the Settings menu for Pricing.", "Sign out.", "Sign in as the second user.",
   "Open Settings.", "Click Pricing in the Parts group of the Settings menu."],
  [["The Settings page opens."],
   ["Pricing cannot be opened: it is not offered in the menu, or opening it shows that access is restricted. No fixed rules show."],
   ["The sign-in page shows."], ["The second user is signed in."], ["The Settings page opens."],
   ["The Pricing page opens for this user (the control: the page itself works)."]],
  ["S3-N2"])

C("S3-25", S, "Fixed Rules sorts the same for a user without 'See Financial Data'",
  [signin(SP, lacks=FIN), DESK, "Use a build that has Tiered Pricing (the Pricing page has a Tiers tab for users with See Financial Data)."]
  + rules(ABC),
  ["Open Settings.", "Click Pricing in the Parts group of the Settings menu.", hdr("Category")],
  [["The Settings page opens."],
   ["The Pricing page opens on the Fixed Rules tab, the only tab it shows.", OPENS_SORTED],
   ['The list is in Category order, A to Z: "§-A", "§-B", "§-C", with an up arrow on Category.']],
  ["S3-R12", "S3-R4"])

C("S3-28", S, "Fixed prices show two decimals and a comma for thousands",
  [SIGN, DESK] + rules([("§-A", "§ Cat", "1,234.50"), ("§-B", "§ Cat", "4.50")]),
  OPEN,
  OPEN_R[:2] + [OPEN_R[2] + ['The "§-A" row shows its price as $1,234.50 and the "§-B" row as $4.50 (two decimals, a comma for thousands).']],
  ["SV-10387"], ticket="SV-10387")
