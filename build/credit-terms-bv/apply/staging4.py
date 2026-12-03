# Rule 121 (QA lead, 3 Dec 2026): the four "release-day" tests are done on staging, not production. Preconditions, the
# last-checked line and the AUTOMATION line change; steps and Expected text stay. Guard: version 5, no result in any run.
import json, sys, os, re, time, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms'))
from tms_client import TMS
t = TMS(); IDS = [int(x) for x in os.environ.get('IDS', '724041,724087,724092,724099').split(',')]
res = set()
for r in t.get_all('/projects/1/runs'):
    for it in t.get_all('/runs/%d/items' % r['id']):
        if it['case_id'] in IDS and it.get('latest_result'): res.add(it['case_id'])
print('with results:', res)
REP = [('Sign in to production (the live app, app.shopview.com)', 'Sign in to staging (app.staging.shopview.com)'),
       ('before the release reached production', 'before the Credit Terms release reached staging'), ('Before the release reached production', 'Before the Credit Terms release reached staging'),
       ('the production test organization', 'the staging organization'),
       ('on production', 'on staging')]
MK = 'AUTOMATION: HOLD - needs the before values taken on staging before Credit Terms reaches staging; run on staging after it arrives'
log = open('write2-log.jsonl', 'a')
for k in IDS:
    if k in res: print(k, 'skip: has a result'); continue
    c = t.case(k); assert c['version_no'] == 5 and c['updated_by'] == 4, (k, c['version_no'])
    p = c['preconditions']
    for a, b in REP: p = p.replace(html.escape(a, quote=False).replace('"', '&#34;'), b).replace(a, b)
    assert 'production' not in html.unescape(re.sub(r'<[^>]+>', ' ', p)), (k, p)
    e = c['expected']
    e = re.sub(r'(not yet seen on that build: [^<]*?)the production steps\.', r'\1the steps on staging (Credit Terms has not reached staging yet).', e)
    e = re.sub(r'<p>AUTOMATION: HOLD - needs the before [^<]*</p>', '<p>' + MK + '</p>', e)
    assert e.count('AUTOMATION:') == 1 and 'staging' in e
    code, d = t.update_case(k, {'preconditions': p, 'expected': e}); g = t.case(k)
    ok = g['expected'] == e
    print(k, code, g['version_no'], 'OK' if ok else 'DIFF')
    log.write(json.dumps({'case': str(k), 'op': 'rule121-staging', 'http': code, 'version': g['version_no'], 'readback': 'OK' if ok else 'DIFF', 'at': time.strftime('%H:%M:%S', time.gmtime())}) + '\n')
    for r in (59, 8):
        it = [i for i in t.get_all('/runs/%d/items' % r) if i['case_id'] == k]
        if it and not it[0].get('latest_result'): t.call('POST', '/runs/%d/items/update-version' % r, {'case_ids': [k]})
