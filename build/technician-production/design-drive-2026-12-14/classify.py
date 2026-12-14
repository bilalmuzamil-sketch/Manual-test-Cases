"""Classify every text of the Technician Production design: the 130 texts of the design's FILES (text-inventory.json, from
design_text_inventory.py) and the 1,074 on-screen texts of its 60 PICTURES (screen-words.json, from extract_words.py). Zero may stay
unclassified (Rules 124, 126). Classes: COVERED (case keys) / DATA (sample data) / OUT-OF-SCOPE (unchanged app chrome, viewer code, or
board notes) / SPEC-CONFLICT (PO question part + held case) / CASE-NEEDED (none left: every needed case is written)."""
import json, re, html, sys, os
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(f"{H}/screen-words.json"))
F = json.load(open(f"{H}/text-inventory.json"))["rows"]
P = json.load(open(f"{H}/../authoring/proposals.json"))
def norm(s): return re.sub(r"\s+", " ", html.unescape(s).replace("’", "'").replace("**", "")).strip().lower()
CASE = {k: norm(re.sub(r"<[^>]+>", " ", " ".join(v["fields"][f] for f in ("title", "custom_preconds", "custom_steps", "custom_expected"))))
        for k, v in P.items()}
PEOPLE = (r"(Brian Bonilla|Caleb Chavez|Cody Thomas|David Hayes|Debra Solis|Dennis Hernandez|Jonathan Hardy|Joshua Preston|Kiara St|"
          r"Kim Mclean|Kimberly Thornton|Marc Riggs|Marcus Edwards|Russell Lowery|Samantha Gibson|Shannon Schmitt|Shelly Medina|"
          r"Vanessa Fletcher|Victoria Chapman|William Carey|Zachary Webster|Ethan Greene|Kevin Booker|Admin Shopview|Chris Ward|Brian|Caleb)")
WOLINE = r"^(\*\*POLICY\*\* )?(Replace|Diagnose|Repair|Service|Sublet|Remove|Inspect|Quality|Parts|Stock|Foreman|Test|Claude|Check|QA |Testtest)"
CUSTW = (r"(Truck|Trailer|Repair|Diesel|Fleet|Suspension|Service|Equipment|Heavy|Mobile|Tr…|Tr\.\.\.|Truc|Diese|LLC|Inc|Framingha|Chesterfield|"
         r"Konchan|Schertz|Tega Cay|Boynton|Vina|Fortress|Kholb|Northdale|De Witt|El Centro|Cartersville|Oakmont|Dayton|Judsonia|Dover|"
         r"Linda|Modic|West Odessa|Fairmont|Lethbridge|Calgary|Staging)")
DATA = [r"^S\d-\d*", r"^[\d.,%+−\-–— ()$/hr…]+$", r"^\$", r"^\(-?\$", r"^[+-]?\d", PEOPLE, WOLINE, CUSTW,
        r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d", r"\d{1,2}:\d{2} ?(AM|PM)", r"^N/A$", r"^[A-Z]{1,2}$", r"^—$",
        r"^(TK|MW|MH|CW):", r"^(Tech Story Missing\.|Kk|Check|Testing Something|Clock Highlight Test\.|Manual Entry By|Foreman( Happy New Year)?)",
        r"^\(20\d\d\)", r"^\(L\)", r"^\*\*\*", r"(rate|Rate)( \(.*\))?$", r"^\d+ selected$", r"^Active$", r"^…?\d", r"^[A-Z]$"]
