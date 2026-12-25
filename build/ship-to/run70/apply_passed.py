#!/usr/bin/env python3
"""apply_passed.py — Rule 173: writes the proposed corrections of edit_1225.py into the library ONLY for tests whose newest literal run (result folders matching the tag) passed with exactly that text.
Usage: python3 apply_passed.py <tag, e.g. lb> [--since <epoch>] [--looked id,id] [--apply] [--script edit_1225.py]"""
import glob, json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{H}/../../testing-tools'); import corrected_case_gate as G
tag = sys.argv[1]; since = float(sys.argv[sys.argv.index('--since') + 1]) if '--since' in sys.argv else 0; sc = sys.argv[sys.argv.index('--script') + 1] if '--script' in sys.argv else 'edit_1225.py'
LK = sys.argv[sys.argv.index('--looked') + 1].split(',') if '--looked' in sys.argv else []
P = json.load(open(f"{H}/edits-1225/proposed{'-b' if 'b.py' in sc else '-c' if 'c.py' in sc else ''}.json")); best = {}
for f in glob.glob(f'/tmp/claude-0/out/st-[sg][0-9][0-9]{tag}*/*/result.json'):
    m = os.path.getmtime(f)
    if m < since: continue
    j = json.load(open(f))
    if j['id'] in P and (j['id'] not in best or m > best[j['id']][0]): best[j['id']] = (m, j, f)
good = []; look = []
for i, (m, j, f) in sorted(best.items()):
    w = G.why_not(j, LK); t = j.get('text'); p = P[i]
    if not w:
        if 'preconditions' in p and G.words(t['pre']) != G.words(G.plain(p['preconditions'])): w = 'the set-up that was run is not the proposed set-up'
        a = G.words(t['steps']) + G.words([l for k in sorted(t['exp'], key=int) for l in t['exp'][k]]); b = G.words(G.plain(p['steps'])) + G.words(G.plain(p['expected']))
        if not w and a != b: w = 'the text that was run is not the proposed text'
    if w: print(i, 'NOT ready:', w); continue
    good.append(i); s = {l['st'] for l in j['lines']}
    if s & {'look', 'doubt'}: look.append(i)
print(len(P), 'proposed;', len(best), 'run;', len(good), 'passed; pictures to look at:', look); done = {i for i in good if os.path.exists(f'{H}/edits-1225/{i}-before.json') and sc == 'edit_1225.py'}; good = [i for i in good if i not in done]; print(len(done), 'already written;', len(good), 'to write'); print(' '.join(good))
if '--apply' in sys.argv and good: subprocess.run([sys.executable, f'{H}/{sc}', '--only', ','.join(good), '--apply'])
