"""Classify every on-screen word of the design (screen-words.json, from the image transcription) and every board caption. Zero rows may stay
unclassified (Rule 124/126). Classes: COVERED (case keys) / DATA / OUT-OF-SCOPE (unchanged app chrome; PRD §2 says only the named screens
change) / SPEC-CONFLICT (divergence register row + PO question) / CASE-NEEDED (design case written; key named)."""
import json, re, html, sys, os
H = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(f"{H}/screen-words.json"))
P = json.load(open(f"{H}/../authoring/proposals.json"))
def norm(s): return re.sub(r"\s+", " ", html.unescape(s).replace("’", "'").replace("**", "")).strip().lower()
CASE = {k: norm(re.sub(r"<[^>]+>", " ", " ".join(v["fields"][f] for f in ("title", "custom_preconds", "custom_steps", "custom_expected")))) for k, v in P.items()}
PEOPLE = r"(Carmen Harv|Leah Mcfar|Lisa Morales|Louis Wilson|Scott Thomas|Scott M|Samantha Butler|Patrick Guerra|Kathryn Tucker|Maria Prince|Haley Fuller|Jeffrey Heath|Jean Smith|David Fuentes|Esther|Kristin)"
DATA = [r"^S2-?\d*", r"\d{3,}", r"^\$", r"^[\d.,%+−\-–— ]+$", r"^\d+(\.\d+)? ?/ ?\d", r"^[A-Z]{1,2}$", r"…", PEOPLE, r"^\W{1,3}$",
        r"^(Mon|Tue|Wed|Thu|Fri|Sat|Sun)", r"^(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)", r"(January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d",
        r"\d{1,2}:\d{2} ?(AM|PM)", r"^\d+ ?(AM|PM)$", r"^\d+ (open|lines?|Lines?)\b", r"^Current · ", r"\bEst\.", r"^Week \d+ of \d+",
        r"(Freightliner|FORD|Ford|Peterbilt|Kenworth|INTERNATIONAL|HINO|XCMG|Jlg|Cummin|Motorhome|Peterbilt)", r"(Tree|Fence|Transport|Farm|Landscapes|Control|Paving|Rentals|Contracting|Recovery|Construction|Freight|Supply|Seed|Care|School|Services|Sod|Trucking|Excavating|Logistics|PLANT|Company|Co\.)",
        r"^(\d+(\.\d+)?h|\d+m)\b", r"^Dec \d", r"^\d+$", r"^[A-Z]{2} [A-Z]"]
# existing ShopView chrome and data columns that this release does not change (PRD §2 names the only screens and parts that change)
CHROME = set(map(norm, """Work Orders|All|Estimates|Completed|Search|Assigned to me|Asset on Site|From maintenance|Create Work Order|On Site|Status|Number|Customer|Asset|Unit|VIN/Serial #|Progress|Service Advisor|Lead Technician|Clocked In|Lines|Maintenance Schedule|Tot|Maintenance S|Approved|Total Price|Created On|--|-|XXXXXXXXXXXXXXXXX|Technician|Unassigned|In Progress|Ready For Review|Waiting On Parts|Assignee…|Assignec|1 Part Waiting|Schedule|Search work orders|Filters|Today|Day|Week|Month|Department|OT|SERVICE|HD Technician|HD Shop Foreman|Heavy Duty Technician|HD Apprentice|Foreman|Not working|Apprentice|School|VIEW OPTIONS|Business Hours|Tech Hours|Capacity Planning|Events|Show Saturday|Show Sunday|M T W T F S S|SCHEDULED|TIME|TECHNICIAN|Work Order Lines|No work-order lines are covered by this shift.|Notes|+ Add Note|TIME LOGGED|Authorized|Single line · Est. 1h 30m|Drag a work order here to assign it|shop heavy|Customer ▲|Maint…|Invoiced|Technician ⌄|Asset on Site ⌄|Close|Undo|Entire work order|Choose lines|Hours|Dashboard|Customers|Parts|Reports|Clock In|Ctrl K|ShopHub|AccountingHub|Settings""".split("|")))

