"""Technician Production (epic SV-12778) - case model, checks and TMS rendering (14 Dec 2026).

Source of every expected result: PRD "Technician Production Report", Confluence 1042710552, status "Draft - 2026-12-13" (last modified
13 Dec 2026, Chris Ward), saved in sources/CONFLUENCE-1042710552-read-2026-12-14.md (Rules 57, 113). The design canvas
(claude.ai artifact 7XW1BTKejUkiwrjgyqxrBf) is the source for the look where the PRD is silent (Rule 126); its own note says the PRD wins
where they disagree. The QA lead chose "No" to the quotes block for this suite (14 Dec 2026, Rule 117 sixteenth amendment): the Expected
Result ends with a blank line and the AUTOMATION line only; design pictures are attached; the References field holds the ticket and the PRD
requirement codes. The basis of every result stays in this library: each case lists its PRD codes (checked to exist), and every quoted
on-screen text in a step or result is checked word for word against the PRD (or, for design cases, the design package's own text).

Case shape (Rule 117 fourteenth to seventeenth amendments): plain title (design cases start "Design: "); plain precondition bullets with
per-case record names ("TP-S4-1 Ana": write "§" in the source, C() puts the case's prefix there); the sign-in line names the exact
permissions in the PRD's words; numbered steps, one UI action each (Rule 135); one "Step N:" result block per step."""
import os, re, html, json
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(D)
PRD_FILE = f"{P}/sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md"   # v43 (read 28 Dec 2026); v42; v41; v40; v38; v21, v23, v29, v33, v35 and v37 copies kept beside it
PRD_MD = open(PRD_FILE).read().split("## 9. Change Log")[0]
EPIC = "SV-12778"
TODAY = "12/14/2026"
MARKER = f"AUTOMATION: Not available on Build to test Yet - Last checked {TODAY}"   # Rules 69/85: no QA branch exists for SV-12778 yet
def HOLD(reason): return "AUTOMATION: HOLD - " + reason
def PO_HOLD(n): return HOLD(f"waiting on the PO (question {n})")
PRE_REL = HOLD("needs a screenshot taken on staging before the feature is deployed to staging; run on staging after it is deployed")
STORY_TICKET = {1: "SV-13754", 2: "SV-13755", 3: "SV-13756", 4: "SV-13757", 5: "SV-13758", 6: "SV-13759", 7: "SV-13760",
                8: "SV-13761", 9: "SV-13762", 10: "SV-13763", 11: "SV-14146"}
STORY_NAME = {1: "Find the report", 2: "Report at a glance", 3: "Invoiced and Completed tabs", 4: "How a line is credited", 5: "Filters",
              6: "Technician lines", 7: "Columns and sorting", 8: "Exports", 9: "Edge and permission states", 10: "Layout and dark mode",
              11: "My Timesheets summary"}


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
if len(CODE) != 242: raise SystemExit(f"PRD copy has {len(CODE)} requirement codes; this library was written for 242 (PRD v43, read 28 Dec 2026)")

# ---- §8 messages (the table has no codes: MSG-1 .. MSG-14 in table order) ------------------------------------------------------
MSGS = {}
_rows = [l for l in PRD_MD.split("## 8. User Feedback Summary")[1].split("\n") if l.startswith("|")][2:]
for i, line in enumerate(_rows, 1):
    MSGS[f"MSG-{i}"] = [ws(_plain(x)) for x in line.strip().strip("|").split("|")]   # trigger, message, behavior
if len(MSGS) != 15: raise SystemExit(f"§8 has {len(MSGS)} messages; expected 15 (v43 added the My Timesheets limit message)")

# ---- named PRD items without a code (each covered by a case or listed in NOT_TESTABLE with the reason) --------------------------
NAMED = {}; MISSING = []
def _n(key, start):
    i = PRDW.find(start)
    if i < 0: raise KeyError(start)
    NAMED[key] = PRDW[i:i + 160]
