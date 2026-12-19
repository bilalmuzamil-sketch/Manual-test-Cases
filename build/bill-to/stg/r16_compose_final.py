"""r16_compose_final.py — 19 Dec 2026 copy of r16_compose.py for the final Staging pass (no path changes needed). 16 Dec 2026: put two or more pictures SIDE BY SIDE in one landscape picture (Rule 116), each under its own label band
(e.g. "BEFORE the release — saved 9 Dec 2026" | "NOW — Staging v26.50.2-abda213, 16 Dec 2026"), for the before-vs-after release-day results.
Run with /usr/bin/python3 (L0729). Usage: r16_compose.py OUT.png "label 1" in1.png "label 2" in2.png [...] [--h 1500]
Optional crop per panel: in.png@x,y,w,h (source pixels)."""
import sys
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; H = 1500
if '--h' in a: i = a.index('--h'); H = int(a[i + 1]); del a[i:i + 2]
out, pairs = a[0], list(zip(a[1::2], a[2::2]))
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
ims = []
for lab, p in pairs:
    crop = None
    if '@' in p: p, cs = p.split('@'); crop = tuple(int(v) for v in cs.split(','))
    im = Image.open(p).convert('RGB')
    if crop: x, y, w, h = crop; im = im.crop((x, y, x + w, y + h))
    im = im.resize((max(1, round(im.width * H / im.height)), H), Image.LANCZOS); ims.append((lab, im))
GAP, BAND = 30, 70
W = sum(im.width for _, im in ims) + GAP * (len(ims) + 1)
canvas = Image.new('RGB', (W, H + BAND + GAP * 2), (255, 255, 255)); d = ImageDraw.Draw(canvas); x = GAP
for lab, im in ims:
    d.rectangle([x, GAP, x + im.width, GAP + BAND], fill=(33, 37, 41)); d.text((x + 16, GAP + 16), lab, font=f, fill=(255, 255, 255))
    canvas.paste(im, (x, GAP + BAND)); d.rectangle([x, GAP + BAND, x + im.width, GAP + BAND + H], outline=(200, 200, 200), width=2); x += im.width + GAP
canvas.save(out); print(out, canvas.size)
