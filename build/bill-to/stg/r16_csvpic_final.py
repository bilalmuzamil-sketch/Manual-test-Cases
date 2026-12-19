"""r16_csvpic_final.py — 19 Dec 2026 copy of r16_csvpic.py for the final Staging pass (no path changes needed). 16 Dec 2026: draw a CSV file as a readable table picture (one column per line block: heading row + every row), so a before-vs-after
export comparison can be shown side by side (r16_compose.py). Highlights a column by name in green. /usr/bin/python3 only (L0729).
Usage: r16_csvpic.py in.csv out.png "caption" [highlight column name] [--rows N]"""
import csv, sys
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; maxr = 99
if '--rows' in a: i = a.index('--rows'); maxr = int(a[i + 1]); del a[i:i + 2]
src, out, cap = a[0], a[1], a[2]; hl = a[3] if len(a) > 3 else None
rows = [r for r in csv.reader(open(src, encoding='utf-8-sig')) if any(r)][:maxr + 1]
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 22); fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 22)
head = rows[0]; cut = lambda s: (s if len(s) <= 46 else s[:45] + '…') or '(blank)'
lines = [(cap, 'cap')] + [(f'{len(head)} columns, {len(rows) - 1} rows', 'cap')]
for ci, h in enumerate(head):
    lines.append((f'{ci + 1:>2}. {h}', 'hl' if h == hl else 'h'))
    for r in rows[1:]: lines.append(('      ' + cut(r[ci] if ci < len(r) else ''), 'hlv' if h == hl else 'v'))
W, LH = 1100, 28; im = Image.new('RGB', (W, 40 + LH * len(lines)), 'white'); d = ImageDraw.Draw(im); y = 20
for t, k in lines:
    if k in ('hl', 'hlv'): d.rectangle([10, y - 2, W - 10, y + LH - 4], fill=(220, 245, 226))
    d.text((20, y), t, font=fb if k in ('cap', 'h', 'hl') else f, fill=(27, 126, 63) if k in ('hl', 'hlv') else (32, 33, 36)); y += LH
im.save(out); print(out, im.size)