sys.path.insert(0, f"{H}/../authoring")
import wsr_lib as _L
EXISTING = [r"^Move this shift to .+\?$", r"^Move this recurring job to .+\?$", r"^The shift.s time changes from ", r"^Clear .+['’]s scheduled shifts\?$",
            r"has shifts scheduled for this whole work order\. Clearing removes", r"^(Current · )?\d+ open$", r"h assigned / \d+h capacity$",
            r"per tech hours$", r" logged / .+ est\.$", r"^Week \d+ of \d+$", r"lines? · .*Est\.", r"^\d+ Lines$"]
def tmpl_keys(s):
    for t in _L._TEMPL:
        fixed_len = len(re.sub(r"\\(.)", r"\1", t.pattern.strip("^$").replace(".+?", "")))
        if fixed_len >= 10 and t.match(s):
            fixed = [w for w in re.split(r"\.\+\?", t.pattern.strip("^$")) if len(re.sub(r"\\.", "x", w)) > 6]
            fixed = [norm(re.sub(r"\\(.)", r"\1", w)) for w in fixed]
            ks = [k for k, txt in CASE.items() if fixed and all(f in txt for f in fixed)]
            return ",".join(sorted(ks)[:5]) or "PRD template (no case found)"
    return None

def auto(s):
    plain = re.sub(r"\*\*", "", s).strip()
    n = norm(s)
    if not n: return ("DATA", "empty")
    hits = [k for k, t in CASE.items() if n in t]
    if hits: return ("COVERED", ",".join(sorted(hits)[:4]))
    if any(re.search(p, plain) for p in EXISTING): return ("OUT-OF-SCOPE", "existing app message/label with sample data, unchanged by this release")
    k = tmpl_keys(plain)
    if k: return ("COVERED", "PRD message filled with sample data: " + k)
    if n in CHROME: return ("OUT-OF-SCOPE", "unchanged app chrome (PRD §2 scope)")
    for p in DATA:
        if re.search(p, s): return ("DATA", "sample data")
    return None


