# QA lead 9 Dec 2026 ("Yes"): name the QuickBooks company in the Bill To QuickBooks tests on qb1 — "QA 1 CA" for Fort Worth Fleet Center
# (a Canadian location; the qb1 location linked to QuickBooks). Source: build/SIGN-IN-QUICK-GUIDE.md §3 (documented by rule + customer data,
# no current qb1 invoice matched yet). Only that one precondition sentence changes. Never Vladimir's (TMS user 2); never C10000846 (staging).
import json, sys, os, re, html, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms')); from tms_client import TMS
t = TMS(); OLD = 'The organization is connected to a QuickBooks Online sandbox company that you can sign in to in a second tab.'
NEW = ('Work at the location "Fort Worth Fleet Center" (the one linked to QuickBooks on this test site). It is connected to the QuickBooks '
       'Online sandbox company "QA 1 CA" (Fort Worth Fleet Center is a Canadian location): in a second tab sign in at https://sandbox.qbo.intuit.com/ '
       'and choose "QA 1 CA"; if another company opens, switch to "QA 1 CA" before looking.')
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
ids = [10000841, 10000842, 10000843, 10000844, 10000847, 10001745, 10005346, 10005347, 10005348]
log = open('apply/write-log-qa1ca.jsonl', 'a'); done = []
for k in ids:
    c = t.case(k)
    if c['created_by'] == 2: print(k, 'Vladimir - skip'); continue
    p = c['preconditions']; e = esc(OLD)
    if e not in p: print(k, 'sentence not found - skip'); continue
    f = {'preconditions': p.replace(e, esc(NEW), 1)}
    if os.environ.get('DRY'): print(k, 'would change'); continue
    v = c['version_no']; code, d = t.update_case(k, f); g = t.case(k); ok = norm(g['preconditions']) == norm(f['preconditions'])
    rec = dict(case=k, op='update', http=code, from_version=v, version=g['version_no'], readback='OK' if ok else 'DIFF', at=time.strftime('%H:%M:%S', time.gmtime())); log.write(json.dumps(rec) + '\n'); print(rec); done.append(k)
if done: print('run62', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))
