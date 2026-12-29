#!/usr/bin/env python3
"""served_has.py <site address> "<words>" [chunk name part, default CustomerCard] — does the code a site serves now hold these words? Prints the version, the file and yes/no; opens no session. Exit 0 yes, 1 no, 2 not found out. Made 29 Dec 2026 for SV-15114 on Staging."""
import re, sys, urllib.request
u, w = sys.argv[1].rstrip('/'), sys.argv[2]; part = sys.argv[3] if len(sys.argv) > 3 else 'CustomerCard'
def get(p):
    r = urllib.request.Request(u + p, headers={'User-Agent': 'Mozilla/5.0', 'Cache-Control': 'no-cache'}); return urllib.request.urlopen(r, timeout=40).read().decode('utf-8', 'replace')
try:
    h = get('/?x=1'); v = (re.search(r'app-version" content="([^"]+)', h) or [0, '?'])[1]; todo = re.findall(r'(?:src|href)="(/[^"]+\.js)"', h); seen = set(); hit = []
    for depth in range(3):
        nxt = []
        for f in todo:
            if f in seen or len(seen) > 60: continue
            seen.add(f); t = get(f); base = f.rsplit('/', 1)[0]
            for m in set(re.findall(r'["\'`(](?:\./|/?assets/|/)?([\w.-]*' + part + r'[\w.-]*\.js)', t)): nxt.append(base + '/' + m)
            if depth == 0 and not nxt: nxt += [base + '/' + m for m in set(re.findall(r'(?:from|import)\s*["\']\./([\w.-]+\.js)', t))]
        new = [f for f in dict.fromkeys(nxt) if part in f]; hit += [f for f in new if f not in hit]; todo = nxt
        if hit: break
    if not hit: print(v, 'no file with', part, 'found in', len(seen), 'files'); sys.exit(2)
    yes = [f for f in hit if w in get(f)]; print(v, 'YES' if yes else 'no', (yes or hit)[0]); sys.exit(0 if yes else 1)
except Exception as e: print('no answer:', str(e)[:200]); sys.exit(2)
