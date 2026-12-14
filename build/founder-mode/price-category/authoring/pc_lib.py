"""Price/Category (epic SV-11258), Fixed Rules sorting: case model, checks and TMS rendering (14 Dec 2026, full pass).

Scope ruling, QA lead 14 Dec 2026: "Fixed Rules; park other 24 (Recommended)". Stories 1 and 2 of the PRD (Categories and Pricing
Matrices sorting) are now built by Tiered Pricing (Confluence 938213378: "Sorting for the Matrices and Categories lists is built here
(S6-R6, S7-R4). Fixed Rules sorting stays on SV-11258 and ships separately."). Their codes are listed in PARKED, not covered here.

Source of every expected result: PRD "Settings "Pricing" And "Categories" Sorting", Confluence 578781186 v23 (14 Oct 2026, Chris Ward),
saved in sources/CONFLUENCE-578781186-v23-read-2026-12-14.md (Rules 57, 113); Chris Ward's answers 1-10 (14 Oct 2026, verbatim in
po-answers-2026-12-14/); the epic's tickets (sources/JIRA-SV-11258-children-read-2026-12-14.md). The design (claude.ai artifact
UMNdojKWhYhRyJrjdgZa4P, board "Fixed rules - before and after" and "The three rules that bite") is the source for the look where the PRD
is silent (Rule 126). The page around the tab (three tabs, opens on Tiers, 'See Financial Data') comes from the Tiered Pricing PRD and is
used for navigation only. Expected Result ends with a blank line and the AUTOMATION line (no quotes block, QA lead 14 Dec 2026); design
pictures attached; References hold the ticket and the PRD codes."""
import os, re, html, json
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(D)
PRD_FILE = f"{P}/sources/CONFLUENCE-578781186-v23-read-2026-12-14.md"
PRD_MD = open(PRD_FILE).read().split("## 10. Change Log")[0]
TP_FILE = f"{P}/sources/CONFLUENCE-938213378-TieredPricing-read-2026-12-14.md"
EPIC = "SV-11258"
STORY3 = "SV-10136"
TODAY = "12/14/2026"
MARKER = f"AUTOMATION: Not available on Build to test Yet - Last checked {TODAY}"   # Rules 69/85: no QA branch exists for SV-11258 yet
def HOLD(reason): return "AUTOMATION: HOLD - " + reason
def PO_HOLD(n): return HOLD(f"waiting on the PO (question {n})")


def ws(s): return re.sub(r"\s+", " ", html.unescape(s)).strip()


def _plain(md):
    t = md.replace("\\", "").replace("**", "").replace("`", "")
    t = re.sub(r"\[([^\]]*)\]\((https?:[^)]*)\)", r"\1", t)
    t = re.sub(r"(?<![\w*])\*(\S[^*]*?)\*(?![\w*])", r"\1", t)
    return t


PRD_TXT = _plain(PRD_MD)
PRDW = ws(PRD_TXT.replace("|", " "))
TPW = ws(_plain(open(TP_FILE).read()))

CODE = {}
for line in PRD_TXT.split("\n"):
    m = re.match(r"^\s*-\s*(S\d+-[RN]\d+[a-z]?):\s*(.*)$", line)
    if m and m.group(1) not in CODE: CODE[m.group(1)] = m.group(2).strip()
if len(CODE) != 71: raise SystemExit(f"PRD copy has {len(CODE)} requirement codes; this library was written for 71 (PRD v23)")
PARKED = {k: "Story 1 or 2: moved to Tiered Pricing (QA lead ruling 14 Dec 2026; Tiered Pricing PRD S6-R6, S7-R4)"
          for k in CODE if not k.startswith("S3-")}

NAMED = {}
def _n(key, start):
    i = PRDW.find(start)
    if i < 0: raise KeyError(start)
    NAMED[key] = PRDW[i:i + 160]
