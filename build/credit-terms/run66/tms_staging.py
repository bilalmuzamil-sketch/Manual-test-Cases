"""tms_staging.py - 4 Dec 2026, QA lead's instruction: a test that cannot run on the QA branch because a feature is not enabled there is moved to Staging:
its preconditions start with "<feature> not enabled on the QA branch, will be tested on Staging environment", its title gets the prefix "Staging - ",
its run item is moved to the new case version, and it is marked Retest (status 4) with a plain comment and the evidence pictures.
The Expected field is never sent (Rule 114). Usage: python3 tms_staging.py plan.json [--dry]
plan.json: {"<run_item_id>": {"case_id": N, "feature": "QuickBooks", "comment_lines": [...], "pictures": [...], "line": optional precondition sentence, "head": optional first comment line}}"""
import json, sys, subprocess, html
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
import os
T = open('/tmp/tms/token').read().strip(); BASE = 'https://tms.shopview.com/api/v1'
RUN = os.environ.get('RUN', '66'); BUILD = os.environ.get('BUILD', 'v26.48.1-ab5ea0b')  # 10 Dec 2026: settable for other runs (Bill To run 62); defaults keep run 66 as before
def call(m, url, body=None, files=None):
    a = ['curl', '-s', '--max-time', '90', '-X', m, '-H', 'Authorization: Bearer ' + T, '-H', 'Accept: application/json']
    if body is not None: a += ['-H', 'Content-Type: application/json', '--data', json.dumps(body)]
    if files: a += ['-F', 'file=@' + files]
    r = subprocess.run(a + [BASE + url], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
plan = json.load(open(sys.argv[1])); dry = '--dry' in sys.argv; out = {}
for iid, p in plan.items():
    c = call('GET', f"/cases/{p['case_id']}"); c = c.get('data', c)
    assert str(c.get('created_by')) != '1', f'{iid}: Vladimir case, never changed (Rule 38)'
    line = p.get('line') or f"{p['feature']} not enabled on the QA branch, will be tested on Staging environment"
    pre = c['preconditions'] if line in c['preconditions'] else f'<p>{html.escape(line)}</p>' + c['preconditions']
    title = c['title'] if c['title'].startswith('Staging - ') else 'Staging - ' + c['title']
    o = {'title': title, 'pre_head': pre[:160]}
    if not dry:
        case_edit_guard.require(p['case_id'], 'title and set-up'); r = call('PATCH', f"/cases/{p['case_id']}", {'title': title, 'preconditions': pre}); o['patch'] = {k: (r.get('data', r) or {}).get(k) for k in ('title', 'version_no')} if isinstance(r.get('data', r), dict) else r
        after = call('GET', f"/cases/{p['case_id']}"); after = after.get('data', after); o['expected_unchanged'] = after.get('expected') == c.get('expected'); o['version'] = after.get('version_no')
        o['update_version'] = call('POST', f'/runs/{RUN}/items/update-version', {'case_ids': [int(p['case_id'])]})
        head = p.get('head') or ('Retest on Staging: ' + p['feature'] + ' is not enabled on this QA branch, so this test moves to the Staging environment')
        res = call('POST', f'/run-items/{iid}/results', {'status': 4, 'comment': head + '\n' + '\n'.join('- ' + x for x in p['comment_lines']), 'version': BUILD}); rid = res.get('id') or (res.get('data') or {}).get('id')
        o['result'] = rid; o['attachments'] = [call('POST', f'/results/{rid}/attachments', files=f + ';type=image/png').get('id') for f in p['pictures']] if rid else []
    out[iid] = o; print(iid, json.dumps(o)[:400])
json.dump(out, open(sys.argv[1].replace('.json', '-done.json'), 'w'), indent=1)
