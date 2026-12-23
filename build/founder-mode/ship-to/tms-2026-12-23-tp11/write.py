#!/usr/bin/env python3
"""Ship To - TMS write approved by the QA lead on 23 Dec 2026 ("Yes, do both for Ship To"):
(1) step 4 of C293-C299 (another person's cases, owner's format kept, Rule 143; C295 is Automated: tell Vlad), (2) C10007815 + 5 new cases + run 70.
Dry run unless --apply. Refuses if anything changed since the photograph (snap-before.json) or the gates fail."""
import sys, json, re, html, os
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
import tester_readiness_check as R
S = '/home/user/Manual-test-Cases/build/founder-mode/ship-to/techplan-2026-12-23'; RUN = 70; APPLY = '--apply' in sys.argv
F = ('title', 'template', 'preconditions', 'steps', 'steps_separated', 'expected', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer', 'refs')
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def same(a, b, f): return [(norm(x['content']), norm(x['expected'])) for x in a[f] or []] == [(norm(x['content']), norm(x['expected'])) for x in b[f] or []] if f == 'steps_separated' else (norm(a[f]) == norm(b[f]) if f in ('title', 'preconditions', 'steps', 'expected') else a[f] == b[f])
R.require(S); print('readiness gate passed')
t = TMS(log_path='ops.jsonl'); D = json.load(open(S + '/DRAFTS-TP11.json')); B = json.load(open('snap-before.json'))
st = json.load(open('state.json')) if os.path.exists('state.json') else {'updated': [], 'created': {}, 'added': [], 'repinned': []}
save = lambda: json.dump(st, open('state.json', 'w'), indent=1)
get = lambda i: (lambda d: d.get('data', d))(t.case(i))
plan = {}; copies = {}
for i in [10007815] + list(range(293, 300)):
    if i in st['updated']: continue
    live = get(i); copies[i] = live; was = B['case_state'][str(i)]
    if any(live[k] != was[k] for k in was): sys.exit('REFUSED: C%d changed since the photograph' % i)
    new = {k: live[k] for k in F if k in live and live[k] is not None}
    if i == 10007815:
        d = D[str(i)]; assert norm(d['title']) == norm(live['title']) and norm(d['steps']) == norm(live['steps'])
        new.update(preconditions=d['preconditions'], expected=d['expected'])
    else:
        s = json.loads(json.dumps(live['steps_separated'])); x = s[3]
        c = x['content'].replace(' and confirm with &#34;Close&#34;', ''); e = x['expected'].replace('<li>A confirmation dialog opens</li>\n<li>Both confirmation dialog and Edit Customer dialog close</li>', '<li>Edit Customer dialog closes at once, with no question</li>')
        assert c != x['content'] and e != x['expected'], i
        x['content'], x['expected'] = c, e; new['steps_separated'] = s
        assert [j for j in range(len(s)) if s[j] != live['steps_separated'][j]] == [3]
    plan[i] = new; print('UPDATE C%d' % i, [k for k in new if new[k] != live[k]], '' if i > 999 else norm(new['steps_separated'][3]['content']) + ' => ' + norm(new['steps_separated'][3]['expected']))
if not os.path.exists('before-copy.json'): json.dump(copies, open('before-copy.json', 'w'), indent=1, ensure_ascii=False)
news = {k: v for k, v in D.items() if v['kind'] == 'NEW'}
for k, v in news.items():
    if k in st['created']: continue
    if v['title'] in {c['title'] for c in t.get_all('/projects/1/cases', {'section_id': v['section_id']})}: sys.exit('REFUSED: title exists: ' + v['title'])
    print('CREATE in', v['section_id'], v['title'])
if not APPLY: print('DRY RUN'); sys.exit()
for i, new in plan.items():
    code, _ = t.update_case(i, case_payload(allow_automated=(i == 295), **new)); b = get(i); bad = [k for k in new if not same({k: new[k]}, b, k)]
    t.log('verify_update', i, code, 'OK v%s' % b['version_no'] if not bad else 'MISMATCH %s' % bad)
    if code >= 300 or bad: sys.exit('STOP C%d %s %s' % (i, code, bad))
    st['updated'].append(i); save(); print('updated C%d v%s auto %s' % (i, b['version_no'], b['automation_status']))
for k, v in news.items():
    if k in st['created']: continue
    body = {f: v[f] for f in ('title', 'preconditions', 'steps', 'expected', 'refs')}
    code, d = t.create_case(v['section_id'], case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get('data', d) or {}
    if code >= 300 or not d.get('id'): sys.exit('STOP create %s %s' % (k, code))
    st['created'][k] = d['id']; save(); b = get(d['id']); bad = [f for f in body if norm(b[f]) != norm(body[f])] + ([] if b['section_id'] == v['section_id'] else ['section'])
    t.log('verify_create', d['id'], 200, 'OK' if not bad else 'MISMATCH %s' % bad); print('created C%s %s %s' % (d['id'], v['title'], bad or 'OK'))
    if bad: sys.exit('STOP')
add = [c for c in st['created'].values() if c not in st['added']]
if add:
    code, d = t.call('POST', '/runs/%d/items' % RUN, {'selection': {'mode': 'ids', 'case_ids': add}}); t.log('run_add_items', RUN, code, json.dumps(add))
    if code >= 300: sys.exit('STOP run add %s' % code)
    st['added'] += add; save()
it = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}; me = it.get(10007815)
if me and not me['latest_result'] and me['current_status'] in (None, 3):
    code, _ = t.call('POST', '/runs/%d/items/update-version' % RUN, {'case_ids': [10007815]}); t.log('update_run_item_versions', RUN, code, '[10007815]'); st['repinned'] = [10007815] if code < 300 else []; save()
else: print('run 70: C10007815 keeps its pinned version', me)
print('in run 70:', [c in it for c in st['created'].values()], 'items', len(it)); print('DONE')
