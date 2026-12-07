"""tms_align_2026-12-07.py — QA lead "A" (7 Dec 2026, Rule 114(c), cases named in chat: C724015 and C724058): align both to the Product Owner's corrected rules.
C724015 (restored from retirement): Expected step 2 -> SV-11674 S5-R14 verbatim (PRD v15); title prefix SV-13860 removed. C724058: Expected step 2 -> SV-11677 S8-R8
verbatim (PRD v16); step 2 and one precondition gain the IBS batch route. Both: 'last checked' sentence re-stamped. Only the named phrases change (count must be 1);
read back; run 66 copies refreshed. Before-snapshots: recheck/case-<id>-before-align-2026-12-07.json."""
import json, subprocess
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:200]}
STAMP = '<p>Last checked against build v26.48.2-6004479 (Staging) on 12/7/2026.</p>'
EDITS = {
 724015: {'expected': [('<li>The selected value shows the whole name and &#34;(Inactive)&#34;.</li>', '<li>Story SV-11674 S5-R14 (PRD v15, 7 Dec 2026): “The closed Credit Terms field shows one line, like every other field in the app, and ends a long name with &#34;...&#34;.”</li>'),
                          ('<p>Last checked against build v26.48.1-ab5ea0b (QA site sv-11638-credit-te-fedc26) on 12/3/2026.</p>', STAMP)],
          'title': ('SV-13860 - ', '')},
 724058: {'expected': [('<li>IBS&#039;s copy of invoice A holds the due date and not term A&#039;s name.</li>', '<li>Story SV-11677 S8-R8 (PRD v16, 7 Dec 2026): “The IBS batch file carries no term and no due date, as today; the batch invoice PDF prints Terms and the due date like any printed invoice (S5-R11), so it can show a shop&#039;s own term name.”</li>'),
                          ('<p>Partly checked against build v26.48.1-ab5ea0b (QA site sv-11638-credit-te-fedc26) on 12/3/2026; not yet seen on that build: what IBS received; AccountingHub (the Accounting module is not switched on for this test site).</p>', STAMP)],
          'steps': [('<li>Open what IBS received for invoice A.</li>', '<li>Open what IBS received for invoice A: Reports in the top menu, IBS Batch Transactions, Ready To Send; tick invoice A, open the menu (three dots) in the table header and click Create Batch; open the two files that download (batch_export.csv and the batch invoices PDF).</li>')],
          'preconditions': [('<li>Make sure the organization sends invoices to AccountingHub and IBS, and you have access to both so you can see what each received.</li>', '<li>Make sure the organization sends invoices to AccountingHub and you can open AccountingHub; for IBS, customer A has an IBS account number (IBS in Edit Customer), so invoice A appears under Reports, IBS Batch Transactions.</li>')]},
}
out = {}
for cid, ed in EDITS.items():
    d = json.load(open(f'recheck/case-{cid}-before-align-2026-12-07.json')); d = d.get('data', d); body = {}
    for f in ('expected', 'steps', 'preconditions'):
        if f in ed:
            v = d[f]
            for old, new in ed[f]: assert v.count(old) == 1, (cid, f, old[:50]); v = v.replace(old, new)
            body[f] = v
    if 'title' in ed: old, new = ed['title']; body['title'] = d['title'].replace(old, new, 1) if d['title'].startswith(old) else d['title']
    c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps(body), f'{B}/cases/{cid}'])
    bk = c([f'{B}/cases/{cid}']); bk = bk.get('data', bk)
    out[cid] = {f: (bk[f] == body[f]) for f in body}; out[cid].update({f + '_untouched': bk[f] == d[f] for f in ('expected', 'steps', 'preconditions', 'title') if f not in body}); out[cid]['title_now'] = bk['title']
out['update_version'] = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': list(EDITS)}), f'{B}/runs/66/items/update-version'])
json.dump(out, open('recheck/align-2026-12-07-result.json', 'w'), indent=1); print(json.dumps(out, indent=1))
