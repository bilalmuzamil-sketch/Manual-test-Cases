"""Work Order / Scheduler Relationship (epic SV-13008) - case model, checks and TMS rendering (14 Dec 2026).

Source of every expected result: PRD "Work Order / Scheduler Relationship", Confluence 826802177, v18 (14 Dec 2026, Chris Ward; v16 until
14 Dec 2026), saved in sources/CONFLUENCE-826802177-v18-read-2026-12-14.md (Rules 57, 113). The QA lead chose "No" to the quotes block for this suite
(14 Dec 2026, Rule 117 sixteenth amendment): the Expected Result ends with a blank line and the AUTOMATION line only; design pictures are
attached; the References field holds the ticket and the PRD requirement codes. Item 6 of that amendment: the basis of every result stays
in this library - each case lists its PRD codes (checked to exist), and every quoted on-screen text in a step or result is checked word for
word against the PRD (a [bracketed] word in the PRD is free) or, for design cases, against the design package's own text.

Case shape (Rule 117 fourteenth to seventeenth amendments): plain title (design cases start "Design: "); plain precondition bullets with
per-case record names ("WSR-S1-3 Customer": write "§" in the source, C() puts the case's prefix there); the sign-in line names the exact
permissions in the PRD's words; numbered steps, one UI action each (Rule 135); one "Step N:" result block per step."""
import os, re, html, json
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(D)
PRD_FILE = f"{P}/sources/CONFLUENCE-826802177-v18-read-2026-12-14.md"   # v18 (14 Dec 2026, Chris Ward: QA answers); v16 copy kept beside it
PRD_MD = open(PRD_FILE).read().split("## 9. Change Log")[0]
EPIC = "SV-13008"
TODAY = "12/14/2026"
MARKER = f"AUTOMATION: Not available on Build to test Yet - Last checked {TODAY}"   # Rule 69: no QA branch exists for SV-13008 yet
def HOLD(reason): return "AUTOMATION: HOLD - " + reason
def PO_HOLD(n): return HOLD(f"waiting on the PO (question {n})")
PRE_REL = HOLD("needs a screenshot taken on staging before the feature is deployed to staging; run on staging after it is deployed")
STORY_TICKET = {1: "SV-13651", 2: "SV-13652", 3: "SV-13653", 4: "SV-13654", 5: "SV-13655", 6: "SV-13656", 7: "SV-13657",
                8: "SV-13658", 9: "SV-13659", 10: "SV-13660"}
STORY_NAME = {1: "Work order colors on the List", 2: "Change color: pick, rename, order", 3: "Color column and sort",
              4: "Board View and Tech View", 5: "Schedule: Sync colors with work orders", 6: "Lead technician both ways",
              7: "Add technician", 8: "Schedule improvements", 9: "Dark mode", 10: "Release day"}


def ws(s): return re.sub(r"\s+", " ", html.unescape(s)).strip()


def _plain(md):
    t = md.replace("\\", "").replace("**", "")
    t = re.sub(r"\[([^\]]*)\]\((https?:[^)]*)\)", r"\1", t)
    t = re.sub(r"(?<![\w*])\*(\S[^*]*?)\*(?![\w*])", r"\1", t)
    return t


PRD_TXT = _plain(PRD_MD)
PRDW = ws(PRD_TXT.replace("|", " "))

# ---- requirement codes ---------------------------------------------------------------------------------------------------------
CODE = {}
for line in PRD_TXT.split("\n"):
    m = re.match(r"^\s*-\s*(S\d+-[RNE]\d+[a-z]?):\s*(.*)$", line)
    if m and m.group(1) not in CODE: CODE[m.group(1)] = m.group(2).strip()
if len(CODE) != 166: raise SystemExit(f"PRD copy has {len(CODE)} requirement codes; this library was written for 166 (PRD v18, 14 Dec 2026)")

# ---- §8 messages ---------------------------------------------------------------------------------------------------------------
MSGS = {}
for line in PRD_MD.split("## 8. User Feedback Summary")[1].split("\n"):
    m = re.match(r"^\|\s*(M\d+)\s*\|(.*)$", line)
    if m:
        cells = [ws(_plain(x)) for x in m.group(2).strip().strip("|").split("|")]
        MSGS[m.group(1)] = cells          # trigger, message, behavior
