"""10 Dec 2026 - the six screens never seen on qb1 on 9 Dec were walked on qb1 (v26.48.3-eb29626) today (probe q23-q26):
the Reverse warning window (Open Payments / Close), the Credit Hold banner + "Change Bill To", the Move Customers window
(+ "Set 1 customer's credit limit to $0?"), and the Delete Customer stop window + "Remove as default Bill To" window.
For the 23 tests whose ONLY unseen item was one of these, the 'Partly checked ... not yet seen ...' line becomes the standard
'Last checked against build ... on 12/10/2026.' line. Nothing else changes. Ours only (created_by 4). Fenced by tms_results_guard (Rule 125)."""
import sys, json, re, datetime
sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS()
SEEN = ['the window that stops Reverse while payments or deposits are on the invoice.',
        'the Credit Hold banner and its &#34;Change Bill To&#34; button.', 'the Credit Hold banner and its "Change Bill To" button.',
        'the Move Customers window.', 'the &#34;Remove as default Bill To&#34; window.', 'the "Remove as default Bill To" window.']
NEW = '<p>Last checked against build v26.48.3-eb29626 (QA site qb1) on 12/10/2026.</p>'
ids = [10000695,10000698,10000700,10000738,10000739,10000740,10005914,10000789,10000790,10000792,10005480,10005481,10005909,10001739,
       10005381,10005383,10005387,10005405,10005406,10005407,10005408,10005421,10005430]
log = open('apply/write-log-stamp-2026-12-10.jsonl', 'a'); done = []
for cid in ids:
    c = t.case(cid); assert c['created_by'] == 4 and c['automation_status'] != 3, cid
    m = re.findall(r'<p>Partly checked against build v26\.48\.3-eb29626 \(QA site qb1\) on 12/9/2026; not yet seen on that build: (.*?)</p>', c['expected'])
    assert len(m) == 1 and m[0] in SEEN, (cid, m)
    old = '<p>Partly checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026; not yet seen on that build: ' + m[0] + '</p>'
    new = c['expected'].replace(old, NEW); assert new != c['expected']
    v0 = c['version_no']; t.update_case(cid, {'expected': new}); r = t.case(cid)
    ok = r['expected'] == new and r['preconditions'] == c['preconditions'] and r['steps'] == c['steps'] and r['title'] == c['title']
    log.write(json.dumps({'ts': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'op': 'update_case', 'case': cid, 'field': 'expected (last-checked line only)',
        'was': m[0], 'version_before': v0, 'version_after': r['version_no'], 'readback_ok': ok}) + '\n'); print(cid, v0, '->', r['version_no'], 'OK' if ok else 'READBACK FAIL')
    if ok: done.append(cid)
res = t.call('POST', '/runs/62/items/update-version', {'case_ids': done}); print('update-version:', json.dumps(res)[:200], len(done))
log.write(json.dumps({'op': 'run62_update_version', 'cases': done, 'resp': str(res)[:200]}) + '\n')
