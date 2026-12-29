#!/usr/bin/python3
"""pics_15078_ba.py — 29 Dec 2026: before/after pictures for SV-15078 (site without the fix left, site with it right), all numbers read from the two times.txt files of tests/173, 165 and 174. Output /tmp/claude-0/sv15078b/out/."""
import os, re
from PIL import Image, ImageDraw, ImageFont
D = '/tmp/claude-0/sv15078b/'; O = D + 'out/'; os.makedirs(O, exist_ok=True); F = lambda s, b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s); W = 2000; RED, GRN = '#b91c1c', '#0b6b2e'
def times(*fs):
    d = {}
    for f in fs:
        for l in open(D + f):
            p = l.strip().split('|'); d[p[3]] = (float(p[4].split()[1]), float(p[5].split()[1]), [float(x) for x in p[7].split()])
    return d
def crop(f, x0, y0, x1, y1, w): i = Image.open(D + f).convert('RGB'); a, b = i.size; i = i.crop((int(a * x0), int(b * y0), int(a * x1), int(b * y1))); return i.resize((w, int(i.height * w / i.width)), Image.LANCZOS)
def base(title, h): s = Image.new('RGB', (W, h), 'white'); d = ImageDraw.Draw(s); d.rectangle((0, 0, W, 78), fill='#1f2937'); d.text((40, 20), title, font=F(32), fill='white'); return s, d
def box(d, x, y, w, h, c): d.rounded_rectangle((x, y, x + w, y + h), 10, outline=c, width=6)
def head(d, x, y, t1, t2, c): d.rectangle((x, y, x + 965, y + 92), fill=c); d.text((x + 18, y + 10), t1, font=F(28), fill='white'); d.text((x + 18, y + 50), t2, font=F(24, False), fill='white')
if __name__ == '__main__':
    B, A = times('before/many/times.txt'), times('after/many/times.txt'); b0, a0 = times('before/times.txt'), times('after/times.txt'); wo = 'SCREEN work order, Ship To to an address with another tax'; cu = 'SCREEN Edit Customer, Save until the window closes'
    # 1 the table
    s7w = lambda d: max(max(v[2]) for k, v in d.items() if k.startswith('seven work')); s7c = lambda d: max(max(v[2]) for k, v in d.items() if k.startswith('seven cust'))
    R = [('What was done', 'Before: few taxes', 'Before: 578 taxes', 'After: 578 taxes'), ('Work order: Ship To changed to an address with another tax', b0[wo][0], B[wo][0], A[wo][0]), ('Edit Customer: Save until the window closes', b0[cu][0], B[cu][0], A[cu][0]), ('Seven Ship To changes at the same moment, slowest', None, s7w(B), s7w(A)), ('Seven customer saves at the same moment, slowest', None, s7c(B), s7c(A))]
    for k, t in (('new work order, default Ship To with a tax', 'New work order whose Ship To has a tax'), ('create invoice', 'Create invoice'), ('reverse invoice', 'Reverse invoice'), ('vendor save, another tax', 'Vendor saved with another tax'), ('location save, another tax', 'Location saved with another tax')):
        if k in B and k in A: R.append((t, None, B[k][0], A[k][0]))
    X = [40, 1010, 1340, 1680]; H = 100 + 66 * len(R) + 116; s, d = base('SV-15078: the same steps with the same number of taxes, before and after the fix (seconds)', H)
    for k, r in enumerate(R):
        y = 96 + 66 * k
        if k % 2: d.rectangle((20, y, W - 20, y + 65), fill='#f3f4f6')
        for n, (x, v) in enumerate(zip(X, r)):
            t = v if isinstance(v, str) else ('–' if v is None else (f'{v:.1f} s' if v >= 10 else f'{v:.2f} s')); d.text((x, y + 17), t, font=F(27, k == 0 or n > 1), fill='#111827' if k == 0 or n < 2 else (RED if n == 2 else GRN))
    d.text((40, H - 100), 'Middle value of 3 to 5 tries, except "slowest". The first two rows were timed on the screen, the others at the server (last five rows before: 587 taxes).', font=F(22, False), fill='#4b5563'); d.text((40, H - 58), 'Before: sv13755, v26.52.3-6efa9de, without the fix. After: sv15078, v26.52.4-865b3b4, with the fix. 29 Dec 2026.', font=F(22, False), fill='#4b5563'); s.save(O + '1.png')
    # 2 the work order 2 s after the click
    h = 1250; s, d = base('Work order, Ship To changed from a 5% to a 12% address: 2 seconds after the click, 578 taxes', h)
    for x, f, t1, t2, c, n in ((25, 'before', 'BEFORE THE FIX: still saving', f'It took {B[wo][2][0]:.1f} seconds', RED, 0), (1010, 'after', 'AFTER THE FIX: already saved', f'It took {A[wo][2][0]:.2f} seconds', GRN, 1)):
        head(d, x, 96, t1, t2, c); im = crop(f'{f}/many/wo-1-at-2s-578.png', 0, .07, .52, .76, 965); s.paste(im, (x, 194)); d.rectangle((x, 194, x + 965, 194 + im.height), outline='#9ca3af', width=2); k = 965 / .52; ky = im.height / .69; box(d, int(x + .012 * k), int(194 + (.655 - .07) * ky), int(.168 * k), int(.082 * ky), c)
        t = crop(f'{f}/many/wo-1-at-2s-578.png', .5, .915, 1, 1, 965); y = 194 + im.height + 14; s.paste(t, (x, y)); d.rectangle((x, y, x + 965, y + t.height), outline='#9ca3af', width=2); yy = y + t.height + 10; d.text((x, yy), 'The turning circle shows; Ship To still reads the old address. No message yet.' if not n else 'Ship To reads the new address and the message says the tax changed.', font=F(23, False), fill=c); end = yy + 50
    s.crop((0, 0, W, end)).save(O + '2.png')
    # 3 Edit Customer 2 s after Save
    s, d = base('Edit Customer, name changed: 2 seconds after Save, 578 taxes', 1500)
    for x, f, t1, t2, c, n in ((25, 'before', 'BEFORE THE FIX: still saving', f'The window closed after {B[cu][2][0]:.1f} seconds', RED, 0), (1010, 'after', 'AFTER THE FIX: saved and closed', f'The window closed after {A[cu][2][0]:.2f} seconds', GRN, 1)):
        head(d, x, 96, t1, t2, c); im = crop(f'{f}/many/cust-1-at-2s-578.png', 0, 0, .75, 1, 965); s.paste(im, (x, 194)); d.rectangle((x, 194, x + 965, 194 + im.height), outline='#9ca3af', width=2); k = 965 / .75; ky = im.height; box(d, *((int(x + .305 * k), int(194 + .02 * ky), int(.39 * k), int(.93 * ky)) if not n else (int(x + .015 * k), int(194 + .055 * ky), int(.165 * k), int(.075 * ky))), c); end = 194 + im.height + 24
    s.crop((0, 0, W, end)).save(O + '3.png')
    # 4 the rules
    s, d = base('Which tax can be deleted: the same before and after (pale trash icon = tax in use)', 2100); y = 96
    for f, t, c in (('before', 'BEFORE THE FIX', '#6b7280'), ('after', 'AFTER THE FIX: the same nine answers', GRN)):
        d.rectangle((25, y, W - 25, y + 52), fill=c); d.text((43, y + 9), t, font=F(28), fill='white'); im = crop(f'{f}/many/rules.png', .165, .14, 1, .62, W - 50); s.paste(im, (25, y + 52)); d.rectangle((25, y + 52, W - 25, y + 52 + im.height), outline='#9ca3af', width=2); y += 52 + im.height + 24
    s.crop((0, 0, W, y)).save(O + '4.png'); [print(n, Image.open(O + f'{n}.png').size) for n in (1, 2, 3, 4)]
