"""Classify every text of the Fixed Rules design boards (text-inventory.json from design_text_inventory.py). Zero may stay unclassified
(Rules 124, 126). Classes: COVERED (case keys) / DATA / OUT-OF-SCOPE (reason) / SPEC-CONFLICT (PO question + held case) / CASE-NEEDED."""
import json, os
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__))
INV = json.load(open(f"{H}/text-inventory.json")); R = INV["rows"]
PARK = "Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked"
CHROME = "unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board"
BEFORE = "the Before board: today's production state, not an expected result"
M = {
 "Work Orders": ("OUT-OF-SCOPE", CHROME), "Search customers, work orders, parts...": ("OUT-OF-SCOPE", CHROME),
 "Calgary North": ("DATA", "sample location"), "Labor Rates": ("OUT-OF-SCOPE", CHROME), "Canned Lines": ("OUT-OF-SCOPE", CHROME),
 "Fees & Discounts": ("OUT-OF-SCOPE", CHROME), "Asset Types": ("OUT-OF-SCOPE", CHROME), "Bin Locations": ("OUT-OF-SCOPE", CHROME),
 "Payment Methods": ("OUT-OF-SCOPE", CHROME), "Roles & Permissions": ("OUT-OF-SCOPE", CHROME), "Switch hub": ("OUT-OF-SCOPE", CHROME),
 "Shop supplies kit": ("SPEC-CONFLICT", "Description column drawn only on the Tiered Pricing board: PO question 6, held case D-06"),
 "Tire valve stem": ("SPEC-CONFLICT", "Description column: PO question 6, held case D-06"),
 "10.12 Click the Fixed Rules tab": ("OUT-OF-SCOPE", "board caption of the Tiered Pricing flow (navigation is in every case: Click the Fixed Rules tab)"),
 "The three rules a developer is most likely to get wrong": ("OUT-OF-SCOPE", "board heading"),
 "Drawn with real values from Automotive - 4700.": ("OUT-OF-SCOPE", "board note about where the sample data came from"),
 "S1-R15 and S1-R18 · the sort belongs to the user": ("OUT-OF-SCOPE", PARK),
 "1. Sort by QuickBooks column": ("OUT-OF-SCOPE", PARK), "2. Edit a category, save": ("OUT-OF-SCOPE", PARK),
 "Today: back to Name A to Z": ("OUT-OF-SCOPE", PARK), "S1-R17 · no blanks: never mapped reads Parts": ("OUT-OF-SCOPE", PARK),
 "Parts · never mapped": ("OUT-OF-SCOPE", PARK),
 "S3-R6 · numbers compare as numbers": ("COVERED", "S3-02, D-02 (and design order D-03, held on question 5)"),
 "Character by character": ("OUT-OF-SCOPE", "the left column shows today's order (character by character), not an expected result"),
 "Numeric aware": ("SPEC-CONFLICT", "the design's numeric-aware column puts 10953464 before 11133EA: PO question 5; D-02 follows the PRD, D-03 held"),
 "Numbers inside a value compare as numbers, so": ("COVERED", "S3-02, D-02; the board's order: question 5, D-03 held"),
 "come before": ("COVERED", "part of the sentence above: S3-02, D-02"), ", and": ("COVERED", "part of the sentence above: S3-02, D-02"),
 "lands before": ("OUT-OF-SCOPE", BEFORE),
 "Fixed prices print with whatever decimals the value carries:": ("COVERED", "S3-28 (SV-10387: two decimals and a comma for thousands)"),
 "rather than": ("COVERED", "part of the sentence above: S3-28"),
 "Real part numbers from Automotive - 4700. The order is the whole point.": ("COVERED", "D-02, D-03 use the design's real part numbers"),
 "Pricing Matrices(22)": ("OUT-OF-SCOPE", BEFORE), "Fixed Rules(30)": ("OUT-OF-SCOPE", BEFORE),
 "No header sorts. The order comes from the server, character by character, which is why": ("OUT-OF-SCOPE", BEFORE),
 "After · Story 3": ("OUT-OF-SCOPE", "board label"),
 "Pricing matrices (22)": ("COVERED", "S3-20, S3-23 (the matrices tab); its own label is Story 2, parked"),
 "Fixed rules (30)": ("COVERED", "S3-07 (held on question 2: the Tiered Pricing board writes Fixed Rules (2))"),
 "Fixed Rules": ("COVERED", "every case: Click the Fixed Rules tab"),
 "Part Number": ("COVERED", "S3-02, S3-26, D-01 (the PRD writes Part number; capitals asked in question 6)"),
 "Fixed Price": ("COVERED", "S3-04, D-01 (the PRD writes Fixed price; capitals asked in question 6)"),
 "Add Fixed Rule": ("COVERED", "S3-07, S3-12, D-01 (app label Add fixed rule; capitals asked in question 6)"),
 "Pricing matrices": ("COVERED", "S3-20, S3-23"),
 "Two of these three are the real work: a sort surviving a reload and a search share one co": None,
}
for r in R:
    if r["class"]: continue
    t = r["text"]
    if r["in_a_case"]: r["class"], r["why"] = "COVERED", "the text is already in a case"; continue
    hit = M.get(t)
    if hit is None:
        if "Main.dc.html" in r["where"] or t.startswith("Categories") or t.startswith("HD-") or "QuickBooks" in t or t == "New Category" \
                or t.startswith("Drawn from production screenshots") or t.startswith("Default rows do not move") or t.startswith("Default stays"):
            hit = ("OUT-OF-SCOPE", PARK)
        elif t.startswith("Two of these three are the real work"):
            hit = ("COVERED", "S3-12, S3-17, S3-18, S3-19 (sort survives a reload), S3-08 (search keeps the sort)")
        elif t.startswith("Both columns are sorted ascending"):
            hit = ("SPEC-CONFLICT", "board note on the numeric order: PO question 5, D-03 held")
        elif t.startswith("A category that has never been mapped"):
            hit = ("OUT-OF-SCOPE", PARK)
        elif t in ("Fixed rules - before and after", "The three rules that bite"):
            hit = ("OUT-OF-SCOPE", "board title (the boards are attached to the cases)")
    if hit: r["class"], r["why"] = hit
left = [r["text"] for r in R if not r.get("class")]
json.dump(INV, open(f"{H}/text-inventory-final.json", "w"), indent=1, ensure_ascii=False)
c = Counter(r["class"] for r in R)
md = [f"# Text inventory, Fixed Rules design (14 Dec 2026)", "", f"- Texts in the design's files: {len(R)}; unclassified {len(left)}; {dict(c)}.", "",
      "| Text | Class | Why | Where |", "|---|---|---|---|"]
md += [f"| {r['text'][:90].replace('|', '/')} | {r['class']} | {r.get('why', '')} | {r['where'].split('/')[-1]} |" for r in R]
open(f"{H}/text-inventory-final.md", "w").write("\n".join(md) + "\n")
print(len(R), dict(c), "UNCLASSIFIED", left)
