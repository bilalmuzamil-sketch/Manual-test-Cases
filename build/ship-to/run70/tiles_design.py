#!/usr/bin/env python3
"""tiles_design.py — dense sheets for judging design tests on Staging: every step that needs an eye as a tile (Staging picture cropped, expected lines under it, "diff" = how far it is from the test site picture judged earlier; >9 is marked red). Steps that only say a window opens and look the same (diff<6) are left out and listed. Usage: /usr/bin/python3 tiles_design.py <id> … → /tmp/claude-0/shipto/tiles-<n>.jpg"""
import glob, json, os, re, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageStat, ImageChops, ImageFilter
sys.argv, ids = [sys.argv[0]], sys.argv[1:]; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pair_design.py')).read().split('for c in sys.argv[1:]')[0])
W = 520; tiles = []
def score(a, b):
    f = lambda i: i.convert('L').resize((260, int(i.height * 260 / i.width))).filter(ImageFilter.GaussianBlur(2)); x, y = f(a), f(b); h = min(x.height, y.height); return round(ImageStat.Stat(ImageChops.difference(x.crop((0, 0, 260, h)), y.crop((0, 0, 260, h)))).mean[0] + abs(x.height - y.height) / 10, 1)
for c in ids:
    a, b = newest(c, 'st-s18*') or newest(c, 'st-s*'), newest(c, 'st-g18*')
    if not b: print(c, 'no Staging run'); continue
    j = json.load(open(b)); done = set()
    for l in j['lines']:
        s = int(l['step'])
        if s in done or not any(int(q['step']) == s and q['st'] != 'ok' for q in j['lines']): continue
        done.add(s); p = f'{os.path.dirname(b)}/step-{s}.png'; q = f'{os.path.dirname(a)}/step-{s}.png' if a else ''; L = [x for x in j['lines'] if int(x['step']) == s and x['st'] != 'ok']
        if not os.path.exists(p): print(c, s, 'NO PICTURE'); continue
        im = crop(p); d = score(im, crop(q)) if os.path.exists(q) else 99
        if d < 6 and all(re.search(r'^("[^"]+"|A list|The list|The window)[^,;]{0,12} opens\.$', x['was']) for x in L): print(c, s, 'same, only opens', d); continue
        k = min(W / im.width, 760 / im.height); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); T = [x for q_ in L for x in textwrap.wrap(f"{s}.{q_['k']} {q_['was']}", 66)]
        t = Image.new('RGB', (W + 10, im.height + 30 + 17 * len(T) + 12), 'white'); g = ImageDraw.Draw(t); g.text((4, 4), f'{c} step {s}   diff {d}', font=F(16, True), fill='#c00' if d > 9 else '#003'); t.paste(im, (0, 26)); [g.text((4, im.height + 30 + 17 * i), x, font=F(13), fill='#111') for i, x in enumerate(T)]; g.rectangle((0, 0, t.width - 1, t.height - 1), outline='#999'); tiles.append(t)
n = 0
while tiles:   # four columns, at most ~1900 high
    cols = [[], [], [], []]; hs = [0] * 4; rest = []
    for t in tiles:
        i = hs.index(min(hs)); (cols[i].append((t, hs[i])), hs.__setitem__(i, hs[i] + t.height + 6)) if hs[i] + t.height < 2000 or not hs[i] else rest.append(t)
    o = Image.new('RGB', (4 * (W + 16), max(hs)), '#ddd'); [o.paste(t, (i * (W + 16), y)) for i in range(4) for t, y in cols[i]]; o.save(f'/tmp/claude-0/shipto/tiles-{n}.jpg', quality=88); n += 1; tiles = rest
print(n, 'sheets')
