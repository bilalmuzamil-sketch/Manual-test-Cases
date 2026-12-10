"""10 Dec 2026 - QA lead answer 2: "If they passed then remove that line from them if
doing that doesn't cause them to loose the results."
Removes the stale 'AUTOMATION: Not available on Build to test Yet - Last checked 12/1/2026'
line from Vladimir's Bill To tests that are PASSED in run 62. Nothing else changes.
Fenced by tms_results_guard.py snapshot/compare (Rule 125)."""
import sys, json, datetime
sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS()
LINE = '<p></p><p>AUTOMATION: Not available on Build to test Yet - Last checked 12/1/2026</p>'
items = {i['case_id']: i for i in t.get_all('/runs/62/items')}
ids = [10005171,10005172,10005173,10005174,10005177,10005178,10005181,10005182,
       10005183,10005184,10005185,10005186]
log = open('staging-before/write-log-stale-marker-2026-12-10.jsonl', 'a')
done = []
for cid in ids:
    c = t.case(cid)
    st = items.get(cid, {}).get('current_status')
    assert c['created_by'] == 2 and c['automation_status'] != 3, cid
    assert st == 1, (cid, 'not passed', st)
    exp = c['expected'] or ''
    assert exp.count(LINE) == 1 and exp.endswith(LINE), cid
    new = exp[:-len(LINE)]
    v0 = c.get('version_no')
    t.update_case(cid, {'expected': new})
    r = t.case(cid)
    ok = (r['expected'] == new and r['title'] == c['title'] and r['steps'] == c['steps']
          and r['preconditions'] == c['preconditions'] and 'Not available on Build' not in r['expected'])
    log.write(json.dumps({'ts': datetime.datetime.utcnow().isoformat()+'Z', 'op': 'update_case',
        'case': cid, 'field': 'expected', 'removed': LINE, 'version_before': v0,
        'version_after': r.get('version_no'), 'readback_ok': ok}) + '\n')
    print(cid, v0, '->', r.get('version_no'), 'OK' if ok else 'READBACK FAIL')
    if ok: done.append(cid)
res = t.call('POST', '/runs/62/items/update-version', {'case_ids': done})
print('update-version:', json.dumps(res)[:300])
log.write(json.dumps({'op': 'run62_update_version', 'cases': done, 'resp': str(res)[:300]}) + '\n')
