# QA lead, 26 Dec 2026: the large-data test and the one-second test go into run 90, in a folder of their own, with a heading above the preconditions. Fence with tms_results_guard.py. LEAD = his first name (not kept in the repo).
import sys, os, json, time, re; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); from tms_client import TMS
t = TMS(); N = os.environ['LEAD']; now = lambda: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); log = lambda r: (open('write-log-4.jsonl', 'a').write(json.dumps({**r, 'at': now()}) + '\n'), print(r))
HEAD = f'<p><strong>RUN THIS TEST AT THE END. Before you run it, discuss with {N} what is needed to run it.</strong></p>'
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
P = {10006378: {
  'pre': ('<li>Use a location and date range whose expanded report has over 50,000 rows.</li></ul>',
    '<li>Use a location and date range whose expanded report has over 50,000 rows (see the data needed below).</li></ul><p><strong>Data needed for this test</strong></p><ul>'
    '<li>More than 50,000 rows in one download. One row is one technician on one finished work order line, so a line shared by two technicians makes two rows.</li>'
    '<li>All of them must fall inside one date range of at most one year: the report refuses a longer range.</li>'
    '<li>What the QA site held on 12/25/2026: 21,050 rows for last year and 20,377 for this year, with every location chosen on the Completed tab. So about 29,000 more finished lines are needed in one of those years.</li>'
    '<li>Each added line needs a normal work order (not internal and not no-charge) with a customer, and must be approved and marked Complete on a date in that year. Clocked time, parts and an invoice are not needed.</li>'
    '<li>That is too many to make by hand, so they have to be added to the test site in bulk.</li>'
    '<li>When the data is there: after step 2, pick that year in the Date chip and every location in the Location chip, then go on with step 3.</li></ul>'),
  'mark': f'AUTOMATION: HOLD - run at the end; needs more than 50,000 rows within one year (the QA site has about 21,000). Can run when that data is on the test site; discuss with {N} first'},
 10006320: {
  'pre': ('<li>Use a location with about a year of work (about 8,600 lines).</li></ul>',
    '<li>Use a location with about a year of work (about 8,600 lines). On the QA site, South Dallas Service Center has 12,326 lines last year.</li></ul><p><strong>What is needed for this test</strong></p><ul>'
    '<li>No data has to be made: the location above already has enough lines.</li>'
    '<li>A way to measure the time from the click in step 5 until every line shows. One second is too short to judge by eye or with a stopwatch.</li>'
    f'<li>Whoever runs the test decides how to measure it, after discussing it with {N}.</li></ul>'),
  'mark': f'AUTOMATION: HOLD - run at the end; needs a way to measure one second exactly. Can run when the person running it has agreed with {N} how to measure it'}}
w = sys.argv[1]
def plan(i):
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3 and c['version_no'] == 1, i
    e = re.sub(r'AUTOMATION: HOLD - [^<]*(?=</p>$)', P[i]['mark'], c['expected']); assert e != c['expected']
    return c, {'preconditions': HEAD + one(c['preconditions'], *P[i]['pre']), 'expected': e}
if w == 'show':
    for i in P: c, n = plan(i); print('\n##', i, c['title'], '\n', re.sub('<[^>]+>', '\n', n['preconditions'] + n['expected'][-300:]).replace('\n\n', '\n'))
if w == 'write':
    PL = {i: plan(i) for i in P}; code, d = t.create_section(1, f'Run at the end - discuss with {N} first', 10000216, f'These tests are in the run but are run last. Before running them, discuss with {N} what is needed: each test says what that is.'); d = d.get('data', d); log({'op': 'folder', 'http': code, 'id': d['id']})
    for i, (c, new) in PL.items():
        code, _ = t.update_case(i, new); m = t.move_case(i, d['id'])[0]; g = t.case(i); same = [f for f in c if f not in (*new, 'version_no', 'updated_at', 'updated_by', 'section_id', 'display_order') and c[f] != g.get(f)]
        log({'case': i, 'op': 'heading, data needed, folder', 'http': code, 'move': m, 'after': g['version_no'], 'result': 'OK' if all(g[f] == x for f, x in new.items()) and g['section_id'] == d['id'] and not same else f'CHECK {same}'})
if w == 'run':
    ids = list(P); I = {x['case_id'] for x in t.get_all('/runs/90/items')}; new = [i for i in ids if i not in I]
    if new: log({'op': 'add to run', 'cases': new, 'http': t.call('POST', '/runs/90/items', {'selection': {'mode': 'ids', 'case_ids': new}})[0]}); log({'op': 'assign', 'http': t.call('POST', '/runs/90/items/assign', {'case_ids': new, 'assigned_to': 6})[0]})
    d = t.ok('GET', '/runs/90')['description']; a = d.index('6 tests of the suite are not in this run'); b = d.index('</p>', a)
    n = d[:a] + f'C10006320 and C10006378 are run at the end, after discussing with {N} what is needed; each says what that is.</p><p>4 tests of the suite are not in this run, because automated tests cover them (C10006237, C10006263, C10008058, C10008064).' + d[b:]
    log({'op': 'run note', 'http': t.call('PATCH', '/runs/90', {'description': n})[0]})
    I = t.get_all('/runs/90/items'); print('items', len(I), 'behind', sum(not x['is_latest_version'] for x in I), 'results', [(x['case_id'], x['latest_result']['status']) for x in I if x['latest_result']], [(x['case_id'], x['assigned_to']) for x in I if x['case_id'] in ids]); print(t.ok('GET', '/runs/90')['description'])
