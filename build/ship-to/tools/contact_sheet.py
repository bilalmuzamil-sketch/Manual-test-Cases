#!/usr/bin/python3
"""contact_sheet.py — a run's step pictures side by side on a few sheets, to look a test over quickly before posting. Usage: /usr/bin/python3 contact_sheet.py <name>=<run folder> …  → /tmp/claude-0/sheets/<name>-N.png"""
from PIL import Image, ImageDraw
import glob, os, re, sys
for a in sys.argv[1:]:
    k, r = a.split('=', 1); W = 900; ims = []
    for f in sorted(glob.glob(f'{r}/*/step-*.png'), key=lambda f: (int(re.search(r'step-(\d+)', f)[1]), f)):
        i = Image.open(f).convert('RGB'); i = i.resize((W, int(i.height * W / i.width))); i = i.crop((0, 0, W, min(i.height, 600))); ImageDraw.Draw(i).text((420, 4), os.path.basename(f), fill=(255, 0, 0)); ims.append(i)
    for s in range(0, len(ims), 6):
        c = ims[s:s + 6]; S = Image.new('RGB', (W * 2, sum(max(x.height for x in c[j:j + 2]) for j in range(0, len(c), 2))), 'white'); y = 0
        for j in range(0, len(c), 2):
            for n, x in enumerate(c[j:j + 2]): S.paste(x, (n * W, y))
            y += max(x.height for x in c[j:j + 2])
        S.save(f'/tmp/claude-0/sheets/{k}-{s // 6}.png'); print(f'/tmp/claude-0/sheets/{k}-{s // 6}.png', S.size)
