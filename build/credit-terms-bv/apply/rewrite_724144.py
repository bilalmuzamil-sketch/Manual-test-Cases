# QA lead, 3 Dec 2026, question 5 "Option B": C724144 starts from receiving parts (this build has no blank vendor invoice form in Parts).
# Same three steps, so each Expected "Step N" still matches; the Expected text is unchanged except the last-checked line and AUTOMATION line.
# Labels seen on the build: probes c14 (vendor invoice pencil "Edit Vendor Invoice", Invoice Date, Vendor, Save), c20/c21 (Purchase Orders, New PO, Receive, Vendor Invoice # *, Invoice Date *, Receive Parts (1)).
import json, sys, os, html, re, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms'))
from tms_client import TMS
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
t = TMS(); c = t.case(724144); assert c['version_no'] == 5 and c['updated_by'] == 4, (c['version_no'], c['updated_by'])
PRE = ['Sign in as an Admin at the test location.',
       'Create vendor A for this test, on Credit Hold, so its vendor invoices start on Credit Hold.',
       'Create vendor B for this test, on Net 45.',
       'Have a purchase order for vendor A with one part, not yet received (made with "New PO" on the Purchase Orders page).',
       'Start on the Purchase Orders page (Parts in the top menu, then Purchase Orders in the left menu).']
ST = ['Click "Receive" on vendor A\'s purchase order row, type any number in "Vendor Invoice #", set "Invoice Date" to Oct 5, 2026 and click "Receive Parts (1)"; then open the new vendor invoice (Vendor Invoices in the left menu, then click it).',
      'Click the pencil icon ("Edit Vendor Invoice") and change Vendor to vendor B.',
      'Click Save.']
pre = '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in PRE) + '</ul>'
m = re.search(r'<p><strong>Attached pictures</strong>.*$', c['preconditions'] or '', re.S); pre += m.group(0) if m else ''
steps = '<ol>' + ''.join(f'<li>{esc(x)}</li>' for x in ST) + '</ol>'
e = c['expected']
e = re.sub(r'<p>Partly checked against build[^<]*</p>', '<p>' + esc('Last checked against build v26.48.1-ab5ea0b (QA site sv-11638-credit-te-fedc26) on 12/3/2026.') + '</p>', e)
e = re.sub(r'<p>AUTOMATION: HOLD - this build has no new vendor invoice form[^<]*</p>', '<p>AUTOMATION: READY</p>', e)
assert e.count('AUTOMATION: READY') == 1 and 'Last checked against build v26.48.1' in e
code, d = t.update_case(724144, {'preconditions': pre, 'steps': steps, 'expected': e}); g = t.case(724144)
ok = g['steps'] == steps and g['expected'] == e
print(code, g['version_no'], 'readback', 'OK' if ok else 'DIFF')
open('write2-log.jsonl', 'a').write(json.dumps({'case': '724144', 'op': 'rewrite', 'http': code, 'version': g['version_no'], 'readback': 'OK' if ok else 'DIFF', 'at': time.strftime('%H:%M:%S', time.gmtime())}) + '\n')
# move run 59 and run 8 entries to the new version only if no result on it
for r in (59, 8):
    it = [i for i in t.get_all('/runs/%d/items' % r) if i['case_id'] == 724144]
    if it and not it[0].get('latest_result'): print('run', r, t.call('POST', '/runs/%d/items/update-version' % r, {'case_ids': [724144]}))
