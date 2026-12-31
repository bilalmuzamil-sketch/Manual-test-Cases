#!/usr/bin/python3
"""sheet.py <round> <out.png> <id.step> … — puts the newest pictures of these steps on one sheet, two in a row, each named, for looking at many at once. Start with /usr/bin/python3 (Pillow). COLS=3 for three in a row."""
import glob, os, sys
from PIL import Image, ImageDraw
R = f'/tmp/claude-0/tp/final/{sys.argv[1]}'; C = int(os.environ.get('COLS', '2')); W = 2500 // C; T = []
for a in sys.argv[3:]:
    i, n = a.split('.'); f = sorted(glob.glob(f'{R}/out/*/*{i}*/step-{n}.png'), key=os.path.getmtime)
    if not f: print('no picture', a); continue
    x = Image.open(f[-1]).convert('RGB'); x = x.resize((W - 10, int(x.height * (W - 10) / x.width))); x = x.crop((0, 0, x.width, min(x.height, int(W * .8)))); T.append((a, x))
rows = [T[k:k + C] for k in range(0, len(T), C)]; H = [max(x.height for _, x in r) + 26 for r in rows]; S = Image.new('RGB', (W * C, sum(H)), 'white'); d = ImageDraw.Draw(S); y = 0
for r, h in zip(rows, H):
    for k, (a, x) in enumerate(r): d.text((k * W + 4, y + 6), a, fill='red'); S.paste(x, (k * W, y + 24))
    y += h
S.save(sys.argv[2]); print(S.size)