for k, s in [("SC-1", "Scenario 1 (shared clocked line)."), ("SC-2", "Scenario 2 (line nobody clocked)."),
             ("SC-3", "Scenario 3 (line-level discount)."), ("SC-4", "Scenario 4 (negative parts)."),
             ("EH-S8", "If an export fails for any other reason"), ("EH-S9", "If the report cannot load because of a server error"),
             ("EH-S11", "If Completed or Invoiced Hours cannot load"),
             ("COL-HRS", "Estimated Hrs / Tech Hrs The technician's share"), ("COL-CLK", "Clocked Hrs Time the technician clocked on the lines"),
             ("COL-LD", "Labor Delta The row's hours minus its Clocked Hrs"), ("COL-ELR", "ELR The row's labor ÷ its Clocked Hrs"),
             ("COL-JOBS", "Jobs Distinct work orders among"), ("COL-LAB", "Labor Earned / Labor Invoiced The technician's share"),
             ("COL-PARTS", "Parts Earned / Parts Invoiced The technician's share"), ("COL-SUB", "Subtotal Labor plus Parts Money"),
             ("T-FLOOR", "Split floor. 0.01 hours (36 seconds)."), ("T-DASH", "Empty-value dash. The long dash character"),
             ("T-RUNNING", "a running clock adds 0.00 hours until it is clocked out"),
             ("RO", "Both are read only: they change no work order, invoice, timesheet or pay setting."),
             ("NO-OTHER", "No other report changes, except that the Reports menu groups the technician reports together."),
             ("REL-SBC", "Sales By Customer: on the Invoiced tab, labor and parts equal"),
             ("REL-TE", "Technician Efficiency: this report defaults to Estimated time"),
             ("REL-SALES", "Sales: Sales subtracts credit memos"), ("REL-SAA", "Service Advisor Analysis: ELR has the same definition"),
             ("REL-SBE", "Shop Billing Efficiency and Technician Utilization: they count clock time"),
             ("REL-EST", "Estimated Hrs come from the same work order line estimate as Sales"),
             ("AH", "No impact. The report only reads existing data."),
             ("ROLL-ALL", "Available on release to every shop, for every user with 'Page Access → Reports', with no feature flag."),
             ("ROLL-NOMIG", "Nothing to migrate: the report reads existing data only."),
             ("OOS-EFF", "An efficiency percentage. Technician Efficiency is the efficiency report."),
             ("OOS-SUPPLIES", "Shop supplies and adjustments in Subtotal."),
             ("OOS-PAY", "Pay calculation: commission percentage"), ("OOS-INTERNAL", "Internal shop time (time clocked outside work order lines)"),
             ("OOS-PHONE", "A phone layout. The report is desktop only by rule (Story 10)."),
             ("OOS-HRSNAME", "Renaming the hours column (for example to \"Completed Hrs\")."),
             ("OOS-MTS", "On My Timesheets: dollars, other people's figures, other locations"),
             ("KD-TABREMEMBER", "The tab is remembered per browser; the other filters stay in the link only."),
             ("KD-PERM", "Permissions. Viewing and exporting the report is governed by 'Page Access → Reports'."),
             ("KD-TIMECLOCK", "My Timesheets needs no role permission: it opens for every user whose staff record has the \"Time Clock\" toggle on"),
             ("KD-WRAP", "When the chips do not all fit beside the tabs, they wrap under them instead of scrolling"),
             ("KD-UNASSIGNED", "Unassigned is treated like a technician, pinned at the top."),
             ("KD-DEACT", "Deactivated technicians keep their own names."),
             ("KD-MTS-TOTALS", "The My Timesheets Totals row shows the whole date range.")]:
    try: _n(k, s)
    except KeyError: MISSING.append((k, s))
if MISSING: raise SystemExit("PRD sentences not found: " + repr(MISSING))

