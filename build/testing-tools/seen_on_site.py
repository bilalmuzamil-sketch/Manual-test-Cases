#!/usr/bin/env python3
"""seen_on_site.py: which quoted screen texts in READY tests are in NO recording made on the site? (L0102)
  python3 build/testing-tools/seen_on_site.py <cases.json: id -> test> <walk folder> [walk folder ...]     exit 1 = some were never recorded
Give only folders with recordings of the site. A folder that also holds saved test texts makes every test match itself."""
import collections, html, json, os, re, sys
if len(sys.argv) < 3: sys.exit(__doc__)
N = lambda s: re.sub(r'\s+', ' ', html.unescape(s)).replace('“', '"').replace('”', '"').replace('’', "'").lower()
cases = json.load(open(sys.argv[1])); seen = ''; files = 0
for root in sys.argv[2:]:
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith(('.txt', '.log', '.csv')) and os.path.getsize(os.path.join(d, f)) < 5e6:
                t = open(os.path.join(d, f), errors='ignore').read(); files += 1
                if 'AUTOMATION: READY' in t: sys.exit(f'REFUSED: {os.path.join(d, f)} holds test texts, not a recording of the site')
                seen += ' ' + N(t)
missing, texts = collections.defaultdict(list), set()
for i, c in cases.items():
    if 'AUTOMATION: READY' not in (c.get('expected') or ''): continue
    t = N(re.sub(r'<[^>]+>', ' ', ' '.join(str(c.get(k) or '') for k in ('preconditions', 'steps', 'expected')))).split('last checked')[0]
    for q in {x.strip(' .,') for x in re.findall(r'"([^"]{3,120})"', t) if not re.match(r'tp-|test-', x)}:
        texts.add(q)
        if q not in seen: missing[q].append(i)
print(f'{files} recordings, {len(texts)} quoted texts, {len(missing)} never recorded, in {len({i for v in missing.values() for i in v})} tests')
for q, v in sorted(missing.items(), key=lambda x: -len(x[1])): print(f'  {q[:100]}  <- {", ".join("C" + i for i in v[:6])}')
sys.exit(1 if missing else 0)
