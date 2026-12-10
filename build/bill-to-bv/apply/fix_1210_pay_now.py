"""10 Dec 2026 - the QA lead chose (10 Dec, answer "a") to keep the ten customer-portal tests as STAGING tests. Staging's portal invoice
page button reads "Pay Now" (seen on our own invoice INV-S2-43604, customer "Test-SV-12289 Portal Payer": probe
staging-before/p53_portal_invoice_label.mjs; the Bill To QA site sv12289 shows the same words: probe/q34.mjs). Rule 102: steps in the
build's labels. Only the step words 'Click "Pay".' -> 'Click "Pay Now".' change, in C10000832 and C10000839. Preconditions and Expected
untouched; step count unchanged. Ours only (created_by 4). Fenced by tms_results_guard (Rule 125). DRY=1 writes nothing."""
import sys, os, json, datetime
sys.path.insert(0, 'tms'); from tms_client import TMS
DRY = os.environ.get('DRY') == '1'; OLD = '<li>Click &#34;Pay&#34;.</li>'; NEW = '<li>Click &#34;Pay Now&#34;.</li>'
t = TMS(); log = open('apply/write-log-pay-now-2026-12-10.jsonl', 'a'); done = []; bodies = {}
for cid in [10000832, 10000839]:
    c = t.case(cid); assert str(c['created_by']) == '4', (cid, c['created_by']); s = c['steps']; assert s.count(OLD) == 1, (cid, s.count(OLD))
    news = s.replace(OLD, NEW); assert news.count('<li>') == s.count('<li>'); bodies[str(cid)] = dict(c, steps=news)
    if DRY: print(cid, 'DRY ok'); continue
    t.update_case(cid, {'steps': news}); r = t.case(cid)
    ok = r['steps'] == news and r['expected'] == c['expected'] and r['preconditions'] == c['preconditions']
    print(cid, c['version_no'], '->', r['version_no'], ok); done += [cid] if ok else []
    log.write(json.dumps({'ts': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'op': 'update_case', 'case': cid,
                          'field': 'steps (one word: "Pay" -> "Pay Now")', 'readback_ok': ok}) + '\n')
json.dump(bodies, open('/tmp/claude-0/s/251706331645/scratchpad/pay-now-bodies.json', 'w'))
if done: print('update-version:', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))
