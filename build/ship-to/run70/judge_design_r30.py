"""judge_design_r30.py — second full run (28 Dec 2026): after every design picture of tonight was looked at (tiles_design.py, 17 sheets, and the cut ones in full), writes judged-r30.json from the wording kept in judged-staging.json (same screens, same words). Prints lines without wording and lines that name a document number or a date of an earlier run: those are written by hand in OWN."""
import json, glob, os, re, fcntl
H = os.path.dirname(os.path.abspath(__file__)); t0 = float(open('/tmp/claude-0/shipto/r30.start').read()); O = json.load(open(H + '/judged-staging.json')); OWN = json.load(open(H + '/judge-design-r30-own.json')) if os.path.exists(H + '/judge-design-r30-own.json') else {}; N = {}
for i in json.load(open(H + '/../stg/run-lists.json'))['design']:
    fs = [f for f in glob.glob(f'/tmp/claude-0/out/st-g18*/*{i}*/result.json') if os.path.getmtime(f) > t0 and not json.load(open(f)).get('stopped')]
    if not fs: print('NO RUN', i); continue
    for l in json.load(open(max(fs, key=os.path.getmtime)))['lines']:
        if l['st'] == 'ok': continue
        k = f"{l['step']}.{l['k']}"; t = OWN.get(i, {}).get(k) or O.get(i, {}).get(k)
        if not t: print('NO TEXT', i, k, l['st'], l['exp'][:200]); continue
        if k not in OWN.get(i, {}) and re.search(r'\b[SP]2?-\d{3,}|CM-\d|\bDec\b|\b2[3-8] ', t): print('NUMBER', i, k, t[:300])
        N.setdefault(i, {})[k] = t
p = H + '/judged-r30.json'
with open(p + '.lock', 'w') as lk: fcntl.flock(lk, fcntl.LOCK_EX); d = json.load(open(p)) if os.path.exists(p) else {}; d.update(N); json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(N), 'tests', sum(map(len, N.values())), 'lines')