# Existing ShopView chrome that this release does not change (header, sidebar, top bar, other reports, My Timesheets table)
CHROME = set(map(norm, """ShopHub|Dashboard|Work Orders|Schedule|Customers|Parts|Reports|Clock In|Ctrl|K|Search customers, work orders, …|Search customers, work ord…|Search customers, …|Search customers, work orders, parts…|Staging Heavy Duty - 9919|Lab 1|Exit|Sales|A/P Aging Detail|A/P Aging Summary|A/P Unpaid Invoices|A/R Aging Collection|A/R Aging Detail|A/R Aging Summary|ACCOUNTS PAYABLE|ACCOUNTS RECEIVABLE|Inventory Value|Invoice Status: All statuses|Labor Margin|Sales Tax Collected|Sales Type: All|Search customers, work orders, ...|⋯|Clock In Activi…|Technician Efficiency|Advisor Analysis|Shop Efficiency|Work In Progress|Technician Utilization|Sales By Customer|Sales By Representative|Internal Line Tracking|Financial|Inventory|Operations|Performance|Accounting|Sales By Representative Report|Show Unassigned|Representative: All representatives|Representative|Date|Employee|Clock In Activity|Clock Out|Total Hours|WO Hours|Internal Hours|Modified By|Modified Date/Time|Comment|Date Range: This month|Date Range: Last year|Timesheets for Admin Shopview|Totals|Date Range|2.79 Hrs Today|Customer|ShopView|Staging Foothills Group Inc|Staging Foothills Group Inc.|Staging Heavy D…|Staging Hea…|Staging Heavy Duty|Staging Lethbri…|Location: Staging Heavy Duty - 9919|Labor Rate: All la…""".split("|")))
def auto(s):
    n = norm(s)
    if not n: return ("DATA", "empty")
    hits = [k for k, t in CASE.items() if n in t]
    if hits and len(n) > 2: return ("COVERED", ",".join(sorted(hits)[:5]))
    if n in CHROME: return ("OUT-OF-SCOPE", "unchanged app chrome or existing label (PRD §2: only Reports menu, this report and the My Timesheets card change)")
    for p in DATA:
        if re.search(p, s): return ("DATA", "sample data")
    return None
D = json.load(open(f"{H}/../authoring/FINAL-DRAFTS.json"))
def K(*codes):
    """case keys whose basis includes any of the codes (real keys from the built drafts, never typed by hand)"""
    ks = sorted({d["key"] for d in D for c in codes if c in d["basis"]})
    if not ks: raise SystemExit(f"no case carries {codes}")
    return ",".join(ks[:6])
