# W9 design-case helpers (PO and Receiving). Drafts only; nothing is written to any system.
import re
SP = "build/po-receiving/design-2026-12-21/shots/"
TICKET = {1:"SV-13715",2:"SV-13716",3:"SV-6941",4:"SV-13717",5:"SV-13718",6:"SV-13719",7:"SV-13720",8:"SV-13721",
          9:"SV-13722",10:"SV-13723",11:"SV-13724",12:"SV-13725",13:"SV-13726",14:"SV-13727",15:"SV-13728",
          16:"SV-13729",17:"SV-13730",18:"SV-13731",19:"SV-13732"}
FOLDER = "PO and Receiving > Design — how it looks"
AUTO_RUN = "AUTOMATION: Not available on Build to test Yet - Last checked 12/21/2026"
ROLE = 'Sign in as a user whose role has "Vendor and order management › Create & Edit" and "See Financial Data" at the location.'
LOC = "Work at one location for every step of this test."
SCREEN = "Use a desktop browser window 1440 pixels wide, at 100% browser zoom."
ORDER_ON = 'Make sure Settings → Work Orders → "Require Ordering Parts" is on.'
ORDER_OFF = 'Make sure Settings → Work Orders → "Require Ordering Parts" is off.'

def refs_for(basis):
    by = {}
    for b in basis:
        m = re.match(r"S(\d+)-", b)
        if m: by.setdefault(int(m.group(1)), []).append(b)
    return "; ".join(f"{TICKET[s]} ({', '.join(v)})" for s, v in sorted(by.items()))

def vendor(k, n="Vendor"):
    return f'Have a vendor created for this test, "{k} {n}".'

def wo_part(k, part="Hose", pn=None, qty=1, cost="10.00", sell="25.00", v="Vendor", state="on an approved job line, not yet ordered", wo="WO"):
    pn = pn or f"{k}-{part[:3].upper()}"
    return (f'Have a work order created for this test, "{k} {wo}", holding the part "{k} {part}" '
            f'(part number {pn}, quantity {qty}, cost ${cost}, sell price ${sell}) from the vendor "{k} {v}", {state}.')

CASES = []
def C(key, title, basis, pics, pre, steps, results, held=None, no_manual=False, auto=None):
    assert len(steps) == len(results), key
    d = {"key": key, "action": "create", "tms_id": None, "folder_path": FOLDER, "title": title,
         "preconditions": pre, "steps": steps,
         "expected": [{"step": i + 1, "results": r} for i, r in enumerate(results)],
         "automation": auto or (f"AUTOMATION: HOLD - waiting on the PO (question {held})" if held else AUTO_RUN),
         "refs": refs_for(basis), "pictures": [SP + p for p in pics], "held": bool(held),
         "hold_reason": (f"Design version of a design-vs-PRD difference; released or removed the day the PO answers {held}." if held else ""),
         "basis": basis, "no_manual": no_manual}
    CASES.append(d)
    return d
