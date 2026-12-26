#!/usr/bin/env python3
"""pair_design.py — design tests: for each test and step the picture judged on the test site (left) beside the Staging picture (right), cropped to what the step is about (the open window, or the left cards and any message), with the written expected lines. Usage: /usr/bin/python3 pair_design.py <id> … → /tmp/claude-0/shipto/pair-<id>.jpg"""
import glob, json, os, re, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageStat
F = lambda n, b=False: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", n)
def newest(c, pat):
    fs = [f for f in glob.glob(f'/tmp/claude-0/out/{pat}/*{c}*/result.json') if not json.load(open(f)).get('stopped')]; return max(fs, key=os.path.getmtime) if fs else None
def crop(p):
    im = Image.open(p).convert('RGB'); w, h = im.size
    if h > w: return im.crop((0, 0, w, min(h, int(w * 1.1))))       # a printed page
    if w < 1300: return im                                               # a phone
    dim = ImageStat.Stat(im.crop((int(w * .55), 4, int(w * .56), 24)).convert('L')).mean[0] < 215
    if dim:
        s = im.resize((w // 8, h // 8)).convert('L').point(lambda v: 255 if v > 236 else 0); b = s.getbbox()
        if b: b = [v * 8 for v in b]; return im.crop((max(0, b[0] - 24), max(0, b[1] - 24), min(w, b[2] + 24), min(h, b[3] + 24)))
    left = im.crop((0, int(h * .05), int(w * .33), h)); toast = im.crop((int(w * .55), int(h * .85), w, h)); o = Image.new('RGB', (left.width, left.height + int(toast.height * left.width / toast.width) + 6), '#888'); o.paste(left, (0, 0)); o.paste(toast.resize((left.width, int(toast.height * left.width / toast.width))), (0, left.height + 6)); return o
for c in sys.argv[1:]:
    a, b = newest(c, 'st-s18*') or newest(c, 'st-s*'), newest(c, 'st-g18*')
    if not b: print(c, 'no Staging run'); continue
    j = json.load(open(b)); steps = sorted({int(re.search(r'step-(\d+)', f).group(1)) for f in glob.glob(os.path.dirname(b) + '/step-*.png')}); need = [s for s in steps if any(int(l['step']) == s and l['st'] != 'ok' for l in j['lines'])]; rows = []
    for s in need:
        P = [(crop(p) if os.path.exists(p) else None) for p in (f"{os.path.dirname(a)}/step-{s}.png" if a else '', f'{os.path.dirname(b)}/step-{s}.png')]; W = 640; R = []
        for im in P:
            if im is None: R.append(Image.new('RGB', (W, 60), '#fdd')); continue
            k = min(W / im.width, 900 / im.height); R.append(im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS))
        t = [f"{s}.{l['k']} [{l['st']}] {l['was']}" for l in j['lines'] if int(l['step']) == s]; T = [x for q in t for x in textwrap.wrap(q, 62)]; H = max(max(r.height for r in R), 22 * len(T) + 10) + 10
        n = Image.new('RGB', (1900, H), 'white'); d = ImageDraw.Draw(n); n.paste(R[0], (0, 0)); n.paste(R[1], (650, 0)); [d.text((1300, 4 + 22 * i), x, font=F(15), fill='#111') for i, x in enumerate(T)]; d.line((0, H - 4, 1900, H - 4), fill='#c00', width=2); rows.append(n)
    if not rows: print(c, 'nothing to look at'); continue
    o = Image.new('RGB', (1900, 34 + sum(r.height for r in rows)), 'white'); ImageDraw.Draw(o).text((6, 6), f"{c}  left: test site (judged)   right: STAGING   {j['title'] if 'title' in j else ''}", font=F(18, True), fill='#003'); y = 34
    for r in rows: o.paste(r, (0, y)); y += r.height
    o.save(f'/tmp/claude-0/shipto/pair-{c}.jpg', quality=88); print(c, need, o.size)