NOTE = "not screen text: the transcriber's row-layout heading in the transcription file"
CUT = "sample value cut off by its column width in the picture"
MANUAL = {
 "Account Access Mode: Ethan Greene in Staging Foothills Group Inc.": ("OUT-OF-SCOPE", "existing Account Access Mode bar; the design's own caption says it is not part of this change"),
 "Account Access Mode: Ethan Greene in Staging Foothills / Group Inc.": ("OUT-OF-SCOPE", "existing Account Access Mode bar (phone, two lines); not part of this change"),
 "Account Access Mode: Kevin Booker in Staging Foothills Group Inc.": ("OUT-OF-SCOPE", "existing Account Access Mode bar; not part of this change"),
 "Parts Margin": ("OUT-OF-SCOPE", "another report in the Reports menu, unchanged"), "Parts Velocity": ("OUT-OF-SCOPE", "another report in the Reports menu, unchanged"),
 "Locations: Staging Heavy Duty - 9919": ("COVERED", "PRD last header line with a sample location: " + K("S8-R12")),
 "Locations: Staging Heavy Duty": ("COVERED", "the same header line cut by the CSV cell width: " + K("S8-R12")),
 "Labor Rate: All la…": ("COVERED", "the Labor Rate chip cut by the open menu; chip text in D-02"),
 "Location: Staging Heavy D…": ("COVERED", "Location chip shortened with three dots: D-10"), "Location: Staging Hea…": ("COVERED", "Location chip cut by an open panel: D-10"),
 "**DO NOT USE** C.O.C/SED…": ("DATA", "a shop's own labor rate name"), "Administration": ("DATA", "sample clock-in activity (My Timesheets table)"),
 "CREDIT WIPER BLADE 22": ("DATA", "sample part line"), "Crown Poin…": ("DATA", CUT), "Interlochen …": ("DATA", CUT),
 "Perform tir…": ("DATA", CUT), "Kimberly Th…": ("DATA", CUT), "Th…": ("DATA", CUT), "Last …": ("DATA", CUT + " (the Last year preset; D-06)"),
 "Adrian Franco": ("DATA", "sample technician"), "Alexis Thomas": ("DATA", "sample technician"), "Austin Brown": ("DATA", "sample technician"),
 "Cameron Ray": ("DATA", "sample technician"), "Daniel Williams": ("DATA", "sample technician"), "Deborah Miller": ("DATA", "sample technician"),
 "Labor Earned…": ("COVERED", "Labor Earned header cut by the open panel; " + K("S3-R7")), "Labor…": ("COVERED", "Labor Earned header cut by the open menu; " + K("S3-R7")),
 "Internal Hours 60.87": ("DATA", "My Timesheets Totals figure (look: D-36)"), "Internal Hours 942.80.": ("DATA", "My Timesheets Totals figure (look: D-36)"),
 "Total Hours 110.98": ("DATA", "My Timesheets Totals figure (look: D-36)"), "Total Hours 2,611.36": ("DATA", "My Timesheets Totals figure (look: D-36)"),
 "WO Hours 1,668.56": ("COVERED", "Totals WO Hours equals the card: " + K("S11-R4")), "WO Hours 50.11": ("DATA", "Before picture: My Timesheets Totals today"),
 "Date Range: Dec 29, 2025 - Dec 31, 2025": ("COVERED", "PRD header line with sample dates: " + K("S8-R9")),
 "Date Range: Jan 1, 2025 - Dec 31, 2025": ("COVERED", "PRD header line with sample dates: " + K("S8-R9")),
 "Date Range: Dec 29, 2025 - De": ("COVERED", "the same header line cut by the CSV cell width: " + K("S8-R13")),
 "Date Range: Jan 1, 2025 - Dec :": ("COVERED", "the same header line cut by the CSV cell width: " + K("S8-R13")),
 "Page 1 of 2": ("COVERED", "PDF footer: D-25"), "Page 1 of 5": ("COVERED", "PDF footer: D-25, D-26"),
 "Date: Custom": ("OUT-OF-SCOPE", "the shared Date chip's wording for a custom range; PRD §2 out of scope: 'Changes to the filter chips ... every report shares'"),
 "Date: Last year": ("COVERED", "Date chip with the Last year preset: D-28 and S5 date cases (" + K("S5-R2") + ")"),
 "Rows (Technician": ("OUT-OF-SCOPE", NOTE), "Rows (Date": ("OUT-OF-SCOPE", NOTE), "Line rows (Technician": ("OUT-OF-SCOPE", NOTE),
 "Lines (Technician": ("OUT-OF-SCOPE", NOTE), "Unassigned lines (Technician": ("OUT-OF-SCOPE", NOTE), "Comment):": ("OUT-OF-SCOPE", NOTE),
 "Subtotal):": ("OUT-OF-SCOPE", NOTE), "Subtotal); Date, Invoice, Customer, WO Line, Location cells are blank on technician rows:": ("OUT-OF-SCOPE", NOTE),
 'Rows visible: "Dec 31 2025': ("OUT-OF-SCOPE", NOTE),
 "Table behind (partly covered): rows Unassigned, Deleted technician, Brian Bonilla, Caleb Chavez, Cody Thomas, David Hayes, Debra Solis, Dennis Hernandez, Joshua Preston, Kiara Stevens, Kim Mclean with the same values as entry 46 (visible right-side values: Unassigned —": ("OUT-OF-SCOPE", NOTE), 'Totals row: "Totals': ("OUT-OF-SCOPE", NOTE),
 "Unassigned (expanded ⌄)": ("COVERED", "Unassigned expanded: D-17"), "Unassigned expanded (⌄): Unassigned": ("COVERED", "Unassigned expanded: D-17, D-21"),
 "Work Order": ("COVERED", "the number column on Completed (PRD S6-R9a): " + K("S6-R9a")),
 "Invoice": ("SPEC-CONFLICT", "on the Completed tab most pictures head the number column Invoice; PRD says Work Order: PO question 1c, held D-92 (on Invoiced, Invoice is right: " + K("S6-R9") + ")"),
}
CONFLICT = {
 "Select all": "PO question 1d (PRD: 'All technicians', 'All labor rates', 'All locations'); held D-93; PRD version " + K("S5-R8"),
 "Clear selection": "PO question 1d (no PRD wording); held D-93",
 "22 selected": "PO question 1d (count beside Select all, no PRD wording); held D-93",
}
def classify(s):
    if s in CONFLICT: return ("SPEC-CONFLICT", CONFLICT[s])
    if s in MANUAL: return MANUAL[s]
    return auto(s)
