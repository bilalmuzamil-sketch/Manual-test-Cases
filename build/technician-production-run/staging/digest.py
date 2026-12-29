#!/usr/bin/env python3
"""digest.py <snapshot folder> — makes the small copy of a "before" reading that may be committed (public repository: no customer or staff names): per test the filters, the columns, the totals, the number of rows, a fingerprint of every row and every number of the row. Writes before/<test>.json and before/LIST.md with the pictures (which stay in the snapshot folder) and their fingerprints."""
import glob, hashlib, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]; O = H + '/before'; os.makedirs(O, exist_ok=True); fp = lambda t: hashlib.sha256(t.encode()).hexdigest()[:12]; num = lambda c: bool(re.fullmatch(r'[-−+$(]*[\d,.]+[%)]*|N/A|—|', c.strip())) or bool(re.fullmatch(r'(S|CM|P|INV|PI)[\w]*-\d+', c.strip()))
DROP = {'10008637': ('Demand', 'Last Sale', 'On Hand')}   # these three columns of Parts Velocity speak of today, not of the picked dates (and the attached pictures do not show them)
def stable(i, t):
    if not t or i not in DROP: return t
    k = [n for n, h in enumerate(t['heads']) if h not in DROP[i]]
    if len(k) == len(t['heads']): return t
    return {**t, 'heads': [t['heads'][n] for n in k], 'rows': [[r[n] for n in k if n < len(r)] for r in t['rows']]}
def table(t): return None if not t else {'id': t['id'], 'heads': t['heads'], 'count': len(t['rows']), 'capped': t.get('capped'), 'gap': t.get('gap'), 'totals': t['totals'], 'rows': [[fp('|'.join(r)), [c if num(c) else '~' for c in r]] for r in t['rows']]}
def clean(o):
    if isinstance(o, dict): return {k: (table(v) if k == 'table' else clean(v)) for k, v in o.items()}
    if isinstance(o, list): return [clean(x) for x in o]
    return o
L = []
for f in sorted(glob.glob(D + '/*.json')):
    o = json.load(open(f)); i = o['id']; o['table'] = stable(i, o['table']) if 'table' in o else None; d = clean({k: v for k, v in o.items() if v is not None})
    if 'opened' in d: d['opened'] = {'heads': o['opened']['heads'], 'rows': [fp('|'.join(r)) for r in o['opened']['rows']], 'totals': o['opened']['totals']}; d['pinned'] = o['pinned']
    if i == '10008099': d['jobs'] = {w: {'lead': fp(j['lead']), 'lines': fp(j['lines']), 'reads': ' '.join(re.findall(r'\d+\.\d+ / \d+\.\d+|Approved|Complete|Closed \w+ \d+, \d+', j['lines']))} for w, j in o['jobs'].items()}; d['chips'] = [j['reads'] for j in d['jobs'].values()]   # a real technician's name stands on that page
    if i == '10008667': d['chips'] = [c.split(', first')[0] for c in o['chips']]   # the first rows name customers
    if 'cards' in d: d['cards'] = fp(o['cards'])
    json.dump(d, open(f'{O}/{i}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    pics = sorted(os.path.basename(p) for p in glob.glob(f'{D}/{i}-*.png')); n = len((o.get('table') or {}).get('rows', [])) if o.get('table') else ''
    L.append(f"| {i} | {o.get('name', '')} | {o['at'][:16].replace('T', ' ')} | {o['version']} | {n} | {', '.join(f'{p} {hashlib.sha256(open(D + chr(47) + p, chr(114) + chr(98)).read()).hexdigest()[:8]}' for p in pics)} |")
open(O + '/LIST.md', 'w').write(f'# "Before" readings on Staging, read only\n\nLocation Staging Heavy Duty - 9919, clock America/Edmonton, window 1,700 x 1,000. Full text and pictures: `{D}` (not committed: they show customer and staff names); here are filters, columns, totals, numbers and a fingerprint of every row.\n\n| Test | Page | Read (UTC) | Staging version | Rows | Pictures (fingerprint) |\n|---|---|---|---|---|---|\n' + '\n'.join(L) + '\n'); print(len(L), 'readings', sum(os.path.getsize(f) for f in glob.glob(O + '/*.json')) // 1024, 'KB')
