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

def fuzzy_ids(t):
    s = norm(t)
    s = re.sub(r"\{…\}|\{\.\.\.\}", "|", s)
    frags = [f.strip(" .,:;·()'\"+?") for f in re.split(r"[|(){}]|\s[-–]\s|: ", s)]
    frags = [f for f in frags if len(f) >= 10]
    hits = []
    for f in sorted(frags, key=len, reverse=True)[:2]:
        hits += [k for k, v in C.items() if f in v]
    return list(dict.fromkeys(hits))[:5]

HIST = r"(changed|removed|deleted|added|created|cancelled|confirmed|corrected|discarded|reversed|saved|placed|received|moved|released|switched|linked|posted|declined|completed|started|stopped|cleared|kept|retried)\b|^Audit Log entry|History|Item removed|PO updated|Line created|Edited item|Removed item|Part placed|Part removed|Part changed|Line deleted|Removed (from|with)|still unreceived|Awaiting|→"
TODAY_W = r"ShopCoach|Labor|Line Builder|Estimated Time|Tech Time|Line Approved|Why are you doing it|What are you doing|Add Deposit|REMIT|SIGNATURE|PRINTED NAME|DATE __|Shop supplies|Fee / Discount|Move (up|down)|Delete Work Order|Edit Delivery Item|Search roles|Choose a template|Custom Role|Role|role|Search (returns|part sales|staff)|No (returns|credits|staff) found|Credit Date|Post Credit|New part sale|Parts role|View Permissions|template|Estimate, \+|Brake inspection|Oil and filter service|Cooling system repair|Air brake chamber|Add Technician|Walk-in, no asset|WORK (PERFORMED|SUMMARY)|Asset on Site|Fleet customer|Sales rep|Contacts \(|← (Customers|Vendors|Work Orders)|No unpaid invoices|No vendors yet|No results match your search|saved\. It is now in every vendor list|Enter a name for the vendor|Reopen Job Line|Complete Job Line|Create Customer Invoice|Customer invoice created|Line in Auth|Lines in Auth|Auth Req|Part(s)? (Requested|Auth To Order|In Stock)$|Order on Parts Tab|Tick the parts and use Order on the Parts tab|Are you sure you want to delete a line that has inspections|Download, email and print|Return saved|Qty To Return|quantity to return|credit memo number|Add at least one part with a quantity\.|Not allowed|Unchanged from today|The other columns are as today|No work orders found\.|Labor Rate|HD Fleet Rate|incoming from a vendor|None incoming|approved, not ordered|Parts to order|Technician completed the job line"
SIM = r"Accounting Hub|Freight account (saved|needed)|Freight Account Needed|Freight Item cleared|Fee Item|Other Vendor Charges account|Choose Freight Account|Choose the (Freight|Other Vendor Charges) account|exports once it is set|Shipping and Freight|QuickBooks export retried|Vendor Charges Account Needed|Shown read-only\.|Nothing here yet\.|^This page$|Schedule timeline|Reports pages|try BP-300|Work orders in progress|Parts need a quote|Parts ready to order|Parts waiting to receive|Purchase orders to receive|Work orders and their parts|only$|all parts permissions|has See Financial Data|has Work Orders|has Accounting|Before Completion is on$|minmax|recvErrTone|' \+|\" \+|\? '|uDelRole|uNoPerm|0\.004|Delete Role|Require (Receiving Parts Before Completion|Picking Inventory Parts) is now$|Require Ordering Parts is now$|Alternate purchase order numbering is now$|The assignee in Tasks is set automatically|Work orders, Schedule, Customers"
def master(t, f):
    if not f.endswith("Main.dc.html") and not f.endswith("sv27-shared.js"): return None
    s = t.strip()
    if re.search(SIM, s): return ("OUT-OF-SCOPE", "prototype simulation, prototype-only page, design note or code fragment (not ShopView text)", "")
    if re.search(TODAY_W, s): return ("PRD:AS-TODAY", "today's screen (work order record, roles, staff, returns, vendors) kept as today; W8 covers what must not change", "")
    ids = fuzzy_ids(s)
    if ids: return ("PRD:" + ",".join(ids), "PRD text (or a run-time piece of a PRD message) found in the PRD; story workers cover it", "")
    if re.search(HIST, s): return ("PRD:S15-R18,S15-R23,S15-R24", "history / audit-log event wording (run-time piece); the PRD says which events are recorded, the story workers for S15 cover them", "")
    return None
