# 10 Dec 2026: write the QuickBooks "before" copy (ChatGPT capture, QA lead's package; screenshots checked by Claude) into C10000846,
# and the exact QuickBooks route (sandbox host, company STAGING Canada, company check). Expected results unchanged.
import json, sys, os, re, html, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms')); from tms_client import TMS
t = TMS(); K = 10000846
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def li_replace(h, start, new):
    items = re.findall(r'<li>(.*?)</li>', h, re.S); hit = [x for x in items if html.unescape(x).startswith(start)]; assert len(hit) == 1, (start, len(hit))
    return h.replace('<li>' + hit[0] + '</li>', '<li>' + esc(new) + '</li>')
c = t.case(K); assert c['created_by'] != 2; v0 = c['version_no']
p = c['preconditions']
p = li_replace(p, 'Staging is connected to its QuickBooks Online company', 'Staging Heavy Duty - 9919 sends to the QuickBooks sandbox company "STAGING Canada". In a second tab sign in at https://sandbox.qbo.intuit.com/; to pick the company open https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1 ("Choose your company") and click "STAGING Canada". Check it is the right company: type S2-42835 in the search bar at the top; it shows an invoice for $316.05.')
p = li_replace(p, 'Its QuickBooks customer and its QuickBooks copy', 'Its QuickBooks copy before the release, read in STAGING Canada on 12/10/2026 before Bill To reached staging (screenshots in the QA team\'s Bill To before-values folder, build/bill-to-bv/staging-before/chatgpt-qb-2026-12-10): exactly one invoice numbered S2-43583 (QuickBooks transaction 3635); customer "Test-SV-12289 BT-REL-11 Customer"; invoice date 09/12/2026 (day/month) and due date 09/12/2026; terms COD; total $115.50 ($110.00 + GST $5.50); balance due $115.50; Location "Staging Lethbridge - 4310". Its Audit history has one entry: "Added", on Dec 9, 2026 at 17:58 UTC; the search results\' "Last modified date" column reads 2026-12-09T17:58:31Z. QuickBooks shows the Audit history in your computer\'s time zone, so compare the "Last modified date" value, which is in UTC.')
s = c['steps']
old2 = "In QuickBooks, search invoices for work order BT-REL-11&#039;s invoice number."
if old2 not in s: old2 = esc("In QuickBooks, search invoices for work order BT-REL-11's invoice number.")
assert old2 in s, 'step 2 text not found'
s = s.replace(old2, esc('In QuickBooks (STAGING Canada), type S2-43583 in the search bar at the top ("Navigate. Find transactions, contacts, help, reports, and more.") and press Enter; the results list shows how many items match and their "Last modified date". Click the invoice, then "More" at the bottom of the invoice, then "Audit history".'))
e = c['expected']; m = re.search(r'<p>(AUTOMATION:[^<]*)</p>\s*$', e); assert m
e2 = e[:m.start()] + '<p>' + esc('AUTOMATION: HOLD - needs the before values taken on staging before Bill To reaches staging; run on staging after it arrives') + '</p>' + e[m.end():]
f = {'preconditions': p, 'steps': s, 'expected': e2}
assert t.case(K)['version_no'] == v0
code, d = t.update_case(K, f); g = t.case(K); ok = all(norm(g[x]) == norm(f[x]) for x in f)
rec = dict(case=K, op='update', http=code, from_version=v0, version=g['version_no'], readback='OK' if ok else 'DIFF', at=time.strftime('%H:%M:%S', time.gmtime()), what='QuickBooks before copy + route; marker')
open('write-log-qb-2026-12-10.jsonl', 'a').write(json.dumps(rec) + '\n'); print(rec)
print('run62', t.call('POST', '/runs/62/items/update-version', {'case_ids': [K]}))
