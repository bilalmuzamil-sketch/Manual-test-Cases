#!/usr/bin/env python3
"""served_has.py <site address> "<words>" [name part of the code file, default CustomerCard] — does the code a site serves now hold these words? Prints version, file and YES/no; opens no session. Exit 0 yes, 1 no, 2 not found out. 29 Dec 2026, SV-15114 on Staging. The files hang under the start file (js/index…) two to three steps deep; the search follows WorkOrder and PartSale first."""
import re, sys, urllib.request
u, w = sys.argv[1].rstrip('/'), sys.argv[2]; part = sys.argv[3] if len(sys.argv) > 3 else 'CustomerCard'
get = lambda p: urllib.request.urlopen(urllib.request.Request(u + p, headers={'User-Agent': 'Mozilla/5.0', 'Cache-Control': 'no-cache'}), timeout=40).read().decode('utf-8', 'replace')
names = lambda t: {x.split('/')[-1] for x in re.findall(r'[\w./-]+\.js', t)}
try:
    h = get('/'); v = (re.search(r'app-version" content="([^"]+)', h) or [0, '?'])[1]; idx = re.search(r'src="/js/(index[^"]+)"', h)[1]; seen = {idx}; L = names(get('/js/' + idx)); hit = [n for n in L if n.startswith(part + '.')]; todo = [n for n in L if re.match(r'(WorkOrder|PartSale)\.', n)]
    for _ in range(3):
        if hit: break
        nxt = set()
        for n in todo:
            if n in seen: continue
            seen.add(n); nxt |= names(get('/js/' + n)); hit = [x for x in nxt if x.startswith(part + '.')]
            if hit: break
        todo = sorted(nxt, key=lambda x: not re.search('WorkOrder|Section|Customer', x))
    if not hit: print(v, 'no file', part, 'found in', len(seen), 'files'); sys.exit(2)
    yes = w in get('/js/' + hit[0]); print(v, 'YES' if yes else 'no', hit[0]); sys.exit(0 if yes else 1)
except Exception as e: print('no answer:', str(e)[:200]); sys.exit(2)