if len(MSGS) != 24: raise SystemExit(f"§8 has {len(MSGS)} messages; expected 24")

# ---- named PRD items without a code (each covered by a case or listed in NOT_TESTABLE with the reason) --------------------------
NAMED = {}
def _n(key, start):
    i = PRDW.find(start)
    if i < 0: raise KeyError(start)
    NAMED[key] = PRDW[i:i + 160]
for k, s in [("EH-S2-1", "If saving the color fails"), ("EH-S2-2", "If saving the order fails"), ("EH-S2-3", "If saving a name fails"),
             ("EH-S5-1", "If the setting cannot be saved"), ("EH-S5-2", "If recoloring a shift fails after"),
             ("EH-S5-3", "If the setting cannot be read"), ("EH-S6-1", "If the lead change fails"),
             ("EH-S6-2", "If moving shifts fails on the List"), ("EH-S6-3", "If moving shifts fails on the work order screen"),
             ("EH-S7-1", "If technicians cannot load"), ("EH-S7-2", "One save adds every picked technician"),
             ("EH-S8-1", "If saving a note fails"),
             ("KD-PERM", "Permissions. No new permission is introduced."), ("KD-HISTORY", "A color change, a rename and a reorder record no"),
             ("KD-NOBACKFILL", "The work order owns its color; it starts with No color"), ("KD-NOPHONE", "v1 is desktop and tablet web only."),
             ("T-WHOLE", "Whole-work-order shift → a shift that covers the whole work order"),
             ("CC-LIST", "List row: a 4px stripe"), ("CC-TECH", "Tech View row: the same stripe"), ("CC-BOARD", "Board View card: a 4px stripe"),
             ("CC-NOSHIFT", "No color shift: the plain surface"), ("CC-NOROW", "No color row or card: no stripe and no tint."),
             ("CC-WARN", "Over-booked warning tone: #b54708"),
             ("AH-1", "Nothing ShopView sends to AccountingHub changes"), ("AH-2", "The light-mode color values in §2 Color codes are shared"),
             ("AH-3", "In dark mode, AccountingHub's surfaces"),
             ("OOS-DOCS", "Color on estimates, invoices, the customer portal and reports. None of them change."),
             ("OOS-NOFILTER", "Color sort is on the List only. There is no color filter."),
             ("UFS-TITLE", "Buttons are listed as written; they render in Title Case"),
             ("BC-STAY", "Status colors, line assignment rules and logged time stay as they are."),
             ("JTBD-1", "see the same color on the work order on the List, Board View, Tech View and the Schedule"),
             ("OOS-WOSCREEN", "Color on the work order screen, Print Work Order and the Schedule sidebar's work order card.")]:
    _n(k, s)
COLORS = ["Blue", "Green", "Red", "Yellow", "Purple", "Orange", "Pink", "Gray", "Brown", "Light Blue"]
COLOR_ROW = {}
for line in PRD_MD.split("\n"):
    m = re.match(r"^\|\s*(Blue|Green|Red|Yellow|Purple|Orange|Pink|Gray|Brown|Light Blue|No color)\s*\|(.*)$", line)
    if m: COLOR_ROW[m.group(1)] = [ws(x) for x in m.group(2).strip().strip("|").split("|")]
if len(COLOR_ROW) != 11: raise SystemExit("color table rows")
for c in COLOR_ROW: NAMED["CC-" + c.upper().replace(" ", "")] = "Color codes row " + c

# PRD items no manual case can check, each with its reason (the build check of these goes to the developers / automation owner)
NOT_TESTABLE = {
    "S5-R3": None,   # placeholder removed below if covered
}
NOT_TESTABLE.clear()

# ---- design text (filled by cases_design via load_design_text) ------------------------------------------------------------------
DESIGN_TEXT = ""
def load_design_text():
    global DESIGN_TEXT
    parts = []
    proj = f"{P}/sources/design-UzkFwP41/project"
    if os.path.isdir(proj):
        for fn in sorted(os.listdir(proj)):
            if fn.endswith(".dc.html") or fn == "canvas.json":
                s = open(os.path.join(proj, fn), encoding="utf-8", errors="ignore").read()
                s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s)
                parts.append(ws(re.sub(r"<[^>]+>", " ", s)))
    for fn in ("DESIGN-IMAGE-TRANSCRIPTION-2026-12-14.md", "design-figures-2026-12-14.json"):
        f = f"{P}/sources/{fn}"
        if os.path.exists(f): parts.append(ws(open(f).read()))
    DESIGN_TEXT = " ".join(parts)
    return DESIGN_TEXT