for k, s in [("FO-LOADALL", "All fixed rules load when the tab opens."),
             ("CMP-CASE", "Sorting ignores whether letters are upper case or lower case."),
             ("CMP-NUM", "Sorting is numeric-aware: a number inside a value is compared as a number"),
             ("CMP-EMPTY", "A row with no value in the sorted column sorts last, in both ascending and descending order."),
             ("ARROW-DIR", "A sortable column header shows an arrow when it is the column being sorted."),
             ("ARROW-REST", "At rest, only the column being sorted shows an arrow. Hovering any other sortable header shows a faint arrow"),
             ("ARROW-TOGGLE", "Each click on the header being sorted flips its direction."),
             ("ARROW-NONSORT", "A column that cannot be sorted shows no arrow and gives no hover affordance."),
             ("TAB-LABELS", "Both tab labels have one space before the record count"),
             ("TAB-CAPS", "The tab labels are written in sentence case. The design system may display them in capitals."),
             ("OOS-OTHERCOLS", "Sorting by any column not named in this PRD."),
             ("OOS-SERVER", "Sorting Fixed Rules on the server."),
             ("OOS-LOAD", "Any change to how much data is loaded, beyond what these sorts need in order to work."),
             ("OOS-SEARCH", "The Fixed Rules search box is the one exception: today it does nothing"),
             ("KD-FR-LOADALL", "Fixed Rules loads all of its records at once."),
             ("KD-NUMERIC", "Sorting is numeric-aware. A value containing a number compares by that number"),
             ("KD-TOGGLE", "A header toggles; there is no third state."),
             ("KD-HIGHEST", "Fixed price opens on the highest price."),
             ("KD-EMPTYLAST", "Empty values sort last, whichever direction the sort runs."),
             ("KD-USERSORT", "A sort belongs to the user until they leave the page."),
             ("KD-RELNOTE", "One habit changes on release day, so the release notes say so."),
             ("T-RELOAD", "Reload in place - the list refetches while the user stays on the page."),
             ("T-FRESH", "Fresh open - the user arrives at the page again, having been somewhere else."),
             ("T-TABSWITCH", "Tab switch - moving between Pricing Matrices and Fixed Rules while staying on the page."),
             ("T-FIXEDRULE", "Fixed rule - one inventory part that has a fixed selling price set."),
             ("AS-SIZE", "it peaks at 8,994 rules in one shop"),
             ("AS-QA", "QA tests every list at these sizes, on the largest organization"),
             ("PRES", "Nothing in this PRD changes what the server sends."),
             ("FF", "Desktop only, by rule.")]:
    _n(k, s)

NOT_TESTABLE = {
    "CMP-EMPTY": "a fixed rule whose part has no category cannot be made from the screens, only through the API (PRD S3-R12b, Chris "
                 "Ward answer of 14 Oct 2026); listing them and their empty-Category order is SV-10403, not this release",
    "KD-EMPTYLAST": "same as CMP-EMPTY",
    "OOS-SERVER": "out of scope: where the sort runs is not visible on screen",
    "OOS-LOAD": "out of scope: how much data is loaded is not visible on screen beyond the load-all cases",
    "OOS-OTHERCOLS": "out of scope; the Fixed Rules tab has no column the PRD does not name (a Description column drawn only in the "
                     "Tiered Pricing design is asked as PO question 6)",
    "KD-RELNOTE": "the release notes are not a screen in ShopView; the developers' check list SV-10396 tracks the note",
    "PRES": "says no server behaviour changes; nothing a tester can see",
    "FF": "desktop only: there is no phone or tablet layout to test",
    "ARROW-NONSORT": "every column on the Fixed Rules tab is sortable (S3-R1 to S3-R3), so this tab has no non-sortable header",
}

DESIGN_TEXT = ""
def load_design_text():
    global DESIGN_TEXT
    parts = []
    for d in (f"{P}/sources/design-2026-10-13-artifact/files",
              f"{os.path.dirname(os.path.dirname(P))}/tiered-pricing/design-2026-11-14/files-v1794631438-539a/project"):
        for fn in sorted(os.listdir(d)):
            if d.endswith("files") or fn.startswith("FR01"):
                if fn.endswith(".dc.html") or fn == "canvas.json":
                    s = open(os.path.join(d, fn), encoding="utf-8", errors="ignore").read()
                    s = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s)
                    parts.append(ws(re.sub(r"<[^>]+>", " ", s)))
    DESIGN_TEXT = " ".join(parts)
    return DESIGN_TEXT

