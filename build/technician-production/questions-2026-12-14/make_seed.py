"""Seed for the Technician Production (Sales By Technician) PO question page (claude.ai question page, QA lead's choice 14 Dec 2026).
Production pictures (Rule 146) are kept OUT of this public repo: they live in the session scratchpad and are published to the page only."""
import json, os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H)
PROD = sys.argv[1] if len(sys.argv) > 1 else None   # folder holding the production crops (scratchpad)
F = json.load(open(f"{P}/sources/design-figures-2026-12-14.json"))
def pic(entry, name):
    x = F[entry - 1]; shutil.copy(f"{P}/sources/design-7XW1BTKe/blobs/{x['blob']}.png", f"{H}/img/{name}.png")
    return {"src": f"img/{name}.png", "board": f"Design: {x['page']} · {x['title']}"}
def prod(file, label):
    return {"src": f"prod/{file}", "board": f"Production today (app.shopview.com, seen 14 Dec 2026): {label}"}
A = "Technician Production (Sales By Technician)"
PRD = "PRD \"Technician Production Report\" (Confluence, last changed 13 Dec 2026)"
OTHER = ("c", "Something else (please say).", False, "")
Q = [
 dict(story="Story 1 (Find the report)", title="Which icon does Technician Production use in the Reports menu?",
  stem="The PRD and the design give the report different menu icons. Which one is right?",
  options=[("a", "The PRD's \"work_history\" icon (a briefcase with a clock), used by no other report.", True,
            "two of the design's own pictures already draw it, and production already uses the wrench-and-screwdriver icon for Internal Work Orders, so the design's other pictures would not give a menu icon \"used by no other report\"."),
           ("b", "The wrench-and-screwdriver icon the design draws.", False, ""), OTHER],
  context="PRD S1-R2: \"Its menu icon is the \"work_history\" icon (a briefcase with a clock), used by no other report.\" The design does not agree with itself: two of its pictures (Find the report · Reports menu, and Columns and sorting · Customer column grows first) draw the PRD's briefcase with a clock, while every other picture, and the Reports menu picture's own caption (\"its own handyman icon (a wrench and screwdriver)\"), show a wrench and screwdriver. The design does not show Internal Work Orders, so production is shown for that one point: on production today (14 Dec 2026) the Reports menu already uses the wrench-and-screwdriver icon beside Internal Work Orders. Our test follows the PRD; a test for the design's version waits for your answer.",
  where=f"{PRD} S1-R2; design page Find the report, Reports menu", pics=[(2, "q01-menu-icon"), (3, "q01-menu-icon-wrench"), ("p-menu.png", "Reports menu, Performance group")], held=["D-90"]),
 dict(story="Story 7 (Columns)", title="At what window width does the table start to scroll sideways?",
  stem="With the default columns, does the table fit at 1,600 px, or does it need about 1,640 px?",
  options=[("a", "About 1,640 px, as the PRD says; below that the table scrolls sideways with Subtotal pinned.", True,
            "the PRD gives the number and the rule for narrower windows; the design picture is a single drawing at one width."),
           ("b", "1,600 px with no sideways scroll, as the design draws it; the PRD's number changes.", False, ""), OTHER],
  context="PRD S7-R12: \"With the sidebar open and one location selected, the default columns need a window about 1,640px wide; on a narrower window the table scrolls sideways, with Subtotal pinned at the right.\" The design draws the default view at 1,600 px with every default column showing and no sideways scroll. Our test follows the PRD; a test for the design's version waits for your answer.",
  where=f"{PRD} S7-R12; design page Overview, default view", pics=[(4, "q02-default-width")], held=["D-91"]),
 dict(story="Stories 6, 7 and 8", title="On the Completed tab, is the number column \"Work Order\" or \"Invoice\"?",
  stem="On the Completed tab, what is the number column called, on screen and in the Expanded exports?",
  options=[("a", "\"Work Order\", showing the work order number, as the PRD says (\"Invoice\" only on the Invoiced tab).", True,
            "the PRD says it three times (S6-R9a, S7-R4, S8-R4), and one of the design's own pictures (Find the report · Reports menu) already heads the column \"Work Order\"."),
           ("b", "\"Invoice\", as most of the design's pictures draw it.", False, ""), OTHER],
  context="PRD S7-R4: \"\"Work Order\" on Completed and \"Invoice\" on Invoiced for the number column.\" S6-R9a: \"On Completed, Work Order shows the work order number with its location prefix\". S8-R4: Expanded's number column is \"Work Order\" on Completed. Most design pictures of the Completed tab head that column \"Invoice\"; one (Find the report · Reports menu) heads it \"Work Order\". Our test follows the PRD; a test for the design's version waits for your answer.",
  where=f"{PRD} S6-R9a, S7-R4, S8-R4; design page Find the report and Exports", pics=[(3, "q03-completed-number-column")], held=["D-92"]),
 dict(story="Story 5 (Filters)", title="Filter panels: \"All technicians\" or \"Select all\"?",
  stem="What does the top row of the Technician, Labor Rate and Location panels read, and is there a \"Clear selection\" link?",
  options=[("a", "\"All technicians\", \"All labor rates\" and \"All locations\", as the PRD says, with no count and no \"Clear selection\" link.", True,
            "the PRD names these rows three times (S5-R8, S5-R12, S5-R18)."),
           ("b", "\"Select all\" with a grey count (for example \"9 selected\") and a \"Clear selection\" link at the bottom, as the design draws it.", False, ""), OTHER],
  context="PRD S5-R8: \"All are selected by default; \"All technicians\" selects them all.\" S5-R12 and S5-R18 say the same with \"All labor rates\" and \"All locations\". The design's panels read \"Select all\" with a selected count and a \"Clear selection\" link. Our test follows the PRD; a test for the design's version waits for your answer.",
  where=f"{PRD} S5-R8, S5-R12, S5-R18; design page Filters, Technician panel", pics=[(15, "q04-technician-panel")], held=["D-93"]),
 dict(story="Story 5 (Filters) and the sorting standard", title="How do names that start with a bracket or an asterisk sort?",
  stem="In the Labor Rate panel, where do names starting with punctuation, such as \"(2025) rate\" and \"***old rate\", go?",
  options=[("a", "As the design draws them: a name starting with a bracket before one starting with an asterisk (character order).", True,
            "the reports' sorting standard only says capitals and accents are ignored; the design is the only source that shows punctuation, so we suggest following it."),
           ("b", "Punctuation is ignored, so the names sort by their first letter or digit.", False, ""), OTHER],
  context="PRD section 4: \"Sorting follows the reports' default sorting standard (the A/R and A/P reports' name order: capitals and accents ignored; dates by the day shown).\" S5-R12 lists the labor rates \"A to Z\". Neither says where a name that starts with a bracket or an asterisk goes. The design's Labor Rate panel lists a name starting with \"(\" before one starting with \"*\". A test for the design's order waits for your answer.",
  where=f"{PRD} section 4 and S5-R12; design page Filters, Labor Rate panel", pics=[(16, "q05-labor-rate-panel")], held=["D-94"]),
 dict(story="Story 5 (Filters)", title="Is the Technician chip white or light blue?",
  stem="In some design pictures the Technician chip has no fill while the chips beside it are light blue. Is that intended?",
  options=[("a", "No: every chip on this report looks the same (light blue), whether or not any record matches.", True,
            "the PRD sets only the chips' order and leaves the shared filter chips unchanged, and the design's pictures with data draw the Technician chip light blue; the no-fill chip appears only in the three pictures where no record matches, with no reason given."),
           ("b", "Yes: when no record matches, the Technician chip has no fill (white, with dark text), as those three design pictures draw it.", False, ""), OTHER],
  context="PRD S5-R1 sets the chips' order only: \"Date, Hours, Lines, Technician, Labor Rate, Location.\" Section 2 leaves changes to the shared filter chips out of scope. The design does not agree with itself: in its three pictures where no record matches (Find the report · Opens on the Completed tab, and the two Edge and permission states · No results pictures) the Technician chip has no fill, with dark text, while the chips beside it are light blue; in its pictures with data (for example Report at a glance · Default view) the Technician chip is light blue like the others. A test for the design's version waits for your answer.",
  where=f"{PRD} S5-R1 and section 2; design pages Find the report, Report at a glance, and Edge and permission states", pics=[(3, "q06-chip-no-results"), (4, "q06-chip-row")], held=["D-95"]),
 dict(story="Story 8 (Exports)", title="Is Subtotal bold in the Summary PDF?",
  stem="In the Summary PDF, is the Subtotal column bold?",
  options=[("a", "Yes, bold, as the PRD says (\"the pinned column bold\").", True,
            "the PRD names it; the design's Summary PDF picture draws it in regular weight."),
           ("b", "No, regular weight, as the design draws it.", False, ""), OTHER],
  context="PRD S8-R14: \"The PDF reads like the screen: landscape, the pinned column bold, technician rows bold, Labor Delta green (#21ba45) or red (#c10015), ELR as \"$123.45/hr\".\" The pinned column is Subtotal. The design's Summary PDF draws Subtotal in regular weight. Our test follows the PRD; a test for the design's version waits for your answer.",
  where=f"{PRD} S8-R14; design page Exports, Summary PDF", pics=[(37, "q07-summary-pdf")], held=["D-96"]),
 dict(story="Stories 2 and 6", title="What does the pinned technician row show while scrolling?",
  stem="While a user scrolls an expanded technician's lines, the technician's row stays pinned. Does it keep its figures?",
  options=[("a", "It stays the full technician row (bold name and its figures), as on the A/R and A/P aging reports.", True,
            "the PRD says the row is pinned \"as on the A/R and A/P aging reports\" and that the name is bold."),
           ("b", "Only the chevron and the name, in semi-bold grey, with no figures, as the design draws it.", False, ""), OTHER],
  context="PRD S6-R3: \"While the user scrolls an expanded technician's lines, that technician's row stays pinned under the column headers, as on the A/R and A/P aging reports.\" S2-R2: \"the name is bold.\" The design's pinned row shows only the chevron and the name, semi-bold, with no figures. A test for the design's version waits for your answer.",
  where=f"{PRD} S2-R2, S6-R3; design page Technician lines, pinned name", pics=[(19, "q08-pinned-row")], held=["D-97"]),
 dict(story="Story 9 (Edge cases) and engineering note E5", title="Is a 367-day range sent in a link refused?",
  stem="The date picker stops at 366 days. If someone edits the link to ask for 367 days, is it refused?",
  options=[("a", "Yes: \"Date range cannot be over one year.\", for this report now.", True,
            "S9-N2 says a range over one year is refused; letting a hand-made link through would show figures the screen never allows."),
           ("b", "Leave it as today's shared behaviour for every report and fix it suite-wide later.", False, ""), OTHER],
  context="PRD S5-R4: \"A Custom range is at most 366 days.\" S9-N2: \"A date range over one year is refused with \"Date range cannot be over one year.\"\" The epic's engineering note E5: \"the shared date resolver lets a hand-built 367-day custom range through (screen caps at 366, S5-R4). Shared with every report; leave or tighten suite-wide.\" The design draws no range over one year and no such message. Our test for a 367-day link waits for your answer.",
  where=f"{PRD} S5-R4, S9-N2; epic SV-12778 engineering note E5", pics=[(10, "q09-date-panel")], held=["S9-08"]),
 dict(story="Story 6 (Technician lines) and engineering note E6", title="Do work orders with no customer stay in the report?",
  stem="The PRD says a work order with no customer shows \"(No company)\". The epic's engineering note says those work orders drop out. Which is right?",
  options=[("a", "They stay in the report with \"(No company)\" in Customer, as the PRD says.", True,
            "the PRD requires it twice and dropping them would break matching Sales By Customer, which today keeps a \"(No company)\" group."),
           ("b", "They drop out, as the engineering note describes.", False, ""), OTHER],
  context="PRD S6-N6: \"A work order with no customer shows \"(No company)\" in Customer, as plain text.\" S9-E2 keeps another organization's customer as \"(No company)\" \"so Labor and Parts match Sales By Customer to the cent\". The epic's engineering note E6: \"the customer join is an inner join; a work order with no customer row drops out. Size it first (D3).\" The design draws no work order without a customer and no \"(No company)\" text. Our tests follow the PRD and are not held.",
  where=f"{PRD} S6-N6, S9-E2; epic SV-12778 engineering note E6", pics=[], held=[]),
 dict(story="Story 4 (Who gets credit)", title="A part discount on one line: does it stay on that line?",
  stem="A $40.00 part discount is put on Line A's part. Does it come off Line A only, or is it spread across the work order's lines?",
  options=[("a", "Spread across the lines by parts price, exactly as S4-R15 says (Line A $270.00, Line B $90.00 in our example).", True,
            "S4-R15 is the only rule for invoiced parts and it is written this way; we only want to be sure it is meant."),
           ("b", "It stays on Line A (Line A $260.00, Line B $100.00), like a labor discount stays on its line.", False, ""), OTHER],
  context="PRD S4-R15: \"Parts on an invoiced line are its share of the invoice's parts (after part-line discounts), by its share of the work order's parts price.\" For labor, the PRD decides the opposite: \"A labor-line fee or discount lands on the line it was put on ... a discount on one work order line should not move another technician's pay.\" With S4-R15, a discount on Line A also lowers Line B's Parts Invoiced, which can move another technician's pay. The design draws no discounted line. Our test for it waits for your answer.",
  where=f"{PRD} section 4 (labor discounts) and S4-R15", pics=[], held=["S4-15"]),
 dict(story="Stories 4 and 5", title="\"Clocked lines only\" and work clocked by another organization's staff",
  stem="A line clocked only by a staff member of another organization goes to Unassigned. With \"Clocked lines only\", does that Unassigned row show?",
  options=[("a", "Yes: the line was clocked, so it stays and its Unassigned row shows; S5-R7's \"no Unassigned row\" covers lines nobody clocked.", True,
            "S4-E7 says the work still counts; dropping it would make the hours disappear only under this filter."),
           ("b", "No: \"Clocked lines only\" never shows an Unassigned row, so the line drops out.", False, ""), OTHER],
  context="PRD S4-E7: \"Work on a line whose clock record or assignment names a staff member of another organization goes to Unassigned: its hours and dollars still count, and that person's name and id never show, on screen or in exports.\" S5-R7: \"\"Clocked lines only\" drops every line nobody clocked, so no \"Not clocked\" line and no Unassigned row appear.\" The two meet on a line clocked only by another organization's staff. The design's Lines panel offers \"Clocked lines only\" but draws no line clocked by another organization's staff. No test is held on this.",
  where=f"{PRD} S4-E7 and S5-R7", pics=[(13, "q12-lines-panel")], held=[]),
 dict(story="Stories 3 and 4 (Invoiced tab)", title="How is an invoiced work order reopened while its invoice stays valid?",
  stem="Two PRD rules describe a work order that is reopened while its invoice is still valid (not void). How does a user do that today?",
  options=[("a", "There is a way: please name the button or menu in the note, and we will write the test steps with it.", True,
            "the PRD names this state twice and compares it with Technician Efficiency, so a path likely exists; the tests only need its name to be runnable."),
           ("b", "It cannot happen for a billable work order any more (its invoice must be reversed, which voids it); the two PRD sentences will be removed.", False, ""),
           OTHER],
  context="PRD S3-R11: \"Only a work order's latest non-void invoice by invoice date counts, on either tab: that invoice's date and amounts.\" "
          "S4-R20: \"A work order reopened while it still has a non-void invoice is left out here while it is reopened, as on Technician Efficiency, "
          "and counts again once it is re-invoiced\". In today's ShopView code the only \"Reopen Work Order\" action is on the closed record of an "
          "internal or no-charge work order; a billable invoice's menu offers \"Reverse\", which voids the invoice. The design draws no reopened work order. Two tests are held on this: "
          "\"Only a work order's latest invoice counts\" and \"A reopened work order leaves Invoiced until it is invoiced again\".",
  where=f"{PRD} S3-R11 and S4-R20", pics=[], held=["S3-13", "S4-20"]),
]
for i, q in enumerate(Q, 1):
    pics = [pic(p, n) if isinstance(p, int) else prod(p, n) for p, n in q["pics"]]
    d = {"area": A, "story": q["story"], "title": q["title"], "stem": q["stem"],
         "options": [{"k": k, "t": t, "rec": r, "why": w} for k, t, r, w in q["options"]], "context": q["context"], "where": q["where"],
         "waiting": len(q["held"]), "n": i, "pictures": pics, "held_cases": [], "held_keys": q["held"]}
    json.dump(d, open(f"{H}/seed/q{i:02d}.json", "w"), ensure_ascii=False, indent=1)
json.dump({"title": "Technician Production", "forWhom": "Chris Ward", "sent": "14 Dec 2026",
           "intro": "While writing the Technician Production (Sales By Technician) test cases from the PRD, the epic and its stories, and the design, a few points came up that only you can decide. Each question compares the PRD with the design (and, where they apply, the epic's engineering notes); production is shown only where the design cannot show a point, such as an icon another report already uses (seen on app.shopview.com on 14 Dec 2026). Each question shows a suggested answer; pick an option, add a note if you like, and press Save. Every saved answer is kept with your name and the time, so you can change your mind later."},
          open(f"{H}/seed/meta.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(Q))
