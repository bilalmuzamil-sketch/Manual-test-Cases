#!/usr/bin/env python3
"""pdfmarks.py <file.pdf> — the PDF's text lines with, per piece, its place, whether it is bold and its color: JSON [{page, y, cells:[{t, x0, x1, bold, color}]}]. For the rules about bold figures and colored Labor Delta in a download (rules3.ts). Run with /usr/bin/python3."""
import json, sys
from pdfminer.high_level import extract_pages
from pdfminer.layout import LAParams, LTChar, LTTextContainer, LTTextLine
out = []
for pn, pg in enumerate(extract_pages(sys.argv[1], laparams=LAParams(char_margin=1.2, word_margin=0.2, boxes_flow=None)), 1):
    L = []
    def walk(o):
        for q in o:
            if isinstance(q, LTTextLine):
                cs = [c for c in q if isinstance(c, LTChar) and c.get_text().strip()]
                if cs: L.append(dict(t=q.get_text().strip(), x0=round(q.x0, 1), x1=round(q.x1, 1), y=round(q.y0, 1), bold=all('old' in c.fontname or 'emi' in c.fontname for c in cs), color=[round(float(v), 2) for v in (cs[0].graphicstate.ncolor if isinstance(cs[0].graphicstate.ncolor, (list, tuple)) else [cs[0].graphicstate.ncolor or 0])]))
            elif hasattr(q, '__iter__') and not isinstance(q, LTChar): walk(q)
    walk(pg); L.sort(key=lambda c: (-c['y'], c['x0'])); rows = []
    for c in L:
        if rows and abs(rows[-1]['y'] - c['y']) < 4: rows[-1]['cells'].append(c)
        else: rows.append(dict(page=pn, y=c['y'], cells=[c]))
    for r in rows: r['cells'].sort(key=lambda c: c['x0'])
    out += rows
print(json.dumps(out))