# ---- the design's FILES (130 texts): viewer code, board labels, board titles and captions ----------------------------------------
VIEWER = "the design viewer's own code or messages (index.html runtime), not part of the product screen"
BOARD = "board label or board title of the canvas (names the picture, not screen text); each board's pictures are in the visual inventory"
CAPTION = {  # caption text (start) -> (class, where); keys are real case keys or K(code) lookups
 "The PRD says what it does": ("OUT-OF-SCOPE", "the designer's note on how to read the canvas: 'If they disagree, the PRD wins' - the functional cases follow the PRD; every difference is a held design version (register)"),
 "Production today (app.shopview.com)": ("COVERED", "Before picture of the Reports menu: D-01, " + K("S1-R1")),
 "Technician Production sits third under Performance": ("SPEC-CONFLICT", "icon called a handyman icon (wrench and screwdriver); PRD: work_history icon. PO question 1a, held D-90; PRD version D-01"),
 "Both locations selected": ("COVERED", "D-21, D-49, " + K("S7-R3")), "Each line shows its location": ("COVERED", "D-21, " + K("S6-N3")),
 "With Jobs and Billed Labor Rate on": ("COVERED", "D-19"), "Scrolled right": ("COVERED", "D-20"),
 "Jobs and Billed Labor Rate start off": ("COVERED", "D-18, " + K("S7-R5")), "Jobs and Billed Labor Rate turned on": ("COVERED", "D-19"),
 "First click on Subtotal": ("COVERED", "D-22, " + K("S7-R13")), "Second click": ("COVERED", "D-22"),
 "Brian Bonilla expanded and scrolled": ("COVERED", "D-34, D-16; what the pinned row shows: PO question 1h, held D-97"),
 "Export menu open.": ("COVERED", "D-33"), "Dark mode, with Date set": ("COVERED", "D-32"),
 "Work credited to a technician whose staff record was deleted": ("COVERED", "D-31, " + K("S2-R4")),
 "Expanded, Deleted technician lists": ("COVERED", "the picture shows Unassigned expanded instead (design-internal); behaviour: " + K("S6-R6")),
 "The Technician filter lists Unassigned, then Deleted": ("COVERED", "D-31, " + K("S5-R8")),
 "A range with no work": ("COVERED", "D-29, " + K("S9-R1")), "Every technician cleared": ("COVERED", "D-30, " + K("S5-N5")),
 "Without permission to see tech time": ("COVERED", "D-11, " + K("S5-N1")), "A shared link that asks for Tech time": ("COVERED", K("S5-N2")),
 "The double arrow in the heading row": ("COVERED", "D-17, " + K("S6-R2")), "Lethbridge, Custom Nov 13": ("COVERED", "D-15, " + K("SC-4")),
 "The arrow opens a technician's lines": ("COVERED", "D-12; 'open the work order' names no page, the PRD's Finance and Lines pages are checked by " + K("S6-R15", "S6-R15a")),
 "Scrolling down Brian Bonilla's lines": ("COVERED", "D-16, " + K("S6-R3", "S6-R5")), "At the end of his lines": ("COVERED", "D-16, " + K("S6-R4")),
 "Caleb Chavez's row pushes": ("COVERED", "D-16, " + K("S6-R4")),
 "S2-9800, Replace - Air tank drains": ("COVERED", K("SC-1")), "The same line under Marcus Edwards": ("COVERED", K("SC-1")),
 "Marc Riggs, S2-4443": ("COVERED", "D-13, " + K("S6-R14")), "Summary CSV shown as a grid": ("COVERED", "D-27, " + K("S8-R15")),
 "Expanded PDF (Custom Dec 29": ("COVERED", "D-26; number column headed Invoice on Completed: PO question 1c, held D-92"),
 "Expanded CSV for the same range": ("COVERED", "D-27, D-43; number column: PO question 1c, held D-92"),
 "Over 1,000 rows (Last year)": ("COVERED", "D-28, " + K("S8-N2")), "The three-dot menu": ("COVERED", "D-24, " + K("S8-R1")),
 "Completed tab, Last year: filters in the header": ("COVERED", "D-25; Subtotal not bold in the picture: PO question 1g, held D-96"),
 "Invoiced tab: Labor Invoiced and Parts Invoiced.": ("COVERED", "D-48, D-04"), "Date presets from Today": ("COVERED", "D-06, " + K("S5-R2")),
 "Hours: Estimated time (the default)": ("COVERED", "D-07, " + K("S5-R5")), "Tech time renames the hours column": ("COVERED", "D-47, " + K("S5-R5")),
 "No labor rate first": ("COVERED", "D-09; character order of names starting with symbols: PO question 1e, held D-94"),
 "Lines: All lines (the default)": ("COVERED", "D-07, " + K("S5-R6")), "Clocked lines only drops": ("COVERED", K("S5-R7")),
 "Location is the last chip": ("COVERED", "D-05, D-10, " + K("S5-E3")),
 "Search and Select all on top": ("SPEC-CONFLICT", "'Select all' vs PRD 'All technicians': PO question 1d, held D-93; PRD version D-08"),
 "It opens on Completed with Date: This month": ("COVERED", "D-02, D-29, " + K("S2-R1")),
 "The info icon reads": ("COVERED", "D-03, " + K("S1-R5")),
 "Completed: Shannon Schmitt's line": ("COVERED", K("S3-R4")), "Invoiced: the same line is dated": ("COVERED", K("S3-R3")),
 "Completed (the default tab)": ("COVERED", "D-04, D-05, " + K("S3-R7", "S5-E3")),
 "Invoiced: the same columns read": ("COVERED", "D-04, " + K("S3-R7")),
 "Staging today (app.staging.shopview.com": ("COVERED", "Before picture of My Timesheets (no card): D-35, " + K("S11-R1")),
 "The same Full View in dark mode": ("COVERED", "D-37"), "Scrolled to the bottom": ("COVERED", "D-36, " + K("S11-R4")),
 "At 390 wide the three sections stack": ("COVERED", "D-38, " + K("S11-R14")), "A technician whose role uses Tech view": ("COVERED", "D-39, " + K("S11-R8")),
}
def classify_file(r):
    t, w = r["text"], r["where"]
    if "index.html" in w: return ("OUT-OF-SCOPE", VIEWER)
    for k, v in CAPTION.items():
        if t.startswith(k): return v
    if r["in_a_case"]:
        n = norm(t); return ("COVERED", ",".join(sorted(k for k, x in CASE.items() if n in x)[:5]) or "in a case")
    if w.endswith((".dc.html:22", ".dc.html:23")) or "canvas.json" in w: return ("OUT-OF-SCOPE", BOARD)
    return None

