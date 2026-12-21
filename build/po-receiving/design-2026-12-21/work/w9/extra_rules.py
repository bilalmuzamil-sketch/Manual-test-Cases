import re, json, os
H = os.path.dirname(__file__)
C = json.load(open(f"{H}/prd-corpus.json"))
def norm(s):
    s = s.replace("\\[", "[").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("**", "")
    return re.sub(r"\s+", " ", s).strip().lower()
SAMPLE = r"(S2-\d+|P2-\d+|I2-\d+|A2-\d+|PUR-\d+|\b\d{5}(-[AC]\d)?\b|\$[\d,]+\.\d\d|\b\d+\b|\([A-Z]{1,4}-\d+\)|[A-Z]{2,4}-\d+|Dana Wells|Sam Kerr|Priya Rao|Morgan Bell|Napa|Northline|Valley Diesel|Prairie Freight Lines|Cascade Carriers|Foothills Hauling|Calgary (North|South))"
def template_ids(t):
    frags = [f.strip(" .,:·()") for f in re.split(SAMPLE, t) if f and len(f.strip(" .,:·()")) >= 14]
    frags = [f for f in frags if not re.fullmatch(SAMPLE, f)]
    if not frags: return []
    best = max(frags, key=len)
    nb = norm(best)
    return [k for k, v in C.items() if nb in v][:5]
TODAY_FILES = r"Flow1[3-6]-\d+|Flow10-[1236]\b|Flow18-[1-5]\b|Flow14-[1-3]\b|Flow15-1"
def extra(t, f, r):
    s = t.strip()
    if re.search(r"is now (on|off)\.", s): return ("SPEC-CONFLICT", "design-only confirmation line on a settings switch (W9-Q17)", "D-22")
    if s == "Enter a description, quantity and a sell price or cost first.": return ("SPEC-CONFLICT", "design-only field message (W9-Q19)", "D-24")
    if re.search(r"[A-Za-z' ]+\((S2|P2|I2)-\d+\)$|^\([A-Z]{1,4}-\d+\) |^\(-\) |^[A-Z]{2,4}-\d+ [·] |^[A-Z]{2,4}-\d+ [A-Z][a-z]|^Started: |^Bin \d|^Inventory Qty: |^Dec \d+, 2026|^\d{2}/\d{2}/2026|^Delivery: |^: HELD|Calgary (North|South)|^\d+ [A-Z][a-z]+ (Street|Trail|Road|Avenue)|^Unit \d|^Contact: |^Phone: |^VIN|^Unit #|^Authorizer|^Total Hours|^Progress \d|^(Work Order|Purchase Order|Vendor Invoice) (S2|I2|P2|\d)|^Tech View · |^History: |^\d+ parts? · \d+ POs?$|^Showing \d+ of \d+|^Received \d+ units? on vendor invoice|^Added to PO: (Inventory|S2-\d+)$|^(Fixed (Labor|Line Total)) \$|^Total( restocking fee)?: \$", s):
        return ("DATA", "sample record, number, date or event row", "")
    if re.search(TODAY_FILES, f):
        return ("PRD:AS-TODAY", "today's screen copied from staging (kept as today); W8 covers what must not change", "")
    if len(s) > 55 and (re.search(r"z25|Reached by|as today|as in ShopView|Engineering to confirm|^\d[a-z]?\. |^[A-F]\d?\. |\bshows?\b.*\bwhen\b|: the |, so |Only before", s) or s.endswith(".") and re.search(r"\b(staff|the user|you|click|opens|stays|shows)\b", s, re.I)):
        ids = template_ids(s)
        return ("OUT-OF-SCOPE", "design annotation (board note), read in full; behaviour it describes is in the PRD" + (f" ({', '.join(ids)})" if ids else "") + "; any difference is in the register", "")
    ids = template_ids(s)
    if ids:
        return ("PRD:" + ",".join(ids), "PRD template with sample values filled in; story workers cover it", "")
    return None
