"""fixmarks5.py — 9 Dec 2026: section 5 annotation boxes. The locked Bill To shows its value as plain text BELOW the label, so a box drawn from the
label alone misses the name — grow it to cover label + value. Deposits-tab rows are not a <tbody> (no box found) — use the first row's area
(CSS 308-1410 x 248-296 at 1440 wide, x2 for the 2x picture). Usage: python3 fixmarks5.py <item> …"""
import json, sys
ROW = [616, 496, 2204, 96]; HELD = [616, 300, 420, 60]
for it in sys.argv[1:]:
    f = f'ev/{it}/marks.json'; M = json.load(open(f))
    for m in M:
        for k in m['marks']:
            t = k['text']; b = k.get('b')
            if b and (t.startswith('Bill To reads') or t.startswith('Bill To BT-') or t.startswith('Still BT-') or t.startswith('First tab') or t.startswith('Locked Bill To')) and b[3] < 60: k['b'] = [b[0], b[1], max(b[2], 400), 105]
            if not b and m['tag'] in ('deposits', 'after-5'): k['b'] = ROW
            if not b and m['tag'] == 'after-7': k['b'] = HELD; k['text'] = 'No deposit held any more'
    json.dump(M, open(f, 'w'), indent=1); print(it, 'ok')
