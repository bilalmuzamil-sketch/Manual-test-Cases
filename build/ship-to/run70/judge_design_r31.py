"""judge_design_r31.py — second full run (28 Dec 2026): after every design picture of tonight was looked at (tiles_design.py, 17 sheets, and the cut ones in full), writes judged-r31.json from the wording kept in judged-staging.json (same screens, same words). Prints lines without wording and lines that name a document number or a date of an earlier run: those are written by hand in OWN."""
import json, glob, os, re, fcntl
H = os.path.dirname(os.path.abspath(__file__)); t0 = float(open('/tmp/claude-0/shipto/r31.start').read()); O = json.load(open(H + '/judged-staging.json')); OWN = json.load(open(H + '/judge-design-r31-own.json')) if os.path.exists(H + '/judge-design-r31-own.json') else {}; N = {}
for i in ['10005845', '10005848', '10005861', '10005841', '10005862', '10005868', '10005863', '10005859', '10005870', '10005876', '10005897', '10005858', '10005898', '10005860', '10005899', '10005852', '10005853', '10005847', '10005867', '10005857', '10005856', '10005900', '10005875', '10005866', '10005851', '10005843', '10005844', '10005865', '10005864', '10005842', '10005854', '10005855']:
    fs = [f for f in glob.glob(f'/tmp/claude-0/out/st-g18*/*{i}*/result.json') if os.path.getmtime(f) > t0 and not json.load(open(f)).get('stopped')]
    if not fs: print('NO RUN', i); continue
    for l in json.load(open(max(fs, key=os.path.getmtime)))['lines']:
        if l['st'] == 'ok': continue
        k = f"{l['step']}.{l['k']}"; t = OWN.get(i, {}).get(k) or O.get(i, {}).get(k)
        if not t: print('NO TEXT', i, k, l['st'], l['exp'][:200]); continue
        if k not in OWN.get(i, {}) and re.search(r'\b[SP]2?-\d{3,}|CM-\d|\bDec\b|\b2[3-8] ', t): print('NUMBER', i, k, t[:300])
        N.setdefault(i, {})[k] = t
p = H + '/judged-r31.json'
with open(p + '.lock', 'w') as lk: fcntl.flock(lk, fcntl.LOCK_EX); d = json.load(open(p)) if os.path.exists(p) else {}; d.update(N); json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(N), 'tests', sum(map(len, N.values())), 'lines')
