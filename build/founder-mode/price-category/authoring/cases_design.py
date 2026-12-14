"""Design — how it looks (Rule 126). Board "Fixed rules - before and after" and "The three rules that bite" of the Pricing design
(claude.ai artifact UMNdojKWhYhRyJrjdgZa4P), and board 10.12 of the Tiered Pricing design (the page around the tab)."""
from pc_lib import C, PIC, PO_HOLD
from common import *

S = "DESIGN"
FR = [PIC["fixed-rules-board"]]
REAL = ["0067766", "020-901", "10GW", "109Y/CB-3840", "10953464", "11133EA", "111165"]   # the design's real part numbers
PRD_ORDER = ["10GW", "020-901", "109Y/CB-3840", "11133EA", "0067766", "111165", "10953464"]   # numbers compared as numbers (S3-R6)
DESIGN_ORDER = REAL


def real_rules():
    return rules([(f"§-{p}", "§ Cat", f"{i + 1}.15") for i, p in enumerate(REAL)])


C("D-01", S, "Design: Fixed Rules opens with a blue up arrow on Part number",
  [SIGN, DESK] + rules([("§-A", "§ Cat", "5.15"), ("§-B", "§ Cat", "6.15")]),
  OPEN + ["Move the mouse pointer off the table, onto an empty part of the page."],
  OPEN_R[:2] + [OPEN_R[2] + ["Compare the tab with the attached design picture (the After board)."]] + [
      ["The Part number header shows a small blue up arrow just after its name, like the design. Category and Fixed price show none.",
       "The three headers are bold and darker than the row text, left to right Part number, Category, Fixed price.",
       "The open Fixed Rules tab label is blue. The search box and the blue Add fixed rule button sit above the table at the right."]],
  ["DD-01", "S3-R11", "S3-R12"], pics=FR, design=True)

C("D-02", S, "Design: the design's real part numbers sort with numbers compared as numbers",
  [SIGN_OWN, DESK] + real_rules(),
  OPEN + [hdr("Part number")],
  OPEN_R[:2] + [OPEN_R[2] + ["The rows are in this order: " + ", ".join(f'"§-{p}"' for p in PRD_ORDER)
                             + " (each number inside a part number counts as a whole number: 10, 20, 109, 11133, 67766, 111165, "
                               "10953464).", "The Part number header shows an up arrow."]] + [
      ["The order turns round: " + ", ".join(f'"§-{p}"' for p in reversed(PRD_ORDER)) + ", with a down arrow on Part number."]],
  ["DD-02", "S3-R6", "CMP-NUM"], pics=FR + [PIC["behaviour-board"]], design=True)

C("D-03", S, "Design: the design's real part numbers sort in the design's order",
  [SIGN_OWN, DESK] + real_rules(),
  OPEN,
  OPEN_R[:2] + [OPEN_R[2] + ["The rows are in the order the design's After board draws: " + ", ".join(f'"§-{p}"' for p in DESIGN_ORDER)
                             + ".", "The Part number header shows an up arrow."]],
  ["DD-02", "S3-R6"], marker=PO_HOLD(5), held=True, pics=FR + [PIC["behaviour-board"]], design=True)

C("D-04", S, "Design: long part numbers and category names stay inside their columns",
  [SIGN, "Use a desktop browser window about 1,440 px wide."]
  + rules([("§-" + "X" * 40, "§ A very long category name with several words in it for wrapping", "12.15"),
           ("§-Ø/ß&#'%+=@!", "§ Ünïcødé & spécial (chars) ‘quotes’", "13.15")]),
  OPEN + ["Scroll the list until both rows show."],
  OPEN_R[:2] + [OPEN_R[2]] + [
      ["Each long part number and category name stays inside its own column (it wraps or is cut short with an ellipsis); no text "
       "runs over the next column.", "The special characters show exactly as typed.",
       "The Fixed price column keeps its place and both prices show in full."]],
  ["DD-04"], pics=FR, design=True)

C("D-05", S, "Design: the headers stay put when the sort or the search changes",
  [SIGN, "Use a desktop browser window about 1,440 px wide.",
   "Compare in the same sitting: the same location, the same user, the same window size, and the app and browser time zones left as "
   "they are. Take a screenshot of both sides of each comparison (after step 3, and after each later step) to compare the header "
   "positions."]
  + rules([("§-A", "§ Cat", "5.15"), ("§-B", "§ Cat", "6.15")]),
  OPEN + [hdr("Fixed price"), "Type PC-D-5- in the search box.", "Clear the search box."],
  OPEN_R[:2] + [OPEN_R[2] + ["Note where each of the three headers starts on screen."]] + [
      ["The rows reorder. Each header starts at the same place as before: nothing moves sideways."],
      ["The list narrows to the two rules. The headers and columns stay where they were."],
      ["Every rule shows again. The headers and columns stay where they were."]],
  ["DD-05", "S3-R10"], pics=FR, design=True)

C("D-06", S, "Design: Fixed Rules shows the columns drawn on the Tiered Pricing board",
  [SIGN_FIN, DESK, "Use a build that has Tiered Pricing (the Pricing page has a Tiers tab)."] + rules([("§-A", "§ Cat", "12.50")]),
  OPEN,
  OPEN_R[:2] + [OPEN_R[2] + ["Compare the tab with the attached Tiered Pricing picture.",
                             "The table has four columns: Part Number, Description, Category and Fixed Price, with the prices "
                             "lined up on the right and an information icon beside the Fixed Price header.",
                             "Part numbers show in bold."]],
  ["DD-03"], marker=PO_HOLD(6), held=True, pics=[PIC["tiered-pricing-fixed-rules-tab"]], design=True)

C("D-07", S, "Design: part numbers show in a fixed-width font",
  [SIGN, DESK] + rules([("§-111165", "§ Cat", "7.81"), ("§-10GW", "§ Cat", "1.40")]),
  OPEN,
  OPEN_R[:2] + [OPEN_R[2] + ["The part numbers show in a fixed-width (typewriter-style) font, slightly smaller than the category and "
                             "price text, as on the attached design picture."]],
  ["DD-04"], marker=PO_HOLD(6), held=True, pics=FR, design=True)
