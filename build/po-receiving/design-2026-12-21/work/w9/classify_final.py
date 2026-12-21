# Final classification of every TEXT-INVENTORY row (W9, 21 Dec 2026). Order: pass-1 (DATA / design-tool files) ->
# SPEC-CONFLICT text overrides -> prototype/data/caption/aria rules -> design-vs-PRD category -> PRD substring hits ->
# CASE-NEEDED keyword map -> annotation patterns -> manual overrides. Zero rows may stay unclassified.
import json, re, sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from rules import base_rules
from manual_overrides import MANUAL
from extra_rules import extra, master, fuzzy_ids

H = os.path.dirname(__file__)
P = json.load(open(f"{H}/pass1.json"))
DVP = json.load(open(f"{H}/../design-vs-prd-final.json"))
DCAT = {r["t"].strip(): r for r in DVP["design_rows"]}
DRAFT = {c["key"]: c for c in json.load(open("/home/user/Manual-test-Cases/build/po-receiving/drafts/DRAFTS-W9-2026-12-21.json"))["cases"]}

# --- SPEC-CONFLICT overrides (register ids) ---
SC = [
    (r"Try again\.?$|Try again or keep editing\.|Try Again$", "D-01", "message ends with \"Try again.\"; PRD v0.81 uses a Try Again button (W9-Q1)"),
    (r"^This part number already exists\.$", "D-02", "Add Part shows it without the number and location; matches S14-R9 only on the Part Numbers window (W9-Q2)"),
    (r"^Location shares above the printed total$", "D-04", "PRD tooltip word is \"Over the printed total\" (W9-Q3)"),
    (r"^Group By$", "D-05", "chip text while Work Order is chosen; PRD \"Group By: Work Order\" (W9-Q4)"),
    (r"^Save them to update the work orders, or keep editing\.$", "D-06", "design-only subtitle on the unsaved-changes window (W9-Q5)"),
    (r"^You have unsaved changes on \d+ lines$", "D-09", "title without full stop (W9-Q5)"),
    (r"^Still needed: Vendor|^Choose a vendor from the list\.$|^Description is required\.?$|^Part number is required$|^Quantity must be above 0\.$|^Sell price is required$|^Cost and sell price must be numbers of 0 or more\.$|^Add at least one part\.$|^Choose a destination from the list\.$", "D-13", "Quick Receive tooltip wording differs from S6-R46/S6-R38 (W9-Q9)"),
    (r"^Use alternate PO numbering$", "D-14", "PRD label \"Alternate purchase order numbering\" (W9-Q10)"),
    (r"^PO Missing Vendor Created Created By$|^Missing$|^Created$", "D-15", "Drafts window columns differ from S3-R15 (W9-Q11)"),
    (r"^Receive parts$", "D-16", "design-only section heading in lower case (W9-Q12)"),
    (r"^Part Number Description Destination PO Cost Sell Qty Ordered Qty Received Total", "D-17", "Destination and PO columns; S6-R26 says no destination column (W9-Q13)"),
    (r"^Require Ordering Parts is now (on|off)\.$|^Alternate (purchase order|PO) numbering is now (on|off)\.$|is now (on|off)\.$", "D-22", "design-only confirmation line on a settings switch (W9-Q17)"),
    (r"^New$|^Receive Parts New$", "D-23", "blue New pill: design marker vs no release badges (W9-Q18)"),
    (r"^Choose a destination\.$|^Enter a description\.$|^Enter a quantity of 1 or more\.$|^Enter the sell price as a number\.$|^Enter the cost as a number\.$|^Choose a vendor first\.$", "D-24", "design-only field message; PRD uses the \"Still needed\" tooltip (W9-Q19)"),
    (r"[Vv]endor invoice total|Vendor total not entered|^Totals match|^Vendor [Dd]iscount$|Enter the total and freight as numbers|accepted from the suggested total|Vendor collected|Vendor has not yet confirmed|No active follow-ups|Vendor authorized keeping|Another agreed resolution|^No grouping$|^Most parts$|^Fewest parts$|^Recently modified$|^Receive into bin$|^Status changed by hand$|accepted the cancellation|^Tick parts first\.$", "D-25", "leftover text in the master code that no board shows (W9-Q20)"),
]
# --- CASE-NEEDED keyword map -> design case keys ---
CN = [
    (r"^(Work Order Part Number|PO Cost|Sell Price Margin|Margin|Sell Price)$", "PR-D-05"),
    (r"^(Status PO PO Created Cost|PO Created|Status)$", "PR-D-08"),
    (r"^(PO Bin Location|Min Max Cost|Bin Location|Total Qty|Order Qty|Min|Max)$", "PR-D-07"),
    (r"Clear selection|selected$|in collapsed groups|^Select all|Select all tasks|On this task", "PR-D-23"),
    (r"^Select\b", "PR-D-24"),
    (r"^Unsaved$", "PR-D-25"),
    (r"^No changes to save\.$|^Still needed: ", "PR-D-26"),
    (r"^Expand All$|^Collapse All$|^Expand or collapse|^Collapse All lines$", "PR-D-12"),
    (r"^\+ Add Part$", "PR-D-30"),
    (r"^(Category|Sell price|More options|Remove Part|Inventory Add to stock, no work order|Work orders and part sales|For Inventory|Save Part|New Part Request|Source|Part number|Description|Qty)$", "PR-D-31"),
    (r"^(Discard Part|The details you entered will be lost\.)$", "PR-D-56"),
    (r"^Drafts|^Purchase orders that are missing|^Open PO$", "PR-D-32"),
    (r"^(Vendor Invoice # \*|Invoice Date \*|Receive Parts( \(\d+\))?|\+ Add Vendor Charge|Remove vendor charge|Vendor charge name|Vendor charge amount|Check this against the total on the vendor invoice\.|Subtotal|Tax|Total|To enter a discount, type a negative amount\.|\+ Add Freight|Note)$", "PR-D-34"),
    (r"^(Date Ordered|Ordered By|Vendor\(s\)|Work Order Number|Purchase Order Details|Core OK · returned|Core NOT OK · charged|Follows the part's quantity · OK · returned|Core OK · returned Core NOT OK · charged|Core charge for .*)$", "PR-D-79"),
    (r"^Cost missing$", "PR-D-38"),
    (r"Record Carrier Invoice|^Carrier$|^Save Carrier Invoice$", "PR-D-39"),
    (r"^Quick Receive$", "PR-D-40"),
    (r"^(Remove part|Part Number Description Destination Qty|Part Number Description Destination Cost Sell Price Qty Total)$", "PR-D-41"),
    (r"^(Please add parts to order|Core Charge|Manufacturer|Choose vendor)$", "PR-D-42"),
    (r"^(Part Qty Status|Ordered|Received|Cancelled|Outstanding|State|Expand All Rows|Collapse All Rows|Event User Line Details Date Time|History)$", "PR-D-43"),
    (r"^No part lines on this PO yet\.$", "PR-D-44"),
    (r"^(Delete PO|Remove Item|Cancel)$", "PR-D-55"),
    (r"^(Columns|Purchase Order Number|Order Status|Created On|Total Cost|Actions)$", "PR-D-20"),
    (r"^(Purchase Order Log|Event User PO Details Date Time|Audit Log)$", "PR-D-46"),
    (r"^(All Pending/Held Unpaid Partial Paid|All Needs Export Review QB Unexported|Posted QB Unexported|All Needs Export Review|Invoice Number|Vendor Name|Date Received|Due Date|Received By|Paid|Unpaid|Partial|Pending/Held)$", "PR-D-47"),
    (r"^Needs Export Review$|^Line cost missing$", "PR-D-49"),
    (r"^(Vendor invoice details|Vendor Invoice History|Who Event Date Time|Saved with the receipt|Create Return|Create Credit|Edit Vendor Invoice|Date received|Ordered by|Received by|Other vendor charge|Tax left blank|Number Type Total Status|Line Cost Note row under the line)$", "PR-D-50"),
    (r"^(Set as Current|Add Number|Part Numbers|Number Status|Alternate or superseded part number|Current|Number)$|^Also: ", "PR-D-51"),
    (r"^Look up a part at another location$|^Part Numbers Looked Up At Total Qty$|^Looked Up At$|^Part history$", "PR-D-52"),
    (r"^Require (Ordering Parts|Receiving Parts Before Completion|Picking Inventory Parts)$|^Alternate purchase order numbering$", "PR-D-53"),
    (r"^Undo Placement$", "PR-D-54"),
    (r"(parts? waiting)$|^Waiting On Parts$", "PR-D-57"),
    (r"^(Freight reviewed\.|Mark Reviewed|Needs Freight Review|Edit Freight)$", "PR-D-78"),
    (r"^Assignee(: .*)?$|^Unassigned$", "PR-D-21"),
    (r"^Group By: Vendor$|^Group By: Work Order$", "PR-D-22"),
    (r"^Tasks$", "PR-D-01"),
    (r"^(Requested|Auth To Order|Inventory|Receive)( \d+)?$", "PR-D-02"),
    (r"^\d+ remaining$|^\d+ of \d+ received$", "PR-D-28"),
    (r"^Dismiss$", None),
]
AS_TODAY = r"^(Build Lines|Requested At|Parts totals|Number Status Total Price Created On|Net 15|Net 45|GST \(5%\)|HST \(13%\)|Telephone|Email|Address 1|Address 2|City|State/Province|Zip/Postal Code|Name ▲)$"
BULK = r"^(Receive This PO \(\d+\)|Part Number Description Qty Cost Sell|COST TOTAL|PARTS SELECTED|POS SELECTED|Receive Selected( \(\d+\))?)$"

