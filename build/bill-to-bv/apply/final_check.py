# Fresh read of every Bill To test (folder 10000025 and below) after both write rounds: stamp, marker, gates, run 62 versions.
import json, sys, re, html, collections, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms')); from tms_client import TMS
t = TMS(); S = json.load(open(sys.argv[1])); ids = list(S['cases'])
B = {k: t.case(int(k)) for k in ids}
json.dump(B, open(sys.argv[2], 'w'))
rel = set(open('release-day-ids.txt').read().split())
c = collections.Counter(); bad = []
for k, x in B.items():
    e = x['expected'] or ''; m = re.findall(r'AUTOMATION:[^<]*', e); mk = html.unescape(m[-1]) if m else 'NONE'
    who = 'vladimir' if x['created_by'] == 2 else ('release-day' if k in rel else 'ours')
    st = 'qb1-full' if 'Last checked against build v26.48.3-eb29626 (QA site qb1)' in e else ('qb1-partly' if 'Partly checked against build v26.48.3-eb29626 (QA site qb1)' in e else 'no-qb1-stamp')
    c[(who, st, mk[:60])] += 1
    if who == 'ours' and st == 'no-qb1-stamp': bad.append(k)
for kk, n in sorted(c.items()): print(n, kk)
print('ours without a qb1 line:', bad)
items = t.get_all('/runs/62/items'); vmap = {str(i['case_id']): i for i in items}
print('run 62 entries', len(items))