# PRD items no manual case can check, each with its reason (the build check of these goes to the developers / automation owner).
NOT_TESTABLE = {
    "S3-N5": "needs a line marked Complete that has no completion date; marking a line Complete on screen always records the date, so "
             "no screen can make one (the invoice-date rule it falls back on is checked by the Completed tab cases of Story 3)",
    "S6-N1a": "needs a work order with no number; every work order made on screen gets a number, so no screen can make one",
    "EH-S8": "needs an export to fail on the server for a reason other than size; a tester cannot make the server fail by hand",
    "EH-S9": "needs the report to fail to load because of a server error; a tester cannot make the server fail by hand",
    "MSG-10": "the standard error toast of the server-error rule above; it cannot be brought up by hand",
    "MSG-11": "needs more requests at once than one person can start by hand (the limits are higher still on the QA site and staging)",
    "S11-N5": "needs three loads of the My Timesheets card at the same moment by one person; each takes about a second, so it cannot be done by hand",
    "MSG-15": "the message of S11-N5: see there",
    "S9-N3": "same as the too-many-reports message: a tester cannot start that many requests at once by hand",
    "MSG-12": "needs one technician with more than 50,000 lines; no test location has that many",
    "S4-R9": "needs a clock record stored against a different work order from the line it was clocked on; clocking in on screen "
             "always records the line's own work order, so no screen can make one",
    "S4-E7": "needs a clock record or line assignment naming a staff member of another organization; the app has no screen that can make one",
    "S9-E2": "needs a work order whose customer belongs to another organization; the app has no screen that can make one",
    "S9-N1": "the refusal answers a Tech time request sent without the screen; on screen the option is not offered (covered by the "
             "Hours chip cases of Story 5)",
    "S5-R14a": "needs a counted line whose labor rate record no longer exists; deleting a rate on screen keeps its record and name, so no "
               "screen can make one (the old-name rule it backs up is checked by the Labor Rate cases of Story 5)",
    "MSG-7": "same as the Tech time refusal above: the message answers a request the screen never sends",
    "AH": "the report sends nothing to AccountingHub or QuickBooks; no screen lists sends, so an absence cannot be shown by hand "
          "(the read-only cases of 'What must not change' check that nothing in ShopView changes)",
    "ROLL-NOMIG": "nothing is migrated; there is no screen that shows a migration, and the report reading existing data is shown by "
                  "every case that uses work done before the release",
}

# ---- design text (filled by load_design_text) ------------------------------------------------------------------------------------
DESIGN_TEXT = ""
def load_design_text():
    global DESIGN_TEXT
    parts = []
    for proj in (f"{P}/sources/design-7XW1BTKe/project", f"{P}/sources/design-7XW1BTKe-2026-12-14b/project", f"{P}/sources/design-7XW1BTKe-2026-12-25/project"):
        if not os.path.isdir(proj): continue
        for fn in sorted(os.listdir(proj)):
            if fn.endswith(".dc.html") or fn == "canvas.json":
                s = open(os.path.join(proj, fn), encoding="utf-8", errors="ignore").read()
                s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s)
                parts.append(ws(re.sub(r"<[^>]+>", " ", s)))
    for fn in sorted(os.listdir(f"{P}/sources")):
        if fn.startswith("DESIGN-IMAGE-TRANSCRIPTION") or fn == "design-figures-2026-12-14.json":
            parts.append(ws(open(f"{P}/sources/{fn}").read()))
    DESIGN_TEXT = " ".join(parts)
    return DESIGN_TEXT

# App labels taken from the build's own wording in our earlier suites and the production screenshots of this design
# (Rule 57: from the build we take on-screen labels only).
APP_LABELS = {"Save & close", "Save & Close", "Create invoice", "New labor rate", "In Progress",   # ShopView repo labels: LineDialog.vue, LabourTypeDialog.vue, useWorkOrderFinishAction.ts, LabourTypes.vue, line statuses
              "Reports", "Performance", "Column Selection", "Clock In", "Clock Out", "Timesheet Activities", "My Timesheets", "Work Orders",
              "Invoice", "Complete", "Paid", "Invoiced", "Approved", "Declined", "Sales By Customer", "Technician Efficiency", "Sales",
              "Technician Utilization", "Service Advisor Analysis", "Advisor Analysis", "Labor", "Parts", "Date Range", "Custom", "Apply",
              "Lines", "Finance", "Settings", "Staff", "Roles", "Time Clock", "Delete", "Deactivate", "Void", "Reopen", "No charge",
              "Internal", "Part Sales", "Labor Rates", "Discount", "Fee", "WO Hours", "Internal Hours", "Total Hours", "Totals"}
