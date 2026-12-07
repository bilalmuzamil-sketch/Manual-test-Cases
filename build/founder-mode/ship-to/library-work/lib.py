"""Shared helpers for the Ship To case library (worker A, 7 Dec 2026).
Each case: steps given as (step text, [results]) pairs so steps and expected blocks always line up."""
ROOT = "Founder Mode (September 2026) > Ship To > "
RUN = "AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026"
H_FAIL = "AUTOMATION: HOLD - a manual tester cannot make the save fail; developer or automated check"
H_SERVER = "AUTOMATION: HOLD - the screen never sends this; only a request from outside the app reaches the refusal"
H_PROD = "AUTOMATION: HOLD - runs on production after the Ship To release, against records made before it"
H_OLD = "AUTOMATION: HOLD - needs an address saved before these checks existed; a tester cannot create one"
H_LOAD = "AUTOMATION: HOLD - a manual tester cannot stop the suggestions from loading; developer or automated check"
H_DATA = "AUTOMATION: HOLD - the data the portal reads is not shown on any screen; developer or automated check"


def HQ(n):
    return f"AUTOMATION: HOLD - waiting on the PO (question {n})"


F = {
    1: "Ship To in New Customer and Edit Customer",
    2: "Default Ship To on the customer page",
    3: "Add Address and Edit Address window",
    4: "Tax on a Ship To address",
    5: "Ship To on the work order and part sale Customer card",
    6: "The Ship To list and copying another customer's address",
    7: "Ship To on the asset",
    8: "Which Ship To a new document starts with",
    9: "Ship To and the document's tax",
    10: "Editing or deleting a saved address that documents use",
    11: "Ship To on printed documents",
    12: "Work Order Log and Sales Tax report",
    13: "QuickBooks sync",
    14: "AccountingHub",
    15: "Customer portal",
    16: "Public API",
    17: "Release day and what must not change",
}
STORY = {1: "SV-13627", 2: "SV-13628", 3: "SV-13629", 4: "SV-13630", 5: "SV-13631", 6: "SV-13632", 7: "SV-13633",
         8: "SV-13634", 9: "SV-13635", 10: "SV-13636", 11: "SV-13637", 12: "SV-13638", 13: "SV-13639",
         14: "SV-13640", 15: "SV-13641"}

# permissions, in the product's own words
CV = "'Customers → View'"
CCE = "'Customers → Create & Edit'"
WV = "'Work orders → View'"
WCE = "'Work orders → Create & Edit'"
PV = "'Part sales → View'"
PCE = "'Part sales → Create & Edit'"
APAR = "'View and Manage AP/AR Data'"
FIN = ("'Invoicing & payments → View'", "'Invoicing & payments → Create & Edit'", "'See Financial Data'")
HIST = "'View History Logs'"
STX = "'App Settings' (to reach Settings → Taxes)"


def signin(*perms, extra=""):
    p = []
    for x in perms:
        p += list(x) if isinstance(x, tuple) else [x]
    s = p[0] if len(p) == 1 else ", ".join(p[:-1]) + " and " + p[-1]
    if extra.startswith(" and ") and len(p) > 1:
        extra = "," + extra
    return f"Sign in as a user whose role has {s}{extra}."


SAME = ("Use the same user and the same location on both sides, and make sure the app's time-zone setting and your computer's "
        "time zone are the same on both sides (and the same as-of date, where one applies).")
SITTING = "Open both sides in the same sitting, side by side, and take screenshots of both."

CASES = []


def C(key, folder, title, pre, steps, refs, auto=RUN, held=False, hold_reason="", basis=None, pictures=None):
    assert len(title) <= 80, (key, len(title), title)
    assert ";" not in title, key
    st = [s for s, _ in steps]
    exp = [{"step": i + 1, "results": r} for i, (_, r) in enumerate(steps)]
    if auto != RUN and not held:
        held = True
    if held and not hold_reason:
        hold_reason = auto.replace("AUTOMATION: HOLD - ", "")
    CASES.append({
        "key": key, "action": "create", "tms_id": None,
        "folder_path": ROOT + F[folder], "title": title,
        "preconditions": pre, "steps": st, "expected": exp,
        "automation": auto, "refs": refs, "pictures": pictures or [],
        "held": held, "hold_reason": hold_reason if held else "",
        "basis": basis or [],
    })


def R(story, *codes, extra=None):
    """refs string like Bill To: 'SV-13627 (S1-R1 S1-N3)'"""
    tick = STORY.get(story, "SV-13430")
    if extra:
        tick = tick + ", " + extra
    return f"{tick} ({' '.join(codes)})"
