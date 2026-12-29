#!/usr/bin/env python3
"""final/show.py <id|section words|new> … — a test's present text (final/cases.json) in short, for reading; "new" = the tests without an old copy, not Staging."""
import json, os, sys, re
H = os.path.dirname(os.path.abspath(__file__)); A = {c['id'] for c in json.load(open(H + '/../cases.json'))}
for c in json.load(open(H + '/cases.json')):
    if not any(a == c['id'] or a[-5:] == c['id'][-5:] or (a == 'new' and c['id'] not in A and 'Staging' not in c['area']) or (not a.isdigit() and a != 'new' and a.lower() in c['area'].lower()) for a in sys.argv[1:]): continue
    print(f"\n## {c['id']} {c['title']} [{c['area'][:12]}]"); [print(' P', p) for p in c['pre'] if not p.startswith('Make sure Technician Production was last left')]
    for i, s in enumerate(c['steps'], 1): print(f' {i}. {s}  =>', ' || '.join(c['exp'].get(str(i), [])))
