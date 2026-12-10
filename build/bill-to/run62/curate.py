"""curate.py — 10 Dec 2026: build a clean, renumbered picture set ev/<item>r from ev/<item> (drop pictures that are not evidence, e.g. AccountingHub reads
taken while its first sync was still running; fix marks). Usage: python3 curate.py <item> <keep n,n,…> ['{"n": {"title": …, "marks": [...]}}']
then annotate.py <item>r. Raw marks use 2× screen pixels (annotate.py)."""
import json, os, re, shutil, sys
item, keep = sys.argv[1], [int(x) for x in sys.argv[2].split(',')]; fix = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
src, dst = f'ev/{item}', f'ev/{item}r'; os.makedirs(dst, exist_ok=True)
m = {e['n']: e for e in json.load(open(src + '/marks.json'))}; out = []
for i, n in enumerate(keep, 1):
    e = dict(m[n]); e.update(fix.get(str(n), {})); f = os.path.basename(e['file']); nf = re.sub(r'^(Screenshot|QB)-\d+-', lambda x: f'{x.group(1)}-{i}-', f)
    shutil.copy(os.path.join(src, f), os.path.join(dst, nf)); e['file'] = os.path.abspath(os.path.join(dst, nf)); e['n'] = i; out.append(e)
json.dump(out, open(dst + '/marks.json', 'w'), indent=1); print(dst, [os.path.basename(e['file']) for e in out])
