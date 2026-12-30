#!/usr/bin/env python3
"""compose.py — evidence pictures (repeat of 30 Dec 2026) of the speed test 10006320 from the browser's own film (e2e/tests/49-speed-film): 1 film strip of round 1, 2 all 22 technicians in a tall window, 3 the measurements. Times come from film.json, nothing is typed by hand."""
import json, os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)) + '/r1230'; A = json.load(open('/tmp/claude-0/tp/film/film.json')); T = json.load(open('/tmp/claude-0/tp/film-tall/film.json'))[0]
f = lambda n, b=True: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf', n); sec = lambda ms, d=2: f'{ms / 1000:.{d}f}'
G, INK, GREY = (27, 126, 63), (32, 33, 36), (95, 99, 104)
def strip(folder, items, out, title, crop, w):
    P = [(Image.open(f'/tmp/claude-0/tp/{folder}/{i}').convert('RGB').crop(crop), t, s) for i, t, s in items]; h = int(w * P[0][0].height / P[0][0].width); W = Image.new('RGB', (len(P) * (w + 24) + 24, h + 210), 'white'); d = ImageDraw.Draw(W); d.text((24, 22), title, font=f(26), fill=INK)
    for k, (im, t, s) in enumerate(P): x = 24 + k * (w + 24); d.rectangle((x, 78, x + w, 164), fill=(232, 245, 237) if k else (241, 243, 244)); d.text((x + 14, 86), t, font=f(28), fill=G if k else INK); d.text((x + 14, 126), s, font=f(20, False), fill=INK); W.paste(im.resize((w, h), Image.LANCZOS), (x, 176)); d.rectangle((x, 176, x + w, 176 + h), outline=(200, 203, 207), width=2)
    W.save(f'{H}/{out}'); print(out, W.size)
r = A[0]; F = r['frames']; bef = [x for x in F if x['ms'] < 0][-1]; op = next(x for x in F if x['ms'] >= r['openMs']); ln = next(x for x in F if x['ms'] >= r['linesMs'])
strip('film', [(bef['f'], 'Before the click', 'Every technician is closed'), (op['f'], f'{sec(op["ms"])} seconds after the click', 'Every technician on the screen is open, with a loading sign'), (ln['f'], f'{sec(ln["ms"])} seconds after the click', 'The loading signs are gone, the lines show')], '1-film.png', 'Expand all, South Dallas Service Center, Last year: three frames of the browser\'s own film', (240, 62, 1700, 1000), 1060)
full = T['frames'][4]; b2 = [x for x in T['frames'] if x['ms'] < 0][-1]
strip('film-tall', [(b2['f'], 'Before the click', 'All 22 rows, Unassigned to Zachary Thomas, closed'), (full['f'], f'{sec(full["ms"])} seconds after the click', 'All 22 rows open, a loading sign under each')], '2-all-22.png', 'The same click in a very tall window, so that all 22 rows fit in one picture', (240, 62, 1700, 2450), 1300)
R = [('Round', 'Clicked at (UTC, 30 Dec 2026)', 'Every technician on screen open after', 'Lines on screen after')] + [(str(x['round']), x['at'][11:22], f'{sec(x["openMs"], 3)} s', f'{sec(x["linesMs"])} s') for x in A] + [('Tall window', T['at'][11:22], f'all 22: {sec(full["ms"])} s (first frame that shows them all)', f'{sec(T["linesMs"])} s')]
W = Image.new('RGB', (1900, 560), 'white'); d = ImageDraw.Draw(W); d.text((30, 26), 'Measurements inside the page: from the click on "Expand all" until every technician is open', font=f(28), fill=INK); X = (30, 270, 760, 1500)
for k, row in enumerate(R):
    y = 100 + k * 70
    if k: d.rectangle((20, y - 14, 1880, y + 46), fill=(232, 245, 237) if k % 2 else 'white')
    for x, t in zip(X, row): d.text((x, y), t, font=f(24, k == 0 or x == X[2]), fill=G if k and x == X[2] else INK)
d.text((30, 470), 'Limit: 1 second (S6-R18). Year of work at South Dallas Service Center: 12,326 lines, 22 rows. Each round on a fresh page.', font=f(22, False), fill=GREY); W.save(H + '/3-measurements.png')
json.dump({'rounds': [{k: v for k, v in x.items() if k != 'frames'} for x in A], 'tall': {k: v for k, v in T.items() if k != 'frames'}, 'all22_first_frame_ms': full['ms'], 'film_first_open_frame_ms': op['ms']}, open(H + '/measurements.json', 'w'), indent=1)
