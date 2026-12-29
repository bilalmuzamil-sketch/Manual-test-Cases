#!/usr/bin/env python3
"""changed.py — after the fresh read: tests whose words (what has to be there, steps, expected lines) are no longer the ones the scripts were made for (prepared.json, made by --save), and tests the scripts do not know. Prints their ids (comma list) for start.sh, writes them with the reason to <round>/hold_changed.json; they are held back, not skipped: adapt the script, then run them by id."""
import hashlib, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(H + '/cases.json')); key = lambda c: hashlib.sha256(json.dumps([c['pre'], c['steps'], c['exp']], ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]; F = H + '/prepared.json'
if '--save' in sys.argv: json.dump({c['id']: key(c) for c in C}, open(F, 'w'), indent=0); print(len(C), 'tests: the words the scripts were made for'); sys.exit()
P = json.load(open(F)); L = {c['id']: 'words changed after the script was made' if c['id'] in P else 'new in the run, no script yet' for c in C if 'staging' not in c['area'].lower() and P.get(c['id']) != key(c)}; R = f"/tmp/claude-0/tp/final/{os.environ.get('TP_ROUND', 'final1')}"
os.makedirs(R, exist_ok=True); json.dump(L, open(R + '/hold_changed.json', 'w'), indent=0); print(','.join(L))