# App labels taken from the build's own wording in our earlier suites (Rule 57: from the build we take on-screen labels only).
APP_LABELS = {"Board View", "Tech View", "List", "All", "Schedule", "View options", "Filter & display", "Entire work order", "Choose lines",
              "Hours", "Create", "Keep shifts", "Clear shifts", "Cancel", "Save", "Day", "Week", "Month", "Today", "Search",
              "Column Selection", "Lead Technician", "Unassigned", "Undo", "Retry", "Sort By",
              "Reset Order"}   # Reset Order: PO answer Q2 (a), Chris Ward 14 Dec 2026 - the PRD's "Reset order" renders in Title Case (UFS-TITLE)
APP_LABEL_PAT = [r"Clear .+['’]s scheduled shifts\?"]   # the clear-shifts prompt of WO Board (PRD 845185030 S4-R22), "today's clear-shifts prompt"

CASES = []
KEYS = set()


def C(key, sec, title, pre, steps, res, codes, marker=MARKER, pics=None, held=False, design=False, ticket=None, also=None):
    if key in KEYS: raise SystemExit(f"duplicate key {key}")
    KEYS.add(key)
    st = re.match(r"S(\d+)-", key)
    pref = "WSR-" + re.sub(r"-0*(\d)", r"-\1", key, count=1)
    f = lambda s: s.replace("§", pref)
    CASES.append(dict(key=key, sec=sec, title=f(title), pre=[f(x) for x in pre], steps=[f(x) for x in steps],
                      res=[[f(b) for b in r] for r in res], codes=list(codes), marker=marker, pics=list(pics or []), held=held,
                      design=design, ticket=ticket, also=list(also or [])))


def refs(c):
    t = set()
    for x in c["codes"]:
        m = re.match(r"(?:EH-)?S(\d+)-", x)
        if m: t.add(STORY_TICKET[int(m.group(1))])
    if c["ticket"]: t.update(c["ticket"] if isinstance(c["ticket"], list) else [c["ticket"]])
    t.update(c["also"])
    codes = [x for x in c["codes"] if x in CODE or x in NAMED or x in MSGS]
    return ", ".join(sorted(t, key=lambda s: int(s.split("-")[1])) + codes)


# ---- checks ----------------------------------------------------------------------------------------------------------------------
_TEMPL = []
for q in re.findall(r'"([^"]{3,})"|“([^”]{3,})”', PRD_TXT):
    s = ws(q[0] or q[1])
    if "[" in s:
        _TEMPL.append(re.compile("^" + re.sub(r"\\\[[^\]]*\\\]", ".+?", re.escape(s)) + "$"))


def quoted_ok(s, design):
    s = ws(s)
    if s.startswith("WSR-") or s in APP_LABELS or s in COLORS or s == "No color": return True
    if any(re.fullmatch(p, s) for p in APP_LABEL_PAT): return True
    if s in PRDW: return True
    if any(t.match(s) for t in _TEMPL): return True
    if design and DESIGN_TEXT and s in DESIGN_TEXT: return True
    # a PRD template's fixed part followed by a filled-in example, e.g. "Added WSR-S7-1 Tech A to 2 lines."
    return False