def classify(r):
    t = r["text"].strip(); f = r["file"]
    if str(r["i"]) in MANUAL or r["i"] in MANUAL:
        return MANUAL.get(r["i"], MANUAL.get(str(r["i"])))
    if r["cls"] in ("DATA", "OUT-OF-SCOPE"):
        return (r["cls"], r["why"], "")
    for pat, did, why in SC:
        if re.search(pat, t):
            return ("SPEC-CONFLICT", why, did)
    br = base_rules(t, f)
    if br:
        c, why = br
        if c in ("OUT-OF-SCOPE", "DATA"):
            return (c, why, "")
        if c == "CAPTION":
            if r["cited"]:
                return ("PRD:" + ",".join(r["cited"][:5]), "board caption (design annotation) restating the PRD requirement(s) it cites; read in full, differences it states are in the register", "")
            return ("OUT-OF-SCOPE", "board caption or board title (design annotation, not ShopView text); read in full, differences it states are in the register", "")
        if c == "ARIA":
            if re.match(r"^(Cost|Qty|Order qty|Sell price|Vendor|Description|Part number|Qty Received|Core) for ", t):
                return ("OUT-OF-SCOPE", "screen-reader name of a text box (not shown on screen); the box itself is checked in the look cases", "")
            amap = [("Select", "PR-D-24"), ("Expand", "PR-D-12"), ("Sort by", "PR-D-14"), ("Remove", "PR-D-41"), ("Receive", "PR-D-34"), ("Open", "PR-D-10"), ("Actions for", "PR-D-48")]
            key = next((kk for pre, kk in amap if t.startswith(pre)), "PR-D-24")
            return ("CASE-NEEDED", "hover name of a row icon or button; checked in the look case that drives that row", key)
    if re.search(AS_TODAY, t):
        return ("PRD:AS-TODAY", "today's screen kept as today (PRD \"as today\"); W8 \"What must not change\" covers it", "")
    if re.search(BULK, t):
        return ("PRD:S6-R25", "today's bulk receive page as SV-14242 updates it (S6-R25)", "")
    dc = DCAT.get(t)
    if dc:
        cl = dc["cls"]
        if cl.startswith("DATA"):
            return ("DATA", "sample data (design-vs-PRD category)", "")
        if cl.startswith("SHELL"):
            return ("OUT-OF-SCOPE", "page frame or prototype bar", "")
        if cl.startswith("TODAY") or cl.startswith("AS-TODAY"):
            return ("PRD:AS-TODAY", "today's screen kept as today (" + cl[:40] + "); W8 covers it", "")
    for pat, key in CN:
        if re.search(pat, t):
            if key is None:
                return ("OUT-OF-SCOPE", "prototype note close button", "")
            return ("CASE-NEEDED", "design label or look checked in a Design case", key)
    if r["ids"]:
        return ("PRD:" + ",".join(r["ids"][:5]), "the PRD states this text; the story workers cover those requirement ids", "")
    if r["cited"]:
        return ("PRD:" + ",".join(r["cited"][:5]), "design annotation citing the PRD requirement(s)", "")
    x = extra(t, f, r) or master(t, f)
    if x: return x
    ids = fuzzy_ids(t)
    if ids: return ("PRD:" + ",".join(ids), "PRD text found in the PRD (fuzzy match on its longest piece); story workers cover it", "")
    return None

