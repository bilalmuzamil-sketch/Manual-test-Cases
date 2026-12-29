#!/usr/bin/python3
"""pics_15114.py — 29 Dec 2026: the before/after pictures for the comment on SV-15114, cut out of the pictures of tests/182-sv15114.spec.ts (left Staging without the change, right the ticket's own site), numbered to fit the checks of the comment, the place that matters framed. Output /tmp/claude-0/shipto/sv15114/comment/N.png. Usage: [STG=1: both sides from Staging] pics_15114.py [N …]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
D = '/tmp/claude-0/shipto/sv15114/'; STG = os.environ.get('STG') == '1'; O = D + ('comment-staging/' if STG else 'comment/'); os.makedirs(O, exist_ok=True); F = lambda s, b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s)
RED, GRN, BLU = '#b91c1c', '#15803d', '#1d4ed8'; W = 2000; G = 30
def front(im):
    """The front window: the largest pure white block around the middle of the darkened page (page pixels)."""
    w, h = im.size; px = im.load(); x = w // 2 - 480; ys = [y for y in range(0, h, 2) if px[x, y] == (255, 255, 255)]; runs = []; 
    for y in ys:
        if runs and y - runs[-1][1] <= 60: runs[-1][1] = y
        else: runs.append([y, y])
    a, b = max(runs, key=lambda r: r[1] - r[0]); return (w // 2 - 606, a, w // 2 + 606, b)
def cut(side, name, crop, boxes):
    im = Image.open(f'{D}{"staging-after" if STG and side == "after" else side}/{name}.png').convert('RGB'); dw = front(im) if crop == 'window' or 'window' in boxes else None
    c = (dw[0] - 30, max(0, dw[1] - 40), dw[2] + 30, min(im.height, dw[3] + 50)) if crop == 'window' else tuple(int(v * 2) for v in crop); d = ImageDraw.Draw(im)
    for b in boxes: b = (dw[0] - 8, dw[1] - 8, dw[2] + 8, dw[3] + 8) if b == 'window' else tuple(int(v * 2) for v in b); [d.rounded_rectangle((b[0] - k, b[1] - k, b[2] + k, b[3] + k), 14, outline=RED if side == 'before' else GRN) for k in range(6)]
    return im.crop(c)
def cut2(side, name, crop, boxes):
    """One cut, or several cuts of the same picture under each other (the Ship To card and the message far away from it)."""
    if not isinstance(crop, list): return cut(side, name, crop, boxes)
    A = [cut(side, name, c, boxes) for c in crop]; o = Image.new('RGB', (max(a.width for a in A), sum(a.height for a in A) + 14 * (len(A) - 1)), '#9ca3af'); y = 0
    for a in A: o.paste(a, (0, y)); y += a.height + 14
    return o
def sheet(n, title, rows, heads=('BEFORE (Staging, without the change)', 'AFTER (Staging, with the change)' if STG else 'AFTER (sv15114, with the change)')):
    cw = (W - 3 * G) // 2; parts = []
    for label, l, r in rows:
        A = [cut2(*x) if x else None for x in (l, r)]; k = min([1.0] + [cw / a.width for a in A if a]); A = [a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS) if a else None for a in A]; parts.append((label, A, max(a.height for a in A if a)))
    H = 150 + sum(h + 90 for _, _, h in parts); o = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(o); d.text((G, 22), f'Picture {n}: {title}', font=F(36), fill='#111827')
    for i, (t, c) in enumerate(zip(heads, (RED, GRN) if heads[0].startswith('BEFORE') else (BLU, GRN))): d.text((G + i * (cw + G), 88), t, font=F(30), fill=c)
    y = 145
    for label, A, h in parts:
        d.text((G, y), label, font=F(28, False), fill='#374151'); y += 48
        for i, a in enumerate(A):
            if a: x = G + i * (cw + G); o.paste(a, (x, y)); d.rectangle((x - 1, y - 1, x + a.width, y + a.height), outline='#9ca3af', width=2)
        y += h + 42
    o.save(f'{O}{n}.png'); print(n, o.size)
pair = lambda label, name, crop, b, a: (label, ('before', name, crop, b), ('after', name, crop, a))
CARD, DOC = (20, 440, 300, 830), (0, 130, 1130, 1000)
from pics_15114_list import SHEETS
if __name__ == '__main__':
    for n, (title, rows, *h) in enumerate(SHEETS(pair), 1):
        if not sys.argv[1:] or str(n) in sys.argv[1:]: sheet(n, title, rows, *h)
