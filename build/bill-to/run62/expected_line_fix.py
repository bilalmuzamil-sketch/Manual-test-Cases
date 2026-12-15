"""expected_line_fix.py — 15 Dec 2026, Bill To run 62: the QA lead's NAMED Rule 114(c) instruction ("1. A", 15 Dec 2026) — in cases 10000838 (run item
296799) and 10000837 (296804) replace ONLY the wrong "last checked … on staging" sentence of Expected: the portal steps were run from the QA site sv12289
(build v26.48.3-8cd0422) on 10 Dec, not on Staging. Refuses Vladimir's cases (Rule 38) and Automated cases (Rule 71); reads back that nothing else in
Expected changed; refreshes the run item to the new case version. Usage: python3 expected_line_fix.py"""
import json, subprocess
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
OLD = 'its customer portal steps were checked on staging (build v26.48.3-12d4bd9, before Bill To reached staging) on 12/10/2026.'
NEW = 'its customer portal steps were checked from the QA site sv12289, which has Bill To (build v26.48.3-8cd0422), on 12/10/2026.'
for cid in (10000838, 10000837):
    cs = c([f'{B}/cases/{cid}']); cs = cs.get('data', cs)
    assert str(cs.get('created_by')) not in ('1', '2'), "Vladimir's case: never changed (Rule 38; TMS user 2 / TestRail user 1)"
    assert cs.get('automation_status') != 3, 'Automated case: held (Rule 71)'
    exp = cs['expected']; assert exp.count(OLD) == 1, f'{cid}: the sentence is not there exactly once'
    new = exp.replace(OLD, NEW)
    c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps({'expected': new}), f'{B}/cases/{cid}'])
    uv = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [cid]}), f'{B}/runs/62/items/update-version'])
    cs2 = c([f'{B}/cases/{cid}']); cs2 = cs2.get('data', cs2)
    print(json.dumps({'case': cid, 'expected_now_ok': cs2['expected'] == new, 'only_that_sentence_changed': cs2['expected'].replace(NEW, OLD) == exp, 'pre_same': cs2.get('preconditions') == cs.get('preconditions'), 'steps_same': cs2.get('steps') == cs.get('steps'), 'version': cs2.get('version_no'), 'update_version': str(uv)[:80]}))