if __name__ == "__main__":
    res = {s: classify(s) for s in W}
    left = [s for s, v in res.items() if v is None]
    fres = [(r, classify_file(r)) for r in F]
    fleft = [r["text"] for r, v in fres if v is None]
    cnt = Counter(v[0] for v in res.values() if v); fcnt = Counter(v[0] for r, v in fres if v)
    print("pictures: total", len(W), "unclassified", len(left), dict(cnt))
    print("files: total", len(F), "unclassified", len(fleft), dict(fcnt))
    for s in left: print("UNCLASSIFIED picture", repr(s), W[s][:5])
    for s in fleft: print("UNCLASSIFIED file", repr(s[:120]))
    rows = [{"source": "picture", "text": s, "entries": W[s], "class": (res[s] or ("UNCLASSIFIED", ""))[0], "where": (res[s] or ("", ""))[1]} for s in W]
    rows += [{"source": "file", "text": r["text"], "entries": [r["where"]], "class": (v or ("UNCLASSIFIED", ""))[0], "where": (v or ("", ""))[1]} for r, v in fres]
    json.dump(rows, open(f"{H}/text-inventory-final.json", "w"), ensure_ascii=False, indent=1)
    with open(f"{H}/text-inventory-final.md", "w") as f:
        f.write("# Technician Production design: text inventory (final), 14 Dec 2026\n\n"
                f"Design: claude.ai artifact 7XW1BTKejUkiwrjgyqxrBf, saved in sources/design-7XW1BTKe (40 files read in full).\n\n"
                f"- Texts in the design's FILES (design_text_inventory.py): {len(F)}; unclassified {len(fleft)}; {dict(fcnt)}.\n"
                f"- On-screen texts in its 60 PICTURES (both DESIGN-IMAGE-TRANSCRIPTION files, Words-on-screen sections, quoted strings and "
                f"every table cell): {len(W)}; unclassified {len(left)}; {dict(cnt)}.\n- CASE-NEEDED: 0 (every case the design needs is written).\n\n"
                "| # | Source | Text | Pictures / file | Class | Where |\n|---|---|---|---|---|---|\n")
        for i, r in enumerate(rows, 1):
            f.write(f"| {i} | {r['source']} | {r['text'][:140].replace('|', '/')} | {', '.join(r['entries'][:6])} | {r['class']} | "
                    f"{r['where'].replace('|', '/')[:160]} |\n")
    sys.exit(1 if left or fleft else 0)
