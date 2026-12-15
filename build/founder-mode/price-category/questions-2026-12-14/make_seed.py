"""Seed for the Fixed Rules sorting PO question page (claude.ai question page, QA lead's choice 14 Dec 2026). The 14 Oct 2026 Google Doc
(questions 1-10, all answered) stays as the answered record; this page holds the new questions. Design pictures only (Rule 146: the design
and the two PRDs settle every point; production was not needed)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
A = "Fixed Rules sorting (Settings › Pricing)"
PRD = "PRD \"Settings \"Pricing\" And \"Categories\" Sorting\" (Confluence, v23, 14 Oct 2026)"
TP = "Tiered Pricing PRD (Confluence, last changed 10 Dec 2026)"
OTHER = ("c", "Something else (please say).", False, "")
def P(f, board): return {"src": f"img/{f}.png", "board": board}
# 15 Dec 2026 (QA lead "Yes"): staging screenshots added as reference to questions 2, 4 and 6; the page shows "label" when present.
STG = "Staging screen, 15 Dec 2026 (for reference only, not the design): "
def S(f, board, label): return {"src": f"img/{f}.png", "board": board, "label": STG + label}
DES = "Design (Settings Pricing and Categories Sorting)"
TPD = "Tiered Pricing design, board 10.12 \"Click the Fixed Rules tab\""
Q = [
 dict(story="Scope", title="Have Categories and Pricing Matrices sorting moved to Tiered Pricing?",
  stem="The Tiered Pricing PRD says it now builds the sorting for the Matrices and Categories lists and that only Fixed Rules sorting stays on "
       "this epic. Should this PRD drop Stories 1 and 2?",
  options=[("a", "Yes. Stories 1 and 2 now belong to Tiered Pricing; this PRD keeps Story 3 (Fixed Rules) only, and I will mark that in it.", True,
            "the Tiered Pricing PRD says so twice (\"Sorting for the Matrices and Categories lists is built here (S6-R6, S7-R4). Fixed Rules sorting "
            "stays on SV-11258 and ships separately.\" and \"this list replaces the pricing matrices sorting work in SV-11258\"), and it redraws both "
            "lists with new columns that Stories 1 and 2 do not know about."),
           ("b", "No. Stories 1 and 2 still ship with this epic as written.", False, ""), OTHER],
  context="This PRD (v23) still has Story 1 (Categories, sort by name, with a QuickBooks column) and Story 2 (Pricing Matrices, sortable Matrix "
          "Category column). The Tiered Pricing PRD replaces both lists: Categories gets Category and Pricing Matrix columns (S7-R4), and the "
          "Matrices tab gets Matrix, Status, Categories and Tiers columns with its own sort (S6-R6). On the QA lead's ruling of 14 Dec 2026 we have "
          "moved the 24 tests for Stories 1 and 2 into a folder \"Not in this release - moved to Tiered Pricing\" (kept, not deleted); they come back "
          "if you choose b.",
  where=f"{PRD} Stories 1 and 2; {TP} Stories 6 and 7, dependency notes", pics=[P("q01-design-before", f"{DES}: Fixed rules board, before")],
  held=[], waiting=24),
 dict(story="Story 3 (Fixed Rules)", title="How should the Fixed Rules tab label show its count?",
  stem="This PRD and its design write the label \"Fixed rules (30)\": the words, one space, the count in brackets. The Tiered Pricing design draws "
       "the new three-tab row as \"Tiers (6)\", \"Matrices (7)\", \"Fixed Rules (2)\". Which is right once Tiered Pricing is out, and does the "
       "number stay the total while a search narrows the list?",
  options=[("a", "As this PRD says: \"Fixed rules (N)\" with one space before the bracket (capitals as the design system shows them are fine), "
                 "and N stays the number of rules loaded for the tab, whatever the search.", True,
            "three requirements say it (S3-R15, S3-R16, S3-R17), this PRD's design draws it, and the Tiered Pricing design also keeps a space before "
            "the count; the Tiered Pricing PRD says nothing about this label."),
           ("b", "The label follows the Tiered Pricing tab style (please say exactly how it reads, and whether the number follows a search).", False, ""),
           OTHER],
  context="PRD S3-R15: \"The tab label reads Fixed rules (N).\" S3-R16: \"One space separates the label text from the opening parenthesis.\" "
          "S3-R17: \"N is the total number of fixed rules loaded for the tab.\" The Tiered Pricing PRD (S6-R11) replaces today's two tabs with "
          "Tiers, Matrices and Fixed Rules but does not say how the labels read. Our test follows this PRD and waits for your answer.",
  where=f"{PRD} S3-R15 to S3-R17; {TP} S6-R11",
  pics=[P("q02-design-tab-label", f"{DES}: Fixed rules board, after"), P("q02-tiered-pricing-tabs", TPD), S("staging-2026-12-15-fixed-rules", "Staging, Fixed Rules tab", "the tabs read \"Tiers(32)\", \"Matrices(31)\" and \"Fixed Rules(315)\", with no space before the bracket")], held=["S3-07"]),
 dict(story="Story 3 (Fixed Rules)", title="Does going to the Tiers tab and back keep the Fixed Rules sort?",
  stem="This PRD says switching to the Pricing Matrices tab and back keeps the Fixed Rules sort. With Tiered Pricing the page has a third tab, "
       "Tiers, and opens on it. Does a trip to Tiers and back keep the sort too?",
  options=[("a", "Yes. Any tab switch on the Pricing page keeps each tab's own sort.", True,
            "this PRD's Terminology calls moving between tabs while staying on the page a tab switch, \"neither a reload in place nor a fresh "
            "open\", in which \"each tab keeps its own sort\"; Tiers is one more tab on the same page."),
           ("b", "No. Going to Tiers counts as leaving: Fixed Rules goes back to Part number A to Z.", False, ""), OTHER],
  context="PRD S3-R12c: \"Switching to the Pricing Matrices tab and back keeps this tab's sort.\" Tiered Pricing PRD S6-R11: \"Settings › Pricing "
          "has Tiers, Matrices and Fixed Rules tabs, replacing today's Pricing matrices and Fixed rules tabs. It opens on the Tiers tab.\" Our test "
          "for the Matrices tab follows this PRD and is not held; the test for the Tiers tab waits for your answer.",
  where=f"{PRD} S3-R12c and Terminology; {TP} S6-R11", pics=[P("q02-tiered-pricing-tabs", TPD)], held=["S3-21"]),
 dict(story="Story 3 (Fixed Rules)", title="Do the Matrices and Fixed Rules tabs still share one search term?",
  stem="This PRD says the two Pricing tabs share one search term: a term typed on one tab filters the other, and clearing it clears both. The "
       "Tiered Pricing PRD gives the Matrices tab its own search and does not mention sharing. Which is right?",
  options=[("a", "Each tab has its own search box and term once Tiered Pricing is out; a term typed on Fixed Rules does not filter Matrices.", True,
            "the Tiered Pricing PRD, written later, gives the Matrices search its own matching (matrix and category names) and its own "
            "no-match messages, and keeps it when the user comes back; a part number typed on Fixed Rules would empty the Matrices list."),
           ("b", "They still share one term, as this PRD says.", False, ""), OTHER],
  context="PRD S3-R18: \"The Pricing Matrices and Fixed Rules tabs share one search term, as they do today: a term typed on one tab filters the "
          "other too, and clearing it clears both.\" Tiered Pricing PRD S6-R2: \"The list has a search that matches matrix and category names, "
          "and a Status filter\"; S6-R6: \"Search and sort are kept when the user comes back.\" Our test of the shared term waits for your answer; "
          "the Fixed Rules search tests are not held.",
  where=f"{PRD} S3-R18; {TP} S6-R2, S6-R6", pics=[S("staging-2026-12-15-matrices-search-brake", "Staging, Matrices search", "typing \"Brake\" in the Matrices search narrows the list to 3 matrices"), S("staging-2026-12-15-fixed-rules", "Staging, Fixed Rules after the search", "the Fixed Rules tab opened right after it, with an empty search and all 315 rules")], held=["S3-23"]),
 dict(story="Story 3 (Fixed Rules)", title="In what order should the design's real part numbers sort?",
  stem="The design's \"after\" board and its \"numbers compare as numbers\" board sort the shop's real part numbers in an order that does not "
       "follow the PRD's rule exactly. Which order is right?",
  options=[("a", "The PRD's rule: every number inside a part number counts as a whole number, so the order is 10GW, 020-901, 109Y/CB-3840, "
                 "11133EA, 0067766, 111165, 10953464.", True,
            "S3-R6 says numbers inside a part number compare as numbers (BRK-9, BRK-10, BRK-100); by that rule 020-901 (20) comes before "
            "0067766 (67,766), and 11133EA (11,133) before 10953464 (10,953,464). The design's own note gives the rule but the drawn order "
            "breaks it in two places."),
           ("b", "The design's order: 0067766, 020-901, 10GW, 109Y/CB-3840, 10953464, 11133EA, 111165 (please say the rule behind it, for "
                 "example how leading zeros and long numbers count).", False, ""), OTHER],
  context="PRD S3-R6: \"Part number sorts alphabetically, ignores whether letters are upper case or lower case, and compares numbers inside a "
          "part number as numbers: BRK-9, then BRK-10, then BRK-100.\" The design's after board draws 0067766, 020-901, 10GW, 109Y/CB-3840, "
          "10953464, 11133EA, 111165, and its \"numbers compare as numbers\" board draws 10GW, 109Y/CB-3840, 10953464, 11133EA, 111165. Both put "
          "10953464 before 11133EA, and the after board puts 0067766 before 020-901. Our test follows the PRD; a test for the design's order "
          "waits for your answer.",
  where=f"{PRD} S3-R6; design boards \"Fixed rules - before and after\" and \"The three rules that bite\"",
  pics=[P("q05-design-after-order", f"{DES}: Fixed rules board, after"), P("q05-design-numbers-compare", f"{DES}: numbers compare as numbers")],
  held=["D-03"]),
 dict(story="Story 3 (Fixed Rules)", title="Which drawing of the Fixed Rules table is right?",
  stem="This PRD's design and the Tiered Pricing design draw the Fixed Rules table differently. Which one should the tab match?",
  options=[("a", "This PRD and its design: three columns (Part number, Category, Fixed price), with the search box and Add fixed rule above "
                 "the table; nothing else on the tab changes. Header capitals as the design system shows them are fine, and the part numbers' "
                 "fixed-width font in the design is a drawing detail, not a change.", True,
            "Story 3 says \"No new screen or control\", and the Tiered Pricing PRD (S6-R11) says \"The Fixed Rules tab lists only fixed rules, "
            "as today\"; its board 10.12 is a step in another flow that shows the page around the tab."),
           ("b", "The Tiered Pricing drawing: add a Description column, prices on the right with an information icon, part numbers in bold "
                 "(please say whether Description sorts).", False, ""),
           ("d", "As a, but part numbers do show in a fixed-width font, as this PRD's design draws them.", False, ""), OTHER],
  context="This PRD names three sortable columns (S3-R1 to S3-R3: Part number, Category, Fixed price) and its design draws them, with part "
          "numbers in a fixed-width font and the headers and button in capitals (\"Part Number\", \"Fixed Price\", \"Add Fixed Rule\"). The "
          "Tiered Pricing design's board 10.12 draws the tab with four columns (Part Number, Description, Category, Fixed Price), prices lined up "
          "on the right with an information icon, part numbers in bold, and no search box or Add button. Our tests follow this PRD; two tests for "
          "the designs' versions (the Tiered Pricing columns, and the fixed-width font) wait for your answer.",
  where=f"{PRD} S3-R1 to S3-R3 and Story 3 \"Design\"; {TP} S6-R11; {TPD}",
  pics=[P("q06-design-after", f"{DES}: Fixed rules board, after"), P("q06-tiered-pricing-fixed-rules", TPD), S("staging-2026-12-15-fixed-rules", "Staging, Fixed Rules tab", "columns Part Number, Category and Fixed Price, and part numbers in the normal font, not a fixed-width one")], held=["D-06", "D-07"]),
 dict(story="Epic", title="The epic still says rules for parts with no category are listed",
  stem="The epic's description says the lists sort \"including fixed rules for parts with no category\", but this PRD says those rules are not "
       "listed in this release. Should the epic's description change?",
  options=[("a", "Yes. The PRD is right: rules whose part has no category are not listed in this release (that is SV-10403); I will update "
                 "the epic's description.", True,
            "S3-R12b says so plainly and was updated on 14 Oct 2026 after QA's questions, SV-10403 holds the work, and the bug SV-10445 says it "
            "was deferred by Product (\"not this release\")."),
           ("b", "No. Those rules should be listed in this release.", False, ""), OTHER],
  context="Epic SV-11258: \"Categories, Pricing Matrices and Fixed Rules lists sort alphabetically and by their columns, including fixed rules for "
          "parts with no category.\" PRD S3-R12b: \"The tab lists only fixed rules whose part has a category, as it does today. A fixed rule whose "
          "part has no category is not listed\". Our tests follow the PRD; none is held.",
  where=f"Epic SV-11258 description; {PRD} S3-R12b; SV-10403; SV-10445", pics=[], held=[], waiting=0),
 dict(story="Story 3 (Fixed Rules)", title="The developers' plan sorts Fixed price lowest first on the first click",
  stem="This PRD says the first click on the Fixed price header puts the highest price first (arrow down). The developers' technical plan "
       "says the first click on any header sorts ascending, which for Fixed price is lowest first. Can you confirm the PRD is right and the "
       "developers are building it that way?",
  options=[("a", "The PRD is right: the first click on Fixed price puts the highest price first, with the arrow pointing down. I will make sure "
                 "the developers know.", True,
            "S3-R4 and S3-R8 say it plainly and were changed on 14 Oct 2026 (v22), after the technical plan was written on 23 Sep 2026; the "
            "plan has not been updated since."),
           ("b", "The plan is right: the first click puts the lowest price first, with the arrow pointing up.", False, ""), OTHER],
  context="PRD S3-R4: \"When the user clicks a sortable column header that is not currently sorted, the list sorts by that column: A to Z for "
          "Part number and Category, highest first for Fixed price (S3-R8).\" S3-R8: \"Fixed price sorts by value. Its first click puts the "
          "highest price first: that is descending order, so the arrow points down.\" Technical plan (\"Parts Settings Sorting\", 23 Sep 2026), "
          "FR-018: \"first click on an unsorted header sorts ascending, second click descending\". Our tests follow the PRD and are not held.",
  where=f"{PRD} S3-R4, S3-R8, S3-R9; technical plan \"Parts Settings Sorting (Categories, Pricing Matrices, Fixed Rules)\" (23 Sep 2026) FR-018",
  pics=[], held=[], waiting=0),
 dict(story="Story 3 (Fixed Rules)", title="The developers' plan expects 10953464 before 11133EA",
  stem="The developers' technical plan expects the part numbers 10GW, 109Y/CB-3840, 10953464, 11133EA, 111165 in that order. By this PRD's "
       "rule (numbers inside a part number compare as numbers) 11133EA (11,133) comes before 10953464 (10,953,464). Can you confirm the PRD's "
       "rule wins?",
  options=[("a", "The PRD's rule wins: 11133EA comes before 10953464. I will make sure the developers' check expects that order.", True,
            "S3-R6 gives the rule with its own example (BRK-9, BRK-10, BRK-100), and the plan itself chooses a comparison that compares numbers "
            "as numbers, which gives 11133EA first; only the plan's expected list says otherwise. Question 5 asks the same about the design."),
           ("b", "The plan's order is right (please say the rule behind it).", False, ""), OTHER],
  context="PRD S3-R6: \"Part number sorts alphabetically, ignores whether letters are upper case or lower case, and compares numbers inside a "
          "part number as numbers: BRK-9, then BRK-10, then BRK-100.\" Technical plan (23 Sep 2026), Phase 4 unit tests: \"sortMethod orders "
          "10GW, 109Y/CB-3840, 10953464, 11133EA, 111165\". Our test follows the PRD and is not held; the design's order is question 5.",
  where=f"{PRD} S3-R6; technical plan \"Parts Settings Sorting\" (23 Sep 2026) Phase 4 unit tests, D3",
  pics=[], held=[], waiting=0),
]
os.makedirs(f"{H}/seed", exist_ok=True)
for i, q in enumerate(Q, 1):
    d = {"area": A, "story": q["story"], "title": q["title"], "stem": q["stem"],
         "options": [{"k": k, "t": t, "rec": r, "why": w} for k, t, r, w in q["options"]], "context": q["context"], "where": q["where"],
         "waiting": q.get("waiting", len(q["held"])), "n": i, "pictures": q["pics"], "held_cases": [], "held_keys": q["held"]}
    json.dump(d, open(f"{H}/seed/q{i:02d}.json", "w"), ensure_ascii=False, indent=1)
json.dump({"title": "Fixed Rules sorting", "forWhom": "Chris Ward", "sent": "14 Dec 2026",
           "intro": "While rewriting the Fixed Rules sorting test cases (epic SV-11258) from PRD v23, your answers of 14 Oct 2026, the epic's tickets "
                    "and the design, a few points came up that only you can decide, mostly because the later Tiered Pricing PRD and design now "
                    "change the Settings › Pricing page around the Fixed Rules tab. Each question compares the PRD with the design (or with the "
                    "Tiered Pricing PRD) and shows a suggested answer; pick an option, add a note if you like, and press Save. Every saved answer "
                    "is kept with your name and the time, so you can change your mind later."},
          open(f"{H}/seed/meta.json", "w"), ensure_ascii=False, indent=1)
print(len(Q), "questions")
