# 10 Dec 2026: Credit Terms C724099 — point the QuickBooks "before" capture at the real file (ChatGPT, 4 Dec, STAGING Canada; verified to predate
# Credit Terms: staging build v26.48.2-6dd4047 has no credit-terms code, v26.48.2-6004479 has it) and give the QuickBooks route seen in its
# screenshots; add the ShopView Work Order Log fact that explains S2-43180's create/reverse/re-create on 7 Dec. Expected results unchanged.
import json, sys, os, re, html, time
sys.path.insert(0, '/home/user/Manual-test-Cases/build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); K = 724099
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def li_replace(h, start, new):
    items = re.findall(r'<li>(.*?)</li>', h, re.S); hit = [x for x in items if html.unescape(x).startswith(start)]; assert len(hit) == 1, (start, len(hit))
    return h.replace('<li>' + hit[0] + '</li>', '<li>' + new + '</li>')
c = t.case(K); assert c['created_by'] != 2; v0 = c['version_no']
p = c['preconditions']
new3 = ''.join('<li>' + esc(x) + '</li>' for x in [
  'Staging Heavy Duty - 9919 sends to the QuickBooks sandbox company "STAGING Canada": in a second tab sign in at https://sandbox.qbo.intuit.com/, open https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1 ("Choose your company") and click "STAGING Canada"; check it by typing S2-42835 in the search bar at the top (an invoice for $316.05).',
  'Before the Credit Terms release reached staging, its QB Unexported report was captured on 12/3/2026 (Customers 3867, Vendors 959, Journal Entries 104; screenshots of the first page of each, folder build/credit-terms-bv/staging-before) and again on 12/4/2026 with the QuickBooks invoice list: file build/credit-terms-bv/staging-before/chatgpt-qb-2026-12-10/QB-BEFORE-CAPTURE-2026-12-04.txt (staging build then v26.48.2-6dd4047, which did not contain Credit Terms). QuickBooks then held 1,119 invoices; the file lists the newest 20 by invoice date with their last-changed times from the QuickBooks Audit Log.',
  'Invoices that testers made, reversed or re-made after that capture are not changes made by the release. Example: work order S2-43180 (the Credit Terms "Prepaid" test record) was invoiced at 09:22 UTC on Dec 7, 2026, reversed at 09:23 and invoiced again at 09:51 by the shared Admin user (its Work Order Log; file chatgpt-qb-2026-12-10/S2-43180-work-order-log-2026-12-10.txt), which is the create, delete and re-create QuickBooks shows for S2-43180 that day.'])
p = li_replace(p, 'Make sure the staging organization is connected to QuickBooks Online.', 'X'); p = p.replace('<li>X</li>', new3)
s = c['steps']; old = esc('In QuickBooks, open the invoice list.'); assert old in s
s = s.replace(old, esc('In QuickBooks (STAGING Canada), open "Sales & Get Paid" in the left menu, then "Sales transactions"; set Type to "Invoices", Date to "All" and "All statuses", and sort by Date, newest first. For an invoice\'s last-changed time, open it, then "More" at the bottom, then "Audit history".'))
f = {'preconditions': p, 'steps': s}
assert t.case(K)['version_no'] == v0
code, d = t.update_case(K, f); g = t.case(K); ok = all(norm(g[x]) == norm(f[x]) for x in f)
rec = dict(case=K, op='update', http=code, from_version=v0, version=g['version_no'], readback='OK' if ok else 'DIFF', at=time.strftime('%H:%M:%S', time.gmtime()), what='QuickBooks before capture pointer + route + S2-43180 log fact')
open('/home/user/Manual-test-Cases/build/credit-terms-bv/staging-before/write-log-qb-2026-12-10.jsonl', 'a').write(json.dumps(rec) + '\n'); print(rec)
