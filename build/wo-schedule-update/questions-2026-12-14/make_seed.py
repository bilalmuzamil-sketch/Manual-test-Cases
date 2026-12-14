"""Seed for the Work Order / Scheduler Relationship PO question page (claude.ai question page format, QA lead's choice 14 Dec 2026)."""
import json, os, shutil
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H)
F = json.load(open(f"{P}/sources/design-figures-2026-12-14.json"))
def pic(entry, name):
    x = F[entry - 1]; src = f"{P}/sources/design-UzkFwP41/blobs/{x['blob'].rsplit('/', 1)[1]}.png"
    shutil.copy(src, f"{H}/img/{name}.png")
    return {"src": f"img/{name}.png", "board": f"{x['page']} · {x['board'].replace('.dc.html', '')}"}
A = "Work Order / Scheduler Relationship"
Q = [
 dict(story="Story 6 (lead technician from the Schedule)", title="A user who cannot view work orders drops a work order: which card?",
  stem="A user without 'Work orders → View' drops a whole work order on a technician. Which card do they see?",
  options=[("a", "The permission card: \"You don’t have permission to change the lead technician.\" with only \"Schedule shift only\" and Cancel, as the permission sentence in Story 6 says.", True,
            "a user who cannot view work orders cannot change the lead either, so offering \"Schedule\" would offer a lead change that cannot happen."),
           ("b", "The normal \"Schedule work order\" question with all three buttons, as the edge case in Story 6 says.", False, ""),
           ("c", "Something else (please say).", False, "")],
  context="S6-E3 says: \"If the current lead cannot be read (no 'Work orders → View', or the read fails), the question is asked as in S6-R1.\" S6-R1 and S6-R3 give the three buttons \"Cancel\", \"Schedule shift only\" and \"Schedule\". S6-N1 says: \"Without 'Work orders → Create & Edit', the Schedule cards say \"You don’t have permission to change the lead technician.\" and offer only \"Schedule shift only\" (or \"Reassign shift only\") and Cancel.\" A user without View normally has no Create & Edit either, so both sentences apply and they give different cards. The design draws neither case.",
  where="PRD v16 (2 Dec 2026) Story 6, S6-E3, S6-R1, S6-R3 and S6-N1", pictures=[pic(49, "q01-schedule-work-order-card")], held=["S6-36"]),
 dict(story="Story 2 (Change color: order)", title="\"Reset order\" or \"Reset Order\"?",
  stem="How should the link that restores the default color order read?",
  options=[("a", "\"Reset Order\", as the design draws it (Title Case like the buttons); the PRD wording is a description.", True,
            "the PRD writes every control in sentence case and says buttons render in Title Case; the design applies the same to this link."),
           ("b", "\"Reset order\", exactly as the PRD writes it; the design changes to match.", False, ""),
           ("c", "Something else (please say).", False, "")],
  context="PRD S2-R9: \"When the order differs from the default, a \"Reset order\" link shows; it restores the default order at once.\" The design (Change color list, after a drag) shows the link as \"Reset Order\", with a capital O. Section 8 says buttons render in Title Case, but this is a link, so the PRD does not settle it. Our test follows the PRD now; a second test for the design's version waits for your answer.",
  where="PRD v16 S2-R9 and section 8; design page 2, color-list-readonly board", pictures=[pic(15, "q02-reset-order-link")], held=["D-90"]),
 dict(story="Story 8 (Schedule improvements)", title="\"Start time\" or \"Start Time\" on the drop card?",
  stem="How should the new start field on the drop card be labelled?",
  options=[("a", "\"Start Time\", as the design draws it, like the app's other Title Case labels (for example \"Lead Technician\").", True,
            "the design and the app's existing labels both use Title Case; the PRD writes names in sentence case throughout."),
           ("b", "\"Start time\", exactly as the PRD writes it; the design changes to match.", False, ""),
           ("c", "Something else (please say).", False, "")],
  context="PRD S8-R9: \"The drop card on a technician has a \"Start time\" field.\" The design's drop cards label it \"Start Time\". It is a field label, not a button, so the Title Case note in section 8 does not cover it. Our test follows the PRD now; a test for the design's version waits for your answer.",
  where="PRD v16 S8-R9 and section 8; design page 8, schedule-fixes-carry board", pictures=[pic(82, "q03-start-time-field")], held=["D-91"]),
 dict(story="Story 7 (Add technician)", title="Does the no-match message end with a full stop?",
  stem="When a search in Add technician finds nobody, does the message end with a full stop?",
  options=[("a", "Yes: \"No technicians match “zzz”.\", as the PRD writes it, like \"No technicians to assign.\"", True,
            "it matches the PRD's message table and the other empty message in the same dialog."),
           ("b", "No: \"No technicians match “zzz”\", as the design draws it.", False, ""),
           ("c", "Something else (please say).", False, "")],
  context="PRD message M22: \"No technicians match “[search]”.\" (with a full stop). The design shows \"No technicians match “zzz”\" with no full stop. Our test follows the PRD; a test for the design's version waits for your answer.",
  where="PRD v16 section 8, M22; design page 7, add-tech-list-states board", pictures=[pic(72, "q04-no-match-message")], held=["D-92"]),
 dict(story="Story 2 (Change color: rename)", title="Rename clash: is there also a red error toast?",
  stem="When two people name the same color at the same moment, does the second person see only the message under the list, or also a red toast?",
  options=[("a", "Only the message under the list, as the PRD says; no toast.", True,
            "the PRD says M3 shows inline and that this feature has no error wording of its own; the toast's words are new and differ from the message (\"that color\" vs \"this color\")."),
           ("b", "The message under the list and the red toast the design draws (\"Someone else just renamed that color.\" / \"Please try again.\" / \"Please try to resolve this.\").", False, ""),
           ("c", "Something else (please say).", False, "")],
  context="PRD M3: \"Someone else just renamed this color. The current name is back in the field. Change it again to keep yours.\", shown \"Inline under the list, until the next save or cancel\". Section 8 also says: \"Every failure in this feature uses the app's standard error toast; there is no feature-specific error wording (decided).\" The design shows that message and, at the bottom right, a red toast reading \"Someone else just renamed that color.\" / \"Please try again.\" / \"Please try to resolve this.\" with Close. Our test follows the PRD; a test for the design's version waits for your answer.",
  where="PRD v16 S2-E1, section 8 M3; design page 2, color-list-race board", pictures=[pic(21, "q05-rename-clash")], held=["D-93"]),
 dict(story="Story 8 (Schedule improvements) and SV-9356", title="Dropping a work order with no time left to schedule",
  stem="What happens when a work order with no time left to schedule is dropped on a technician?",
  options=[("a", "The drop card opens as usual; Hours can be set from 0.25h and the card shows \"[N]h over what’s left to schedule\".", True,
            "the PRD says this release resolves SV-9356 and lets Hours go past the time left (S8-R7), so a drop is never silently ignored."),
           ("b", "The drop is refused with a message saying there is nothing left to schedule, as SV-9356 asks.", False, ""),
           ("c", "Something else (please say).", False, "")],
  context="SV-9356 (Story Defect, open): \"When a work order has no remaining hours to schedule, dropping it on the board silently does nothing\"; its expected result: \"A message stating there is nothing left to schedule on this work order. Drop is rejected explicitly.\" PRD v16 says it \"resolves ... SV-9356\" and S8-R7: \"On the drop card, the Hours + can go past the time left to schedule, up to 24h, in 0.25h steps from a 0.25h floor.\" No requirement says what a drop with nothing left shows, and the design draws no such drop. Our test for it waits for your answer.",
  where="SV-9356; PRD v16 overview, S8-R7, S8-R8", pictures=[pic(81, "q06-hours-past-time-left")], held=["S8-24"]),
]
for i, q in enumerate(Q, 1):
    d = {"area": A, "story": q["story"], "title": q["title"], "stem": q["stem"],
         "options": [{"k": k, "t": t, "rec": r, "why": w} for k, t, r, w in q["options"]], "context": q["context"], "where": q["where"],
         "waiting": len(q["held"]), "n": i, "pictures": q["pictures"], "held_cases": [], "held_keys": q["held"]}
    json.dump(d, open(f"{H}/seed/q{i:02d}.json", "w"), ensure_ascii=False, indent=1)
json.dump({"title": "Work Order and Schedule", "forWhom": "Chris Ward", "sent": "14 Dec 2026",
           "intro": "While writing the Work Order / Scheduler Relationship test cases from the PRD (v16), the Jira stories and tickets, and the design, a few points came up that only you can decide. Each question shows a suggested answer; pick an option, add a note if you like, and press Save. Every saved answer is kept with your name and the time, so you can change your mind later."},
          open(f"{H}/seed/meta.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(Q))
