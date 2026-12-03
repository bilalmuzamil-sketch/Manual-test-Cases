# QA lead, 3 Dec 2026: records are named after the QA branch code. Replace the old staging record names in the four release-day tests.
import json, sys, os, re, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms'))
from tms_client import TMS
t = TMS(); REP = [('ZZAUTOTEST SV-11638 ', 'Test-SV-11638 '), ('ZZAUTO-SV11638-A', 'Test-SV11638-A')]
res = set()
for r in [x for x in t.get_all('/projects/1/runs') if x['id'] in (59, 8) or x['id'] >= 64]:
    for it in t.get_all('/runs/%d/items' % r['id']):
        if it['case_id'] in (724041, 724087, 724092, 724099) and it.get('latest_result'): res.add(it['case_id'])
print('with results:', res); log = open('write2-log.jsonl', 'a')
for k in (724041, 724087, 724092, 724099):
    c = t.case(k); assert c['version_no'] in (7, 8) and c['updated_by'] == 4
    if k in res: print(k, 'skip'); continue
    f = {}
    for fld in ('preconditions', 'steps', 'expected'):
        v = c[fld] or ''; n = v
        for a, b in REP: n = n.replace(a, b)
        if n != v: f[fld] = n
    if not f: print(k, 'no change'); continue
    code, d = t.update_case(k, f); g = t.case(k); ok = all(g[x] == f[x] for x in f) and 'ZZAUTOTEST SV-11638' not in json.dumps(g)
    print(k, code, g['version_no'], 'OK' if ok else 'DIFF'); log.write(json.dumps({'case': str(k), 'op': 'rename-records-test-prefix', 'http': code, 'version': g['version_no'], 'readback': 'OK' if ok else 'DIFF', 'at': time.strftime('%H:%M:%S', time.gmtime())}) + '\n')
    for r in (59, 8):
        it = [i for i in t.get_all('/runs/%d/items' % r) if i['case_id'] == k]
        if it and not it[0].get('latest_result'): t.call('POST', '/runs/%d/items/update-version' % r, {'case_ids': [k]})
