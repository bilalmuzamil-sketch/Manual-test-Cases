#!/usr/bin/env python3
"""Ship To - TMS write approved by the QA lead on 23 Dec 2026 ("Yes, do all of it for Ship To"): 2 cases edited (C10007897, C10005674), 9 created,
the 9 added to run 70 (union only). Dry run unless --apply. Refuses if a case changed since the drafts were made or since the photograph, or a gate fails.
Run entries: both edited cases move to the newest wording, results kept (approved by name)."""
import sys, json, re, html, os
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
import tester_readiness_check as R
S = '/home/user/Manual-test-Cases/build/founder-mode/ship-to/answers-50-51-2026-12-23'; RUN = 70; APPLY = '--apply' in sys.argv
F = ('title', 'template', 'preconditions', 'steps', 'steps_separated', 'expected', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer', 'refs')
TXT = ('title', 'preconditions', 'steps', 'expected')
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
same = lambda a, b, f: norm(a[f]) == norm(b[f]) if f in TXT else a[f] == b[f]
R.require(S); print('readiness gate passed')
t = TMS(log_path='ops.jsonl')
SKIP = {'10007903', '10005890', '10007895'}  # QA lead, 23 Dec: the build verification session handles these three
D = {k: v for k, v in json.load(open(S + '/DRAFTS-V38.json')).items() if k not in SKIP}
B = json.load(open('snap-before.json'))
DL = {c['id']: c for c in json.load(open(S + '/tms-live.json'))['cases']}
st = json.load(open('state.json')) if os.path.exists('state.json') else {'updated': [], 'moved': [], 'created': {}, 'added': [], 'repinned': []}
save = lambda: json.dump(st, open('state.json', 'w'), indent=1)
get = lambda i: (lambda d: d.get('data', d))(t.case(i))
plan, copies = {}, {}
for v in [v for v in D.values() if v['kind'] == 'CHANGE']:
    i = v['id']
    if i in st['updated']: continue
    live = get(i); copies[i] = live; was = B['case_state'][str(i)]
    if any(live[k] != was[k] for k in was) or live['version_no'] != DL[i]['version_no']: sys.exit('REFUSED: C%d changed since the drafts/photograph' % i)
    if live['automation_status'] != 1: sys.exit('REFUSED: C%d is flagged Automated' % i)
    new = {k: live[k] for k in F if live.get(k) is not None}; new.update({k: v[k] for k in TXT + ('refs',)})
    plan[i] = new; print('UPDATE C%d v%s' % (i, live['version_no']), [k for k in new if not same(new, live, k)], 'move %s->%s' % (live['section_id'], v['section_id']) if live['section_id'] != v['section_id'] else '')
if copies and not os.path.exists('before-copy.json'): json.dump(copies, open('before-copy.json', 'w'), indent=1, ensure_ascii=False)
news = {k: v for k, v in D.items() if v['kind'] == 'NEW'}; titles = {}
for k, v in news.items():
    if k in st['created']: continue
    s = v['section_id']; titles.setdefault(s, None)
    if titles[s] is None: titles[s] = {c['title'] for c in t.get_all('/projects/1/cases', {'section_id': s})}
    if v['title'] in titles[s]: sys.exit('REFUSED: title exists: ' + v['title'])
    print('CREATE in', s, k, v['title'])
if not APPLY: print('DRY RUN'); sys.exit()
for i, new in plan.items():
    code, _ = t.update_case(i, case_payload(**new)); b = get(i); bad = [k for k in new if not same(new, b, k)]
    t.log('verify_update', i, code, 'OK v%s' % b['version_no'] if not bad else 'MISMATCH %s' % bad)
    if code >= 300 or bad: sys.exit('STOP C%d %s %s' % (i, code, bad))
    st['updated'].append(i); save(); print('updated C%d v%s' % (i, b['version_no']))
for v in [v for v in D.values() if v['kind'] == 'CHANGE' and v['section_id'] != v['old_section']]:
    i = v['id']
    if i in st['moved']: continue
    t.move_case(i, v['section_id']); ok = get(i)['section_id'] == v['section_id']; t.log('verify_move', i, 200, 'OK' if ok else 'MISMATCH')
    if not ok: sys.exit('STOP move %d' % i)
    st['moved'].append(i); save(); print('moved C%d' % i)
for k, v in news.items():
    if k in st['created']: continue
    body = {f: v[f] for f in TXT + ('refs',)}
    code, d = t.create_case(v['section_id'], case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get('data', d) or {}
    if code >= 300 or not d.get('id'): sys.exit('STOP create %s %s' % (k, code))
    st['created'][k] = d['id']; save(); b = get(d['id']); bad = [f for f in body if norm(b[f]) != norm(body[f])] + ([] if b['section_id'] == v['section_id'] else ['section'])
    t.log('verify_create', d['id'], 200, 'OK' if not bad else 'MISMATCH %s' % bad); print('created C%s %s %s %s' % (d['id'], k, v['title'], bad or 'OK'))
    if bad: sys.exit('STOP')
add = [c for c in st['created'].values() if c not in st['added']]
if add:
    code, d = t.call('POST', '/runs/%d/items' % RUN, {'selection': {'mode': 'ids', 'case_ids': add}}); t.log('run_add_items', RUN, code, json.dumps(add))
    if code >= 300: sys.exit('STOP run add %s' % code)
    st['added'] += add; save()
it = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
free = [i for i in st['updated'] if i in it and i not in st['repinned']]
if free:
    code, _ = t.call('POST', '/runs/%d/items/update-version' % RUN, {'case_ids': free}); t.log('update_run_item_versions', RUN, code, json.dumps(free))
    if code >= 300: sys.exit('STOP repin')
    st['repinned'] += free; save()
print('keep pinned version (have a result):', [i for i in st['updated'] if i not in st['repinned']])
print('in run 70:', all(c in it for c in st['created'].values()), 'items', len(it)); print('DONE')
