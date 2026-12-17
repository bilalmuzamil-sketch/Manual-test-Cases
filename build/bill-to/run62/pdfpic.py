"""pdfpic.py — 17 Dec 2026: annotated picture of ONE page of a printed invoice PDF, for a run-62 result. Renders the page with pdftoppm at 144 dpi
(2 px per PDF point, so annotate_v2.py runs with --scale 2) and boxes text runs found in the items JSON the e2e test saved (fixtures/pdf.ts printPdf:
x left→right, y = baseline bottom→top, w = run width, in points). A mark is "needle|good|bad|label": the first run on that page containing needle
(or, with several needles joined by '+', a box around all of them; '=text' = the whole run equals text; non-breaking spaces count as spaces). Usage:
/usr/bin/python3 pdfpic.py <pdf> <items.json> <page> <out.png> "<banner title>" "<needle>|good|<label>" ["needle1+needle2|good|<label>" …]"""
import json, os, subprocess, sys, tempfile
pdf, itemsf, pg, out, title, specs = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6:]
items = [i for i in json.load(open(itemsf)) if i['page'] == pg]
info = subprocess.run(['pdfinfo', '-f', str(pg), '-l', str(pg), pdf], capture_output=True, text=True).stdout
H = float([l for l in info.splitlines() if l.startswith(f'Page') and 'size' in l][0].split('x')[1].split()[0])
tmp = tempfile.mkdtemp(); subprocess.run(['pdftoppm', '-r', '144', '-f', str(pg), '-l', str(pg), '-png', '-singlefile', pdf, os.path.join(tmp, 'p')], check=True)
args = ['/usr/bin/python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../testing-tools/annotate_v2.py'), os.path.join(tmp, 'p.png'), out, '--title', title, '--scale', '2']
for sp in specs:
    needle, kind, label = sp.split('|', 2); boxes = []
    for nd in needle.split('+'):
        nb = lambda t: t.replace('\u00a0', ' ').strip(); exact = nd.startswith('='); key = nd[1:] if exact else nd
        hits = [i for i in items if (nb(i['str']) == key if exact else key in nb(i['str']))]
        if boxes and hits:  # later needles: the match BELOW the first one (same block), nearest — not e.g. the shop's phone in the page header
            fy, fx = H - boxes[0][3] + 3, boxes[0][0]; below = [i for i in hits if i['y'] < fy and fx - 160 < i['x'] < fx + 220]; hits = sorted(below, key=lambda i: fy - i['y']) or hits
        hit = hits[0] if hits else None
        if hit: boxes.append((hit['x'], H - hit['y'] - 9, hit['x'] + max(hit.get('w') or 0, 8), H - hit['y'] + 3))
    if not boxes: print('NOT FOUND', needle); continue
    x0, y0, x1, y1 = min(b[0] for b in boxes) - 3, min(b[1] for b in boxes) - 3, max(b[2] for b in boxes) + 3, max(b[3] for b in boxes) + 3
    args += ['--mark', '%d,%d,%d,%d:%s:%s' % (x0 * 2, y0 * 2, (x1 - x0) * 2, (y1 - y0) * 2, kind, label.replace(':', ' -'))]
r = subprocess.run(args, capture_output=True, text=True); print(out if r.returncode == 0 else 'ERR ' + r.stderr[-400:])
