# Rule 121 follow-up (QA lead, 3 Dec 2026, "Option A"): the "before" values were taken on staging today; the four tests now name
# the records and the values (preconditions only). Expected text, steps, last-checked line and AUTOMATION line unchanged.
# Guard: no result in any Credit Terms run or newer run; live version/updated_by as read; every write read back.
import json, sys, os, re, time, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms'))
from tms_client import TMS
t = TMS()
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
W = ' (written down on staging on 12/3/2026, before the Credit Terms release reached staging)'
LOC = 'Sign in to staging (app.staging.shopview.com) as a user with the "Admin" role, working in the test location.'
LOC2 = 'Sign in to staging (app.staging.shopview.com) as a user with the "Admin" role, working at the location "Staging Heavy Duty - 9919".'
NEW = {
 724041: {LOC: LOC2,
   'Make sure that on staging, a customer is stored with a credit term text ShopView does not know, "Prepaid", and an invoice for it, dated Oct 5, 2026, was created before the Credit Terms release reached staging.':
   'Use the customer "ZZAUTOTEST CT-R121 Prepaid Customer": on staging it is stored with a credit term text ShopView does not know, "Prepaid", and its invoice INV-S2-43182, dated Oct 5, 2026, was created before the Credit Terms release reached staging.',
   'Have that invoice\'s due date from before the release written down (date A), with a screenshot.':
   'Date A, that invoice\'s due date from before the release, is Oct 5, 2026' + W + '.',
   'Make sure work order 1 (made for this test), for the same customer, is complete and ready to invoice.':
   'Work order 1 is work order S2-43180 (made for this test), for the same customer, complete and ready to invoice.'},
 724087: {LOC: LOC2,
   'Have these written down on staging from before the Credit Terms release reached staging (with screenshots): customer A\'s term and credit limit, vendor A\'s term and credit limit, invoice A\'s term and due date, and vendor invoice A\'s due date.':
   'These were written down' + W + ', with screenshots: customer A, "ZZAUTOTEST CT-R121 Customer A": Net 30, credit limit $750.00; vendor A, "ZZAUTOTEST CT-R121 Vendor A": Net 45, credit limit $1,500.00; invoice A, INV-S2-43178 (work order S2-43178, customer A): Terms Net 30, due date Jan 2, 2027; vendor invoice A, "ZZAUTO-CT121-A" (vendor A): due date Jan 17, 2027.'},
 724092: {LOC: LOC2,
   'Make sure that on staging, customer A held COD with a credit limit of $1,000.00 before the Credit Terms release reached staging (written down then, with a screenshot).':
   'Customer A is "ZZAUTOTEST CT-R121 COD Customer": on staging it held COD with a credit limit of $1,000.00 before the Credit Terms release reached staging' + W + ', with a screenshot.'},
 724099: {LOC: LOC2,
   'Make sure the staging organization is connected to QuickBooks Online. Before the Credit Terms release reached staging, its QB Unexported report and the QuickBooks invoice list were captured (screenshots).':
   'Make sure the staging organization is connected to QuickBooks Online. Before the Credit Terms release reached staging, its QB Unexported report was captured on 12/3/2026 (Customers 3867, Vendors 959, Journal Entries 104; screenshots of the first page of each) and the QuickBooks invoice list was captured separately (count and the newest 20 invoices with their last-changed dates).'},
}
res = set()
for r in [x for x in t.get_all('/projects/1/runs') if x['id'] in (59, 8) or x['id'] >= 64]:
    for it in t.get_all('/runs/%d/items' % r['id']):
        if it['case_id'] in NEW and it.get('latest_result'): res.add(it['case_id'])
print('with results:', res)
log = open('write2-log.jsonl', 'a')
for k, rep in NEW.items():
    if k in res: print(k, 'skip: result'); continue
    c = t.case(k); assert c['updated_by'] == 4 and c['version_no'] == 6, (k, c['version_no'], c['updated_by'])
    p = c['preconditions']
    for a, b in rep.items():
        ea = esc(a); assert ea in p, (k, a[:60], p[:400]); p = p.replace(ea, esc(b))
    code, d = t.update_case(k, {'preconditions': p}); g = t.case(k); ok = re.sub(r'\s+', ' ', g['preconditions']) == re.sub(r'\s+', ' ', p)
    print(k, code, g['version_no'], 'OK' if ok else 'DIFF')
    log.write(json.dumps({'case': str(k), 'op': 'rule121-before-values', 'http': code, 'version': g['version_no'], 'readback': 'OK' if ok else 'DIFF', 'at': time.strftime('%H:%M:%S', time.gmtime())}) + '\n')
    for r in (59, 8):
        it = [i for i in t.get_all('/runs/%d/items' % r) if i['case_id'] == k]
        if it and not it[0].get('latest_result'): t.call('POST', '/runs/%d/items/update-version' % r, {'case_ids': [k]})
