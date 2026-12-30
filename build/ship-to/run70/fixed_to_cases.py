#!/usr/bin/env python3
"""fixed_to_cases.py — puts the new words of proposed-fixed-values-1230.json into e2e/cases/*.json (what the Ship To scripts follow), line by line at its own place, so the new text is run before it is written into TMS (Rule 173). Says which tests are not in the files or differ. 30 Dec 2026."""
import glob, json, os
H = os.path.dirname(os.path.abspath(__file__)); O = {str(o['id']): o for o in json.load(open(f'{H}/../proposed-fixed-values-1230.json')) if o['changes'] and o['auto'] != 3}; seen = {}; bad = []
for f in sorted(glob.glob(f'{H}/../e2e/cases/*.json')):
    raw = open(f).read(); C = json.loads(raw); hit = False
    for c in C if isinstance(C, list) else []:
        o = O.get(str(c.get('id')))
        if not o: continue
        at = []
        for k in sorted(c['exp'], key=int): at.append(None); at += [(k, i) for i in range(len(c['exp'][k]))]
        ok = True; new = json.loads(json.dumps(c))
        for x in o['changes']:
            if x['part'] == 'step':
                if x['no'] > len(c['steps']) or c['steps'][x['no'] - 1] not in (x['old'], x['new']): ok = False; bad.append((c['id'], os.path.basename(f), x['old'])); break
                new['steps'][x['no'] - 1] = x['new']
            else:
                q = at[x['no'] - 1] if x['no'] <= len(at) else None
                if not q or c['exp'][q[0]][q[1]] not in (x['old'], x['new']): ok = False; bad.append((c['id'], os.path.basename(f), x['old'], c['exp'][q[0]][q[1]] if q else None)); break
                new['exp'][q[0]][q[1]] = x['new']
        if ok: c.update(new); hit = True; seen.setdefault(str(c['id']), []).append(os.path.basename(f)[:-5])
    if hit: json.dump(C, open(f, 'w'), ensure_ascii=False, indent=None if '\n' not in raw.strip() else (1 if raw.startswith('[\n {') else 0 if raw.startswith('[\n{') else 2))
print(len(seen), 'of', len(O)); [print(*b) for b in bad]; print('missing', [i for i in O if i not in seen]); s = {}
for i, F in seen.items(): s.setdefault('+'.join(F), []).append(i)
for k, v in sorted(s.items()): print(k, len(v), '|'.join(v))
