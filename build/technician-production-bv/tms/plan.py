# Dry run: reads every test live, builds plan.json (old and new texts), prints what changes, grouped. Nothing is written.
import sys, json, re, html, os, collections; sys.path.insert(0, '../../bill-to-bv/tms')
from concurrent.futures import ThreadPoolExecutor as P
os.chdir(os.path.dirname(os.path.abspath(__file__))); from tms_client import TMS; import rules as R
t = TMS(); SEC = set(range(10000216, 10000230)) | {10000232}
ids = sorted(c['id'] for c in t.get_all('/projects/1/cases') if c['section_id'] in SEC)
with P(4) as p: C = list(p.map(t.case, ids))
plan, g, left = {}, collections.defaultdict(list), []
for c in C:
    n = c['id'] - R.B
    if n in R.ASK | R.STAGING | R.HOLD: left.append(n); continue
    assert c['created_by'] == 4 and c['automation_status'] != 3, c['id']
    new = {'preconditions': R.pre(n, c['preconditions'] or ''), 'steps': R.steps(n, c['steps']), 'expected': R.expected(c['expected'])}
    plan[c['id']] = {'version_no': c['version_no'], 'title': c['title'], 'new': {k: v for k, v in new.items() if v != (c[k] or '')}, 'old': {k: c[k] for k in new}}
    for f in ('preconditions', 'steps'):
        a, b = [re.split(r'(?<=</li>)', x or '') for x in (c[f], new[f])]
        for l in b:
            if l not in a: g[(f, re.sub(r'TP-[\w-]+|\d[\d,.]*', '#', html.unescape(re.sub('<[^>]+>', '', l)))[:330])].append(n)
json.dump(plan, open('/tmp/claude-0/s/251706331645/scratchpad/techprod/plan.json', 'w')); print('suite', len(C), 'to write', len(plan), 'left', len(left), left)
for k, v in sorted(g.items(), key=lambda a: -len(a[1])): print(len(v), k[0][:4], k[1], v[:3])