APP_LABEL_PAT = [r"Range: \d+ days \(max 366\)", r"technician-production-(summary|expanded)-[a-z0-9_-]+\.(pdf|csv)",
                 r"Date Range: [A-Z][a-z]{2} \d{1,2}, \d{4} - [A-Z][a-z]{2} \d{1,2}, \d{4}", r"(Technicians|Labor Rates|Locations): .+"]

CASES = []
KEYS = set()


def C(key, sec, title, pre, steps, res, codes, marker=MARKER, pics=None, held=False, design=False, ticket=None, also=None):
    if key in KEYS: raise SystemExit(f"duplicate key {key}")
    KEYS.add(key)
    pref = "TP-" + re.sub(r"-0*(\d)", r"-\1", key, count=1)
    f = lambda s: s.replace("§", pref)
    CASES.append(dict(key=key, sec=sec, title=f(title), pre=[f(x) for x in pre], steps=[f(x) for x in steps],
                      res=[[f(b) for b in r] for r in res], codes=list(codes), marker=marker, pics=list(pics or []), held=held,
                      design=design, ticket=ticket, also=list(also or [])))


def refs(c):
    t = set()
    for x in c["codes"]:
        m = re.match(r"(?:EH-)?S(\d+)-", x)
        if m: t.add(STORY_TICKET[int(m.group(1))])
        if x.startswith("EH-S"): t.add(STORY_TICKET[int(x[4:])])
    if c["ticket"]: t.update(c["ticket"] if isinstance(c["ticket"], list) else [c["ticket"]])
    t.update(c["also"])
    if not t: t.add(EPIC)
    codes = [x for x in c["codes"] if x in CODE or x in NAMED or x in MSGS]
    return ", ".join(sorted(t, key=lambda s: int(s.split("-")[1])) + codes)


# ---- checks ----------------------------------------------------------------------------------------------------------------------
def quoted_ok(s, design):
    s = ws(s)
    if s.startswith("TP-") or s in APP_LABELS: return True
    if any(re.fullmatch(p, s) for p in APP_LABEL_PAT): return True
    if s in PRDW: return True
    if design and DESIGN_TEXT and s in DESIGN_TEXT: return True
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
        if re.search(r"\b(S\d{1,2}-[RNE]\d+[a-z]?|MSG-\d+)\b", t.replace("TP-", "")): p.append(f"{k}: PRD code in tester text: {t[:80]}")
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
    if d.get("note"): exp += "<p></p>" + "".join(f"<p>{e(n)}</p>" for n in d["note"])   # Rule 61: symptom and three outcomes of an expected-to-fail test
    exp += f"<p></p><p>{e(d['automation'])}</p>"
    return {"title": d["title"], "preconditions": pre, "steps": steps, "expected": exp, "refs": d.get("refs") or ""}


# ---- design pictures: fig(n) is the design figure n of sources/design-figures-2026-12-14.json (page, board, caption, blob) --------
FIGS = json.load(open(f"{P}/sources/design-figures-2026-12-14.json"))
def fig(*ns):
    out = []
    for n in ns:
        b = FIGS[n]['blob'].rsplit('/', 1)[-1]
        ext = next((x for x in (".png", ".jpg", ".jpeg", ".webp", ".gif") if os.path.exists(f"{P}/sources/design-7XW1BTKe/blobs/{b}{x}")), ".png")
        out.append(f"build/technician-production/sources/design-7XW1BTKe/blobs/{b}{ext}")
    return out
def fig_name(path):
    """A readable upload name for a picture: <board>-figure-<n>.png (the design's own board name)."""
    b = os.path.splitext(os.path.basename(path))[0]
    for i, x in enumerate(FIGS):
        if x["blob"].endswith(b): return f"{x['board'].replace('.dc.html', '')}-figure-{i}{os.path.splitext(path)[1]}"
    return os.path.basename(path)
