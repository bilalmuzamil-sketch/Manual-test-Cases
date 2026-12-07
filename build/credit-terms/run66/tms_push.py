"""tms_push.py - 4 Dec 2026: record results into a TMS run (tms.shopview.com) - the TMS counterpart of push_results_to_run.py.
Usage: python3 tms_push.py <results.json>
results.json: {"<run_item_id>": {"status": "Passed|Failed|Blocked|Retest", "build": "v26..", "lines": ["plain bullet", ...],
               "failed_steps": "Failed at step N: ..." (required unless Passed), "source": "quoted rule (Failed)", "ticket": "... (Failed: link or 'held')",
               "pictures": ["/abs/path.png", ...]}}
Rules carried: 122 (plain bullets) · 132 (non-Passed opens with the failing step) · 135(8) (Failed names its source) · 130/138 (pictures always) ·
113 (no Jira here; a Failed carries ticket text 'held with the QA lead' until he approves). Token from /tmp/tms/token. Status is sent as the NUMBER (L0719)."""
import json, sys, subprocess
ST = {'passed': 1, 'blocked': 2, 'retest': 4, 'failed': 5, 'skipped': 6}
T = open('/tmp/tms/token').read().strip(); BASE = 'https://tms.shopview.com/api/v1'
def curl(args):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + args, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
res = json.load(open(sys.argv[1])); out = {}
for iid, r in res.items():
    st = r['status'].lower(); assert st in ST, st; assert r.get('pictures'), f'{iid}: pictures required (Rule 130/138)'
    head = []
    if st != 'passed':
        assert r.get('failed_steps'), f'{iid}: non-Passed needs failed_steps (Rule 132)'; head.append(r['failed_steps'])
    if st == 'failed':
        assert r.get('source') and r.get('ticket'), f'{iid}: Failed needs source + ticket line (Rules 135(8), 113)'; head.append('Fails against: ' + r['source'])
    body = head + [(r.get('site_line') or ('%s on the QA site sv-11638-credit-te-fedc26 (build %s), signed in as Admin.' % (r['status'].capitalize(), r['build'])))] + ['- ' + x for x in r['lines']]
    if st == 'failed': body.append('- ' + r['ticket'])
    body.append('- Annotated screenshots attached.')
    p = {'status': ST[st], 'comment': '\n'.join(body), 'version': r['build']}
    if r.get('defects'): p['defects'] = r['defects']
    j = curl(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps(p), f'{BASE}/run-items/{iid}/results'])
    if 'id' not in j: print('FAILED', iid, j); out[iid] = j; continue
    att = [curl(['-X', 'POST', '-F', f'file=@{f};type=image/png', f'{BASE}/results/{j["id"]}/attachments']).get('id') for f in r['pictures']]
    out[iid] = {'result': j['id'], 'status': j['status'], 'attachments': att}; print(iid, '->', out[iid])
json.dump(out, open(sys.argv[1].replace('.json', '-posted.json'), 'w'), indent=1)