# On-screen labels from the ShopView repository, develop 9bacf397 of 14 Dec 2026 (Rule 57: from the build we take labels only):
# FixedRulesTab.vue, FixedRuleDialog.vue, DeleteDialog.vue, Pricing.vue, AdminLeftMenuNav.vue, PageAndSettingsToggles.vue.
APP_LABELS = {"Settings", "Pricing", "Categories", "Parts", "Add fixed rule", "New Fixed Rule", "Edit Fixed Rule", "Category", "Part",
              "Fixed price", "Save & close", "Save & add next", "Delete", "Are you sure you want to delete this fixed rule?",
              "Fixed Rules", "Tiers", "Matrices", "Roles & Permissions", "Locations", "Inventory"}
APP_LABEL_PAT = [r"PC-[A-Z0-9-]+.*", r"\$[\d,]+\.\d\d", r"[\d.]+"]

CASES = []
KEYS = set()


def C(key, sec, title, pre, steps, res, codes, marker=MARKER, pics=None, held=False, design=False, ticket=None, also=None, cid=None):
    if key in KEYS: raise SystemExit(f"duplicate key {key}")
    KEYS.add(key)
    pref = "PC-" + re.sub(r"-0*(\d)", r"-\1", key, count=1)
    f = lambda s: s.replace("§", pref)
    CASES.append(dict(key=key, sec=sec, title=f(title), pre=[f(x) for x in pre], steps=[f(x) for x in steps],
                      res=[[f(b) for b in r] for r in res], codes=list(codes), marker=marker, pics=list(pics or []), held=held,
                      design=design, ticket=ticket, also=list(also or []), cid=cid))


def refs(c):
    t = {STORY3} if any(x.startswith("S3-") or x in NAMED for x in c["codes"]) else set()
    if c["ticket"]: t.update(c["ticket"] if isinstance(c["ticket"], list) else [c["ticket"]])
    t.update(c["also"])
    if not t: t.add(EPIC)
    codes = [x for x in c["codes"] if x in CODE]
    return ", ".join(sorted(t, key=lambda s: int(s.split("-")[1])) + codes)


def quoted_ok(s, design):
    s = ws(s)
    if s in APP_LABELS or any(re.fullmatch(p, s) for p in APP_LABEL_PAT): return True
    if s in PRDW or s in TPW: return True
    if DESIGN_TEXT and s in DESIGN_TEXT: return True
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
        if re.search(r"\bS\d-[RN]\d+[a-z]?\b", t.replace("PC-", "")): p.append(f"{k}: PRD code in tester text: {t[:80]}")
        if re.search(r"mark (the|this) test Blocked|setup not done|ask your QA lead", t, re.I): p.append(f"{k}: forbidden line {t[:60]}")
        if "§" in t: p.append(f"{k}: unreplaced §")
    for t in c["steps"] + [b for r in c["res"] for b in r]:
        for q in re.findall(r'"([^"]+)"', t):
            if not quoted_ok(q, c["design"]): p.append(f"{k}: quoted text not word for word in a source: {q!r}")
    for x in c["codes"]:
        if x not in CODE and x not in NAMED and not x.startswith("SV-") and not x.startswith("DD-"):
            p.append(f"{k}: unknown basis code {x}")
        if x in PARKED: p.append(f"{k}: uses a parked Story 1/2 code {x}")
    if not c["codes"]: p.append(f"{k}: no basis code")
    if not c["pre"] or not c["pre"][0].startswith("Sign in as "): p.append(f"{k}: preconditions must open with the sign-in line")
    if not c["marker"].startswith("AUTOMATION: "): p.append(f"{k}: marker")
    return p


e = lambda s: html.escape(s or "", quote=False)


def draft(c, folder_path):
    return {"key": c["key"], "cid": c["cid"], "action": "update" if c["cid"] else "create", "folder_path": folder_path,
            "title": c["title"], "preconditions": c["pre"], "steps": c["steps"],
            "expected": [{"step": i + 1, "results": r} for i, r in enumerate(c["res"])], "automation": c["marker"],
            "refs": refs(c), "pictures": c["pics"], "basis": c["codes"], "held": c["held"]}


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


# Design pictures (rendered boards), made by authoring/render_pictures.py into ../pictures/.
PIC = {k: f"build/founder-mode/price-category/pictures/{k}.png" for k in
       ("fixed-rules-board", "behaviour-board", "tiered-pricing-fixed-rules-tab")}
