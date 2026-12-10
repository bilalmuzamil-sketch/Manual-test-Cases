"""printmarks.py — 10 Dec 2026, Bill To run 62: replace the marks of a PDF picture (marks.json entry with tag 'print') with boxes around exact
phrases, found with pdftotext -bbox word positions (points ×2 = pixels at 144 dpi). Each spec = "heading|name|kind|caption": boxes the heading
word(s) and the name below it together; heading "" boxes the name alone. Usage:
  python3 printmarks.py <item> <Print-N.pdf> "BILL TO|BT-S5-21 New|good|Bill To: BT-S5-21 New" "|INV-S12289-19898|good|Same invoice number" …"""
import json, re, subprocess, sys, html
it, pdf, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
x = subprocess.run(['pdftotext', '-bbox', '-f', '1', '-l', '1', f'ev/{it}/{pdf}', '-'], capture_output=True, text=True).stdout
W = [(float(a), float(b), float(c), float(d), html.unescape(t)) for a, b, c, d, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', x)]
def find(phrase, after=None):
    toks = phrase.split(); out = []
    for i in range(len(W) - len(toks) + 1):
        if all(W[i + j][4] == toks[j] for j in range(len(toks))): out.append(W[i:i + len(toks)])
    if after: out = sorted([o for o in out if o[0][1] >= after[1] - 1] or out, key=lambda o: (o[0][1] - after[1]) + abs(o[0][0] - after[0]) * 0.2)
    return out[0] if out else None
M = json.load(open(f'ev/{it}/marks.json')); e = next(m for m in M if m.get('tag') == 'print'); marks = []
for s in specs:
    head, name, kind, cap = s.split('|'); h = find(head) if head else None; n = find(name, h[0] if h else None) if name else None
    ws = (h or []) + (n or [])
    if not ws: marks.append({'b': None, 'kind': kind, 'text': cap, 'missing': True}); print('MISSING', s); continue
    x0 = min(w[0] for w in ws); y0 = min(w[1] for w in ws); x1 = max(w[2] for w in ws); y1 = max(w[3] for w in ws)
    marks.append({'b': [round(x0 * 2 - 8), round(y0 * 2 - 8), round((x1 - x0) * 2 + 16), round((y1 - y0) * 2 + 16)], 'kind': kind, 'text': cap})
e['marks'] = marks; json.dump(M, open(f'ev/{it}/marks.json', 'w'), indent=1); print(it, len(marks), 'marks')
