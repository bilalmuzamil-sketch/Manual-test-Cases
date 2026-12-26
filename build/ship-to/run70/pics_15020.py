"""pics_15020.py — 26 Dec 2026: pictures for the passed comment of SV-15020: the Ship To banner before (Staging) and now (its test site), stacked, with a numbered sentence above each crop. Usage: /usr/bin/python3 pics_15020.py → /tmp/claude-0/shipto/sv15020/N.png"""
from PIL import Image, ImageDraw, ImageFont
import os
S = '/tmp/claude-0/shipto/'; T = os.path.dirname(os.path.abspath(__file__)) + '/tickets/phone-breaks-in-banner/'; F = lambda n, b='-Bold': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n); G, R = (27, 126, 63), (211, 47, 47)
def make(out, title, parts):
    ims = []
    for src, y0, y1, txt, good, box in parts:
        i = Image.open(src).convert('RGB'); k = i.width / 1654; c = i.crop((int(90 * k), int(y0 * k), int(1560 * k), int(y1 * k))).resize((1800, int((y1 - y0) * 1800 / 1470)), Image.LANCZOS); ims.append((c, txt, good, [(v - o) * 1800 / 1470 for v, o in zip(box, (90, y0, 0, 0))]))
    h = 74 + sum(60 + i.height + 24 for i, *_ in ims); o = Image.new('RGB', (1840, h), 'white'); d = ImageDraw.Draw(o); d.rectangle((0, 0, 1840, 56), fill=(243, 244, 246)); d.text((20, 10), title, font=F(30), fill='black'); assert d.textlength(title, font=F(30)) < 1800; y = 74
    for n, (i, txt, good, b) in enumerate(ims, 1):
        col = G if good else R; d.ellipse((24, y + 4, 62, y + 42), fill=col); d.text((43, y + 23), str(n), font=F(24), fill='white', anchor='mm'); d.text((76, y + 7), txt, font=F(27, ''), fill=col); assert d.textlength(txt, font=F(27, '')) < 1740, txt; y += 54
        o.paste(i, (20, y)); d.rectangle((20, y, 1820, y + i.height), outline=(209, 213, 219)); x0, y0 = 20 + b[0], y + b[1]; d.rounded_rectangle((x0, y0, x0 + b[2], y0 + b[3]), 8, outline=col, width=5); y += i.height + 30
    o.save(S + 'sv15020/' + out); print(out, o.size)
if __name__ == '__main__':
    import json; [make(**p) for p in json.load(open(S + 'sv15020/parts.json'))]