OOS_MSG = "existing app message or drop-card chrome, unchanged by this release (shown in the Production pictures too or PRD silent); not a new text"
OOS_AH = "AccountingHub / module menu chrome; only its colour changes (S10-08 checks it); the words are unchanged"
MANUAL = {
 "Ten colors plus No color": ("COVERED", "board caption of color-list-10; D-03, S2 cases (10 colors then No color)"),
 "Waiting on approval": ("DATA", "a shop's own color name in the design's sample data"),
 "Road call": ("DATA", "a shop's own color name in the design's sample data"),
 "Closed Top Bus": ("DATA", "sample asset"), "ST-20": ("DATA", "sample unit"), "ST-25": ("DATA", "sample unit"),
 "Saskechewan Crossing": ("DATA", "sample customer"), "Bear Creek": ("DATA", "sample customer"), "Rockland Truck Lines": ("DATA", "sample customer"),
 "Redmond Wrecking": ("DATA", "sample customer"), "Eastern Plains Ag Products": ("DATA", "sample customer"), "Fertile Valley Irrigation": ("DATA", "sample customer"),
 "Michael Ross": ("DATA", "sample person"), "Susan Flores": ("DATA", "sample person"), "ISUZU": ("DATA", "sample asset make"),
 "STAND-BY REQUEST": ("DATA", "sample status / line text"), "zzz": ("DATA", "search text typed in the design; D-24 and D-92 type it"),
 "Scott": ("DATA", "sample first name"), "Kathryn": ("DATA", "sample first name"), "Leah": ("DATA", "sample first name"), "Lisa": ("DATA", "sample first name"),
 "Louis": ("DATA", "sample first name"), "Maria": ("DATA", "sample first name"), "Patrick": ("DATA", "sample first name"), "Samantha": ("DATA", "sample first name"),
 "Scott T.": ("DATA", "sample name"), "Jul 29,": ("DATA", "sample date"), "Jun": ("DATA", "chart month"), "Jul": ("DATA", "chart month"), "Aug": ("DATA", "chart month"),
 "Check the hitch for wear and send photos.": ("DATA", "sample shift note"), "Customer approved up to 2 hours of diagnosis.": ("DATA", "sample shift note"),
 "Leave the trailer in bay 3 when done.": ("DATA", "sample shift note"), "Customer drops the trailer at 7.": ("DATA", "sample shift note"),
 "Keys are in the lockbox by the side door.": ("DATA", "sample shift note"),
 "● Sublet": ("DATA", "shift color field showing a shop's color name"), "● Amber": ("DATA", "shift color field (Production picture, pre-release name)"),
 "● On hold": ("DATA", "shift color field showing a shop's color name"),
 "1.5 / 0h · +1.5h": ("COVERED", "S8-06, D-25 (booked / available · +overage, filled with sample data)"),
 "Lisa Morales has 1 upcoming shift on this work order.": ("COVERED", "D-17, S6 Board View move-shifts cases (PRD template filled with sample data)"),
 "Lisa Morales has 1 upcoming shift on the Schedule for this work order. Shifts that have started or ended stay with Lisa Morales.": ("COVERED", "D-18, S6 List move-shifts cases (PRD template filled with sample data)"),
 "2h unassigned": ("COVERED", "S8-08 (department row, PRD example with sample data)"),
 "S2-16901 lead technician set to Louis Wilson": ("OUT-OF-SCOPE", "existing Board View lead-change toast, unchanged by this release"),
 "S2-19303 · Bear Creek Tree Services": ("COVERED", "Add technician subtitle (number · customer): D-23, S7 dialog cases"),
 "+3 more": ("OUT-OF-SCOPE", "existing Week view overflow label; dragging out of it is S8-19"), "+2 more": ("OUT-OF-SCOPE", "existing Week view overflow label; S8-19"),
 "+6 more": ("OUT-OF-SCOPE", "existing Week view overflow label; S8-19"),
 "Someone else just renamed that color.": ("SPEC-CONFLICT", "PO question 5 (red toast beside M3; PRD: M3 inline only, no feature-specific error wording); held D-93"),
 "Please try again.": ("SPEC-CONFLICT", "PO question 5; held D-93"), "Please try to resolve this.": ("SPEC-CONFLICT", "PO question 5; held D-93"),
 "No technicians match “zzz”": ("SPEC-CONFLICT", "PO question 4 (PRD M22 ends with a full stop); held D-92; PRD version D-24"),
 "Shift scheduled.": ("OUT-OF-SCOPE", OOS_MSG), "Series scheduled.": ("OUT-OF-SCOPE", OOS_MSG), "Shift moved to Tue, Dec 8.": ("OUT-OF-SCOPE", OOS_MSG),
 "Oooops! An error occurred": ("COVERED", "the app's standard error toast; S7-21 (step 2), PRD §8 'standard error toast'"),
 "⚠ 1 conflict": ("OUT-OF-SCOPE", OOS_MSG), "1 shift · 2h": ("OUT-OF-SCOPE", OOS_MSG), "1 shift · 2.5h": ("OUT-OF-SCOPE", OOS_MSG),
 "1 shift · 1.5h": ("OUT-OF-SCOPE", OOS_MSG), "3 shifts · 20.5h": ("OUT-OF-SCOPE", OOS_MSG), "Create 1 shift": ("OUT-OF-SCOPE", OOS_MSG),
 "Create 3 shifts": ("OUT-OF-SCOPE", OOS_MSG), "Full estimate (20.5h)": ("OUT-OF-SCOPE", OOS_MSG),
 "Part of a 2-week job · Week 1 of 2": ("OUT-OF-SCOPE", OOS_MSG),
 "Every day of this job moves with it, including days outside this week. The days themselves do not change.": ("COVERED", "D-21 (existing Reassign series wording, unchanged)"),
 "7% utilized": ("OUT-OF-SCOPE", "existing capacity card; its figure is S8-04"), "TECHNICIANS (11)": ("OUT-OF-SCOPE", "existing capacity card heading; S8-04"),
 "Nothing is free that day. Starts Tue, Dec 8.": ("COVERED", "S8-16 (M18 with a filled-in day)"),
 "ShopHub ⌄": ("OUT-OF-SCOPE", OOS_AH), "Work orders, schedule, customers, parts and shop reporting.": ("OUT-OF-SCOPE", OOS_AH),
 "Invoicing, A/R and A/P, banking, fixed assets, the general ledger.": ("OUT-OF-SCOPE", OOS_AH), "Switch module": ("OUT-OF-SCOPE", OOS_AH), "⌘M": ("OUT-OF-SCOPE", OOS_AH),
 "OVERVIEW": ("OUT-OF-SCOPE", OOS_AH), "Invoices": ("OUT-OF-SCOPE", OOS_AH), "Payments": ("OUT-OF-SCOPE", OOS_AH), "Deposits": ("OUT-OF-SCOPE", OOS_AH),
 "PURCHASES": ("OUT-OF-SCOPE", OOS_AH), "Vendors": ("OUT-OF-SCOPE", OOS_AH), "Bills": ("OUT-OF-SCOPE", OOS_AH), "BANKING": ("OUT-OF-SCOPE", OOS_AH),
 "Transactions": ("OUT-OF-SCOPE", OOS_AH), "Reconciliations": ("OUT-OF-SCOPE", OOS_AH), "CASH ON HAND": ("OUT-OF-SCOPE", OOS_AH),
 "ACCOUNTS PAYABLE": ("OUT-OF-SCOPE", OOS_AH), "NET INCOME (THIS MONTH)": ("OUT-OF-SCOPE", OOS_AH), "Revenue mix": ("OUT-OF-SCOPE", OOS_AH),
 "‹ Back to bills": ("OUT-OF-SCOPE", OOS_AH), "New bill": ("OUT-OF-SCOPE", OOS_AH),
}
# design behaviours that differ from the PRD, found by reading every picture (not single words): each is a register row
EXTRA_CONFLICT = {"Reset Order": "PO question 2 (PRD S2-R9 \"Reset order\"); held D-90; PRD version D-06",
                  "Start Time": "PO question 3 (PRD S8-R9 \"Start time\"); held D-91; PRD version D-26"}

