#!/usr/bin/env python3
"""changed.py — tests whose words (what has to be there, steps, expected lines) are no longer the ones the scripts were made for (prepared.json), and tests the scripts do not know.
  changed.py             prints their ids (comma list) for start.sh and writes them with the reason to <round>/hold_changed.json: held back, not skipped
  changed.py --save      after fetch.py and 90-dry (refresh_words.sh): accepts the new words of every changed test whose set-up and steps the scripts understand; a test with a set-up of its own in special*.ts whose preconditions changed is NOT accepted by itself, somebody adapts special3.ts first
  changed.py --accept id,id   accepts these after that work (only when the dry check understands them)"""
import hashlib, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(H + '/cases.json')); key = lambda c: hashlib.sha256(json.dumps([c['pre'], c['steps'], c['exp']], ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]; F, FC = H + '/prepared.json', H + '/prepared-cases.json'; J = lambda f, d: json.load(open(f)) if os.path.exists(f) else d
P = J(F, {}); live = {c['id']: c for c in C}; L = {c['id']: 'words changed after the script was made' if c['id'] in P else 'new in the run, no script yet' for c in C if c['site'] == 'test' and P.get(c['id']) != key(c)}
if '--save' in sys.argv or '--accept' in sys.argv:
    old = {c['id']: c for c in J(FC, [])}; dry = J(H + '/dry.json', {}); take = sys.argv[sys.argv.index('--accept') + 1].split(',') if '--accept' in sys.argv else []; ok, no = [], {}
    for i in list(L):
        d = dry.get(i); c = live[i]
        if not d: no[i] = 'not in the dry check'
        elif d['setup'] or d['steps']: no[i] = 'not understood: ' + str((d['setup'] + d['steps'])[:2])[:200]
        elif i not in take and d.get('own') and (i not in old or old[i]['pre'] != c['pre']): no[i] = 'has a set-up of its own in special*.ts and its preconditions changed: check special3.ts, then changed.py --accept ' + i
        else: ok.append(i)
    for c in C:
        if c['id'] in ok or c['site'] != 'test': P[c['id']] = key(c); old[c['id']] = c
    P = {i: v for i, v in P.items() if i in live}; json.dump(P, open(F, 'w'), indent=0); json.dump([old[c['id']] for c in C if c['id'] in old], open(FC, 'w'), indent=0, ensure_ascii=False)
    print('accepted:', ' '.join(ok) or 'none', '| still held back:', len(no)); [print('  ', i, w) for i, w in no.items()]; sys.exit(1 if no else 0)
R = f"/tmp/claude-0/tp/final/{os.environ.get('TP_ROUND', 'final1')}"; os.makedirs(R, exist_ok=True); json.dump(L, open(R + '/hold_changed.json', 'w'), indent=0); print(','.join(L))
