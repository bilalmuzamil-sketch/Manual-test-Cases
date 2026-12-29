#!/usr/bin/env python3
"""Ship To - 4 new tests (SV-15020) and the retirement line of 10005682; QA lead yes 29 Dec 2026;
adds the new tests to run 70 (union only). Dry run unless --apply."""
import sys, json, re, html, os
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
import tester_readiness_check as R
S = '/home/user/Manual-test-Cases/build/founder-mode/ship-to/phone-whole-2026-12-29'; RUN = 70; APPLY = '--apply' in sys.argv
F = ('title', 'template', 'preconditions', 'steps', 'steps_separated', 'expected', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer', 'refs')
TXT = ('title', 'preconditions', 'steps', 'expected')
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
same = lambda a, b, f: norm(a[f]) == norm(b[f]) if f in TXT else a[f] == b[f]
R.require(S); print('readiness gate passed')
t = TMS(log_path='ops.jsonl')
D = json.load(open(S + '/DRAFTS.json'))
B = json.load(open('snap-before.json'))
st = json.load(open('state.json')) if os.path.exists('state.json') else {'updated': [], 'moved': [], 'created': {}, 'added': [], 'repinned': []}
save = lambda: json.dump(st, open('state.json', 'w'), indent=1)
get = lambda i: (lambda d: d.get('data', d))(t.case(i))
assert all(v['kind'] == 'NEW' for v in D.values())
news = {k: v for k, v in D.items() if v['kind'] == 'NEW'}; titles = {}
for k, v in news.items():
    if k in st['created']: continue
    s = v['section_id']; titles.setdefault(s, None)
    if titles[s] is None: titles[s] = {c['title'] for c in t.get_all('/projects/1/cases', {'section_id': s})}
    if v['title'] in titles[s]: sys.exit('REFUSED: title exists: ' + v['title'])
    print('CREATE in', s, k, v['title'])
if not APPLY: print('DRY RUN'); sys.exit()
for k, v in news.items():
    if k in st['created']: continue
    body = {f: v[f] for f in TXT + ('refs',)}
    code, d = t.create_case(v['section_id'], case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get('data', d) or {}
    if code >= 300 or not d.get('id'): sys.exit('STOP create %s %s' % (k, code))
    st['created'][k] = d['id']; save(); b = get(d['id']); bad = [f for f in body if norm(b[f]) != norm(body[f])] + ([] if b['section_id'] == v['section_id'] else ['section'])
    t.log('verify_create', d['id'], 200, 'OK' if not bad else 'MISMATCH %s' % bad); print('created C%s %s %s %s' % (d['id'], k, v['title'], bad or 'OK'))
    if bad: sys.exit('STOP')
# 10005682: only the last line of Expected (the AUTOMATION marker) changes; its run entry and Skipped result stay as they are
RID = 10005682; OLD = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026'
NEWL = 'AUTOMATION: HOLD - retired on 12/29/2026 (QA lead): the New Work Order window always asks for an asset, so no user can create this situation'
if RID not in st['updated']:
    c = get(RID); b0 = B['cases'][str(RID)]
    if c['version_no'] != b0['version_no'] or c['expected'].count(OLD) != 1: sys.exit('STOP 10005682 changed since the photograph')
    json.dump(c, open('retired-copy-10005682.json', 'w'), ensure_ascii=False, indent=1)
    code, d = t.update_case(RID, {'expected': c['expected'].replace(OLD, NEWL)}); a = get(RID)
    bad = [f for f in F if f != 'expected' and not same(a, c, f)] + ([] if norm(a['expected']) == norm(c['expected'].replace(OLD, NEWL)) else ['expected'])
    t.log('retire_line', RID, code, 'OK' if not bad else 'MISMATCH %s' % bad); print('retired 10005682', code, bad or 'OK')
    if bad or code >= 300: sys.exit('STOP')
    st['updated'].append(RID); save()
add = [c for c in st['created'].values() if c not in st['added']]
if add:
    code, d = t.call('POST', '/runs/%d/items' % RUN, {'selection': {'mode': 'ids', 'case_ids': add}}); t.log('run_add_items', RUN, code, json.dumps(add))
    if code >= 300: sys.exit('STOP run add %s' % code)
    st['added'] += add; save()
it = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
print('in run 70:', all(c in it for c in st['created'].values()), 'items', len(it)); print('DONE')
