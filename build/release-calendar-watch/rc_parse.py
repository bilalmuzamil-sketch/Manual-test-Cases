#!/usr/bin/env python3
"""Parse the Release Calendar xlsx and list each feature (column A of 'Release Calendar').

A feature is READY when its column-A text carries the three source words (prd/spec, des/design, epic/jira)
as blue underlined links. The xlsx keeps only ONE hyperlink per cell (the first, normally the PRD),
so the design and epic URLs must be taken from the PRD page itself or asked for.
Usage: python3 -I rc_parse.py <xlsx> [--baseline BASELINE.json]  -> prints JSON; with --baseline lists NEW ready features.
"""
import json, re, sys
import openpyxl
from openpyxl.cell.rich_text import CellRichText, TextBlock

BLUE = {"FF1155CC", "FF0000FF", "FF467886"}
WORDS = {"prd": "prd", "spec": "prd", "des": "design", "design": "design", "epic": "epic", "jira": "epic"}

def rgb(font):
    try:
        v = font.color.rgb
        return v if isinstance(v, str) else None
    except Exception:
        return None

def parse(path):
    wb = openpyxl.load_workbook(path, rich_text=True)
    ws = wb["Release Calendar"]
    hdr = next(r for r in range(1, 20) if str(ws.cell(r, 1).value or "").strip() == "Feature")
    out = []
    for r in range(hdr + 1, ws.max_row + 1):
        a = ws.cell(r, 1)
        if a.value in (None, ""):
            continue
        linked = set()
        if isinstance(a.value, CellRichText):
            text = "".join(b.text if isinstance(b, TextBlock) else str(b) for b in a.value)
            for b in a.value:
                if isinstance(b, TextBlock) and rgb(b.font) in BLUE and b.font.u:
                    w = b.text.strip().lower()
                    if w in WORDS:
                        linked.add(WORDS[w])
        else:
            text = str(a.value)
        d = ws.cell(r, 4)
        e = ws.cell(r, 5)
        out.append({
            "row": r,
            "feature": re.sub(r"\s*\(.*$", "", text.split("\n")[0]).strip(),
            "cell_text": text,
            "linked": sorted(linked),
            "ready": linked >= {"prd", "design", "epic"},
            "first_link": a.hyperlink.target if a.hyperlink else None,
            "tech_plan": d.hyperlink.target if d.hyperlink else None,
            "tests_cell": (str(e.value) if e.value else None),
            "tests_link": e.hyperlink.target if e.hyperlink else None,
        })
    return out

if __name__ == "__main__":
    rows = parse(sys.argv[1])
    if "--baseline" in sys.argv:
        base = json.load(open(sys.argv[sys.argv.index("--baseline") + 1]))
        known = {f["feature"] for f in base["features"] if f["ready"]}
        new = [f for f in rows if f["ready"] and f["feature"] not in known]
        print(json.dumps({"new_ready": new}, indent=1))
        sys.exit(2 if new else 0)
    print(json.dumps(rows, indent=1))