out = []; left = []
for r in P:
    c = classify(r)
    if not c:
        left.append(r); continue
    cls, why, ref = c
    row = {"i": r["i"], "text": r["text"], "file": r["file"], "line": r["line"], "class": cls, "why": why}
    if cls == "SPEC-CONFLICT": row["register"] = ref
    if cls == "CASE-NEEDED":
        row["case"] = ref
        assert ref in DRAFT or ref in ("PR-D-78", "PR-D-79"), ref
    out.append(row)
if "--left" in sys.argv:
    for r in left: print(r["i"], r["file"].split("/")[-1], r["line"], repr(r["text"][:140]), r["dcat"])
    print("LEFT", len(left)); sys.exit(0)
assert not left, f"{len(left)} unclassified"
cnt = collections.Counter(x["class"].split(":")[0] if x["class"].startswith("PRD:") is False else "PRD" for x in out)
json.dump({"made": "2026-12-21", "by": "W9 design worker", "source": "design-2026-12-21/TEXT-INVENTORY.json (3,042 rows)",
           "classes": "DATA / PRD:<ids> / OUT-OF-SCOPE / SPEC-CONFLICT (register id) / CASE-NEEDED (design case key)",
           "counts": dict(cnt), "unclassified": 0, "rows": out},
          open(f"{H}/../../TEXT-INVENTORY-CLASSIFIED.json", "w"), indent=1, ensure_ascii=False)
print(dict(cnt), "total", len(out))
