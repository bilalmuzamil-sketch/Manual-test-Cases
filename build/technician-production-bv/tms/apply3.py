# Third round (QA lead's yes, 25 Dec 2026): second line in the set-up of 4 tests, C10006217 Ready, C10008098 retired; run 90 brought along. Fence with tms_results_guard.py.
import sys, os, json, time, re; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); from tms_client import TMS
t = TMS(); now = lambda: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); log = lambda r: (open('write-log-3.jsonl', 'a').write(json.dumps({**r, 'at': now()}) + '\n'), print(r))
q = '&#34;%s&#34;'; PRE = {10006217: ('TP-S2-12', 2), 10006260: ('TP-S4-17', 3), 10006440: ('TP-D-15', 3), 10008061: ('TP-S2-20', 2)}
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
def plan(i):
    p, v = PRE[i]; c = t.case(i); s, e = c['preconditions'], c['expected']; n2 = 'Cara' if i == 10008061 else 'Ben'; own = '1' if i != 10008061 else '2'; l2 = f'{p} Line ' + ('2' if i != 10008061 else '3')
    if i == 10008061: s = one(s, q % f'{p} Ana' + ', ' + q % f'{p} Ben' + ':', ', '.join(q % f'{p} {x}' for x in ('Ana', 'Ben', 'Cara')) + ':')
    else: s = one(s, 'Have a technician ' + q % f'{p} Ana' + ': active staff member', 'Have technicians ' + q % f'{p} Ana' + ', ' + q % f'{p} Ben' + ': active staff members')
    s = one(s, f'<li>{p} ' + ('Ben' if i == 10008061 else 'Ana') + ' clocked into ' + q % f'{p} Line {own}', f'<li>Work order {own} also has a second approved line, ' + q % l2 + f', assigned to {p} {n2}: Estimated time 1.00 hours, labor $100.00 and no parts. Nobody clocks into it. It keeps the whole work order above $0.00; without it ShopView does not show the full negative amount.</li>' + f'<li>{p} ' + ('Ben' if i == 10008061 else 'Ana') + ' clocked into ' + q % f'{p} Line {own}')
    s = one(s, 'with one approved line, ' + q % f'{p} Line {own}', 'with a first approved line, ' + q % f'{p} Line {own}')
    if i in (10006260, 10006440): s = one(s, '<li>' + q % f'{p} Line 1' + ' is marked Complete today.</li>', '<li>' + q % f'{p} Line 1' + ' and ' + q % f'{p} Line 2' + ' are marked Complete today.</li>')
    new = {'preconditions': s}
    if i == 10006217: new['expected'] = re.sub(r'<p>AUTOMATION: HOLD - [^<]*</p>$', '<p>AUTOMATION: READY</p>', e); assert new['expected'] != e
    return c, v, new
w = sys.argv[1]
if w == 'show':
    for i in PRE: print('\n##', i, re.sub('<[^>]+>', ' | ', plan(i)[2]['preconditions']))
if w == 'write':
    for i in PRE:
        c, v, new = plan(i); assert c['created_by'] == 4 and c['automation_status'] != 3 and c['version_no'] == v, i
        code, _ = t.update_case(i, new); g = t.case(i); same = [f for f in c if f not in (*new, 'version_no', 'updated_at', 'updated_by') and c[f] != g.get(f)]
        log({'case': i, 'op': 'second line', 'http': code, 'before': v, 'after': g['version_no'], 'result': 'OK' if all(g[f] == x for f, x in new.items()) and not same else f'CHECK {same}'})
if w == 'retire':
    i = 10008098; c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3 and c['version_no'] == 2 and c['section_id'] == 10000221
    code, d = t.create_section(1, 'Skipped - retired, covered by another test', 10000216, "Skipped: retired on the QA lead's decision (25 Dec 2026). It cannot be run by hand and C10006290 checks the same."); d = d.get('data', d); log({'op': 'folder', 'http': code, 'id': d['id']})
    x = re.sub(r'<p>AUTOMATION: HOLD - [^<]*</p>$', "<p>AUTOMATION: HOLD - retired on 12/25/2026 (QA lead): no screen can make a labor rate for the whole organization, and C10006290 checks the same rule</p>", c['expected']); assert x != c['expected']
    code, _ = t.update_case(i, {'expected': x}); m = t.move_case(i, d['id'])[0]; g = t.case(i); log({'case': i, 'op': 'retire', 'http': code, 'move': m, 'after': g['version_no'], 'result': 'OK' if g['expected'] == x and g['section_id'] == d['id'] else 'CHECK'})
if w == 'run':
    I = {x['case_id']: x for x in t.get_all('/runs/90/items')}; old = [c for c, x in I.items() if not x['is_latest_version']]; print('behind', old, t.call('POST', '/runs/90/items/update-version', {'case_ids': old})[0] if old else '')
    k = I[10008098]
    if not k['latest_result']: log({'op': 'result', 'case': 10008098, 'http': t.call('POST', f"/run-items/{k['id']}/results", {'status': 6, 'comment': "Retired (Skipped) on the QA lead's decision, 25 Dec 2026: no screen can make a labor rate for the whole organization, and C10006290 checks the same rule."})[0]})
    d = t.ok('GET', '/runs/90')['description']; a = d.index('6 tests of this run are on hold'); b = d.index('</p>', a)
    n = d[:a] + "4 tests of this run are on hold (C10006255, C10006269, C10006303, C10006326): nobody can make their records on screen, and question 27 to the Product Owner asks whether automated tests cover them. C10008098 is retired and marked Skipped: C10006290 checks the same." + d[b:]
    log({'op': 'run note', 'http': t.call('PATCH', '/runs/90', {'description': n})[0]})
    I = t.get_all('/runs/90/items'); print('items', len(I), 'behind', sum(not x['is_latest_version'] for x in I), 'results', [(x['case_id'], x['latest_result']['status']) for x in I if x['latest_result']]); print(t.ok('GET', '/runs/90')['description'])