def classify(s):
    if s in EXTRA_CONFLICT: return ("SPEC-CONFLICT", EXTRA_CONFLICT[s])
    if s in MANUAL: return MANUAL[s]
    return auto(s)

if __name__ == "__main__":
    res = {s: classify(s) for s in W}
    left = [s for s, v in res.items() if v is None]
    from collections import Counter
    cnt = Counter(v[0] for v in res.values() if v)
    print("total", len(W), "classified", len(W) - len(left), "unclassified", len(left), dict(cnt))
    for s in left: print("UNCLASSIFIED", repr(s), W[s][:4])
    rows = [{"text": s, "entries": W[s], "class": (res[s] or ("UNCLASSIFIED", ""))[0], "where": (res[s] or ("", ""))[1]} for s in W]
    json.dump(rows, open(f"{H}/text-inventory-final.json", "w"), ensure_ascii=False, indent=1)
    with open(f"{H}/text-inventory-final.md", "w") as f:
        f.write(f"# Design text inventory (final), 14 Dec 2026\n\nEvery distinct quoted on-screen string in the 106 design pictures "
                f"(sources/DESIGN-IMAGE-TRANSCRIPTION-2026-12-14.md, Look lines excluded): {len(W)}. Unclassified: {len(left)}. "
                f"Classes: {dict(cnt)}.\n\n| # | Text | Entries | Class | Where |\n|---|---|---|---|---|\n")
        for i, r in enumerate(rows, 1):
            f.write(f"| {i} | {r['text'].replace('|', '/')} | {', '.join(r['entries'][:6])} | {r['class']} | {r['where'].replace('|', '/')[:120]} |\n")
    sys.exit(1 if left else 0)