def check(c):
    p, k = [], c["key"]
    if len(c["title"]) > 80 or ";" in c["title"]: p.append(f"{k}: title too long or has a semicolon ({len(c['title'])})")
    if c["design"] and not c["title"].startswith("Design: "): p.append(f"{k}: design case title must start 'Design: '")
    if len(c["steps"]) != len(c["res"]): p.append(f"{k}: {len(c['steps'])} steps but {len(c['res'])} result blocks")
    for i, r in enumerate(c["res"]):
        if not r: p.append(f"{k}: step {i+1} has no result")
    for s in c["steps"]:
        if re.search(r"\b(and then|, then)\b", s) or re.search(r"\band (click|type|pick|drag|open|choose|press|select)\b", s, re.I):
            p.append(f"{k}: step with two actions: {s[:90]}")
    allt = c["pre"] + c["steps"] + [b for r in c["res"] for b in r]
    for t in allt:
        if re.search(r"[<>{}]", t): p.append(f"{k}: angle bracket or brace in tester text: {t[:80]}")
        if re.search(r"\b(S\d{1,2}-[RNE]\d+|M\d{1,2})\b", t.replace("WSR-", "")): p.append(f"{k}: PRD code in tester text: {t[:80]}")
        if re.search(r"mark (the|this) test Blocked|setup not done|ask your QA lead", t, re.I): p.append(f"{k}: forbidden line {t[:60]}")
        if "§" in t: p.append(f"{k}: unreplaced §")
    for t in c["steps"] + [b for r in c["res"] for b in r]:
        for q in re.findall(r'"([^"]+)"', t):
            if not quoted_ok(q, c["design"]): p.append(f"{k}: quoted text not word for word in the PRD{' or design' if c['design'] else ''}: {q!r}")
    for x in c["codes"]:
        if x not in CODE and x not in NAMED and x not in MSGS and not x.startswith("SV-") and not x.startswith("DD-"):
            p.append(f"{k}: unknown basis code {x}")
    if not c["codes"]: p.append(f"{k}: no basis code")
    if not c["pre"] or not c["pre"][0].startswith("Sign in as "): p.append(f"{k}: preconditions must open with the sign-in line")
    if not c["marker"].startswith("AUTOMATION: "): p.append(f"{k}: marker")
    return p


# ---- render ----------------------------------------------------------------------------------------------------------------------
e = lambda s: html.escape(s or "", quote=False)


def draft(c, folder_path):
    return {"key": c["key"], "action": "create", "folder_path": folder_path, "title": c["title"], "preconditions": c["pre"],
            "steps": c["steps"], "expected": [{"step": i + 1, "results": r} for i, r in enumerate(c["res"])],
            "automation": c["marker"], "refs": refs(c), "pictures": c["pics"], "basis": c["codes"], "held": c["held"]}


def render(d, pics=()):
    pre = "<ul>" + "".join(f"<li>{e(p)}</li>" for p in d["preconditions"]) + "</ul>"
    if pics:
        pre += "<p><strong>Attached pictures</strong></p>" + "".join(
            f"<p>{e(os.path.basename(p))}</p><p><img src=\"/api/v1/attachments/{aid}\" alt=\"{e(os.path.basename(p))}\" /></p>" for p, aid in pics)
    steps = "<ol>" + "".join(f"<li>{e(s)}</li>" for s in d["steps"]) + "</ol>"
    exp = "".join(f"<p><strong>Step {b['step']}:</strong></p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>"
                  for b in d["expected"])
    exp += f"<p></p><p>{e(d['automation'])}</p>"
    return {"title": d["title"], "preconditions": pre, "steps": steps, "expected": exp, "refs": d.get("refs") or ""}


# ---- design pictures: fig(n) is the design figure n of sources/design-figures-2026-12-14.json (page, board, caption, blob) --------
FIGS = json.load(open(f"{P}/sources/design-figures-2026-12-14.json"))
def fig(*ns):
    out = []
    for n in ns:
        x = FIGS[n]
        b = x['blob'].rsplit('/', 1)[1]
        ext = next((x for x in (".png", ".jpg", ".jpeg", ".webp", ".gif") if os.path.exists(f"{P}/sources/design-UzkFwP41/blobs/{b}{x}")), ".png")   # 4 blobs are JPEG (14 Dec 2026)
        out.append(f"build/wo-schedule-update/sources/design-UzkFwP41/blobs/{b}{ext}")
    return out
def fig_name(path):
    """A readable upload name for a picture: <board>-<figure number>.png (the design's own board name)."""
    b = os.path.splitext(os.path.basename(path))[0]
    for i, x in enumerate(FIGS):
        if x["blob"].endswith(b): return f"{x['board'].replace('.dc.html', '')}-figure-{i}{os.path.splitext(path)[1]}"
    return os.path.basename(path)
