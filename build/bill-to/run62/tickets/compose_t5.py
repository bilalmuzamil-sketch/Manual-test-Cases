"""compose_t5.py — 10 Dec 2026, Bill To ticket for 296790 step 3: the QA site at 1600 px with text in Search (left, red: New drops to a second line)
beside the test's design picture at the same width (right, green: Search, Status, Customer chip and New on one line). Writes T5-asset-toolbar-wrap.png."""
from PIL import Image, ImageDraw, ImageFont
FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18); FR = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
qa = Image.open('../ev/296790/Screenshot-3-search.png').convert('RGB').resize((1600, 900), Image.LANCZOS).crop((560, 40, 1600, 300))
ds = Image.open('/tmp/claude-0/att/5029.png').convert('RGB').crop((560, 40, 1600, 300))
W = qa.width + ds.width + 60; H = qa.height + 170; o = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(o)
d.rectangle((0, 0, W, 46), fill=(246, 248, 250)); d.text((16, 13), 'Asset Work Orders tab at 1600 px with text in Search: where "New" sits', font=FB, fill=(20, 24, 32))
x1, x2, y = 20, qa.width + 40, 86
d.text((x1, 56), 'The QA site today (10 Dec 2026, build v26.48.3-eb29626)', font=FB, fill=(200, 35, 45)); d.text((x2, 56), "The test's design picture (same width, text in Search)", font=FB, fill=(21, 104, 60))
o.paste(qa, (x1, y)); o.paste(ds, (x2, y))
# QA: New (1474,115,92,36) in 1x page → crop (560,40): (914,75)-(1006,111); toolbar row (the search box … chip) y≈45-65
d.rectangle((x1 + 908, y + 68, x1 + 1012, y + 118), outline=(200, 35, 45), width=3); d.rectangle((x1 + 170, y + 30, x1 + 1035, y + 68), outline=(200, 35, 45), width=2)
# design: New at ~ (1475..1565, 85..117) → crop: (915..1005, 45..77)
d.rectangle((x2 + 170, y + 36, x2 + 1012, y + 84), outline=(21, 104, 60), width=3)
yy = y + qa.height + 14
for i, l in enumerate(['QA site: once text is typed, the search box widens and "New"', 'drops onto a second line under the Customer chip.']): d.text((x1, yy + i * 22), l, font=FR, fill=(200, 35, 45))
for i, l in enumerate(['Design: Search (with text), Status, "Customer: All customers"', 'and New stay on one line.']): d.text((x2, yy + i * 22), l, font=FR, fill=(21, 104, 60))
o.save('T5-asset-toolbar-wrap.png'); print(o.size)
