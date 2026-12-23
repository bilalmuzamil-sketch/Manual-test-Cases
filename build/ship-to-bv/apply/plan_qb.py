# QuickBooks tests, ShopView half (labels seen 23 Dec 2026: probe w84 QuickBooks settings at the three locations, w85 refund window, w27/w39 credit windows). QuickBooks' own screens are NOT seen in this pass
# (no signed-in QuickBooks), so those 16 stay "Not available on Build" with a Partly checked line. 10005769 needs no QuickBooks: it runs at a location that is not connected. Applied by apply.py.
import json, sys, re, html
B = json.load(open(sys.argv[1])); D = sys.argv[2]; S = json.load(open(sys.argv[3])); ST = 'against build v26.50.3-2d2209a (QA site sv13430) on 12/23/2026'
e = lambda s: html.escape(s, quote=True)
WO = 'type its number in the search box at the top of the page and click its row in the results, then click the Finance tab'
PS = 'Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed; click it, then the Finance tab'
PAY = 'in the "New Customer Payment" window that opens, pick "Cash" in Payment Method and click "Make Payment" (closing that window with its X removes the invoice)'
RULES = [(r"^(In ShopView, open|Open) work order (\S+)'s Finance tab\.$", lambda m, r: f"{m[1]} work order {m[2]}'s Finance tab ({WO})."), (r"^Open part sale (\S+)'s Finance tab\.$", lambda m, r: f"Open part sale {m[1]}'s Finance tab ({PS})."),
 (r'^Click "Create Invoice"\.$', lambda m, r: f'Click "Create Invoice"; {PAY}.'), (r'^Invoice part sale (\S+)\.$', lambda m, r: f'Invoice part sale {m[1]}: click "Create Invoice"; {PAY}.'),
 (r'^Click "Issue Credit" in the (invoice|part sale)\'s ⋮ menu\.$', lambda m, r: 'Click the three dots beside "New Payment" on the Finance tab, then "Issue Credit".'),
 (r'^Choose "(Issue Store Credit|Issue Refund)" with the whole part returned\.$', lambda m, r: f'Keep the part ticked with its whole quantity and pick "{m[1]}" under Outcome.'), (r'^Choose the payment method "Cash"\.$', lambda m, r: 'Pick "Cash" in Payment Method.'),
 (r'^Type the reason ("[^"]+")\.$', lambda m, r: f'Type {m[1]} in Reason.'), (r'^Click "Issue Credit"\.$', lambda m, r: 'Click "Issue Refund".' if r else None)]
P, I = {}, {}
for k, v in S.items():
    if 'QuickBooks' not in v: continue
    c = B[k]; refund = 'Issue Refund' in c['steps']; ch = []
    def st(mo):
        t = html.unescape(mo.group(1)); n = t
        for rx, f in RULES:
            m = re.match(rx, t)
            if m: n = f(m, refund) or t; break
        if n == t: return mo.group(0)
        ch.append((t, n)); return '<li>' + e(n) + '</li>'
    s = re.sub(r'<li>([^<]*)</li>', st, c['steps']); pc = []
    def pr(mo):
        t = html.unescape(mo.group(1)); n = t.replace('on Administration → QuickBooks → Taxes', 'under "ShopView Taxes" on Settings → QuickBooks')
        if k == '10005769': n = n.replace('Use an organization that is not connected to QuickBooks.', 'Work at a location that is not connected to QuickBooks: its Settings → QuickBooks page shows only "Connect to QuickBooks" (on the QA site sv13430 that is Fort Worth Fleet Center).')
        if n == t: return mo.group(0)
        pc.append((t, n)); return '<li>' + e(n) + '</li>'
    p = re.sub(r'<li>([^<]*)</li>', pr, c['preconditions'])
    x = re.sub(r'<p>AUTOMATION:[^<]*</p>\s*$', '', c['expected']); assert x != c['expected'], k
    x += f'<p>Last checked {ST}.</p><p>AUTOMATION: READY</p>' if k == '10005769' else f'<p>Partly checked {ST}; not seen on that date: the steps inside QuickBooks.</p><p>AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026</p>'
    f = {'expected': x}
    if pc: f['preconditions'] = p
    if ch: f['steps'] = s
    P[k] = f; I[k] = {'base_version': c['version_no'], 'updated_by': c['updated_by'], 'pre': pc, 'steps': ch}; print(k, len(pc), len(ch), [y[1][:90] for y in pc + ch][:9])
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); print(len(P))
