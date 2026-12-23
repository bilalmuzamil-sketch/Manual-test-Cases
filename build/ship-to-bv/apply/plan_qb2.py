# QuickBooks half of 16 tests, seen inside QuickBooks on 23 Dec 2026 (QA 1 CA and QA 1 US; probes qb2, qb3, qb4, qb5, qb6, w93, w94, w97, w98). Labels and routes only; Expected results untouched except the checked line and marker.
# Seen: ShopView credit "CM13430-4414" is "CM-4414(P13430-439)" in QuickBooks: the full number finds nothing, its last digits do; US invoice S-20901 is "S-20901-13430"; the same digits can belong to another customer; refunded credits need "Open only" off.
import json, sys, re, html; from concurrent.futures import ThreadPoolExecutor
import os; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); D = os.path.abspath(sys.argv[1]); os.chdir('../../bill-to-bv'); from tms_client import TMS
ids = [*range(10005761, 10005769), 10005770, *range(10007831, 10007838)]; ST = '<p>Last checked against build v26.50.3-2d2209a (QA site sv13430) on 12/23/2026.</p><p>AUTOMATION: READY</p>'
with ThreadPoolExecutor(6) as p: B = dict(zip(ids, p.map(lambda i: TMS().case(i), ids)))
e = lambda s: html.escape(s, quote=True)
def step(t, refund):
    t = t.replace('In QuickBooks, open the invoice with that number.', "In QuickBooks, open the invoice with that number: type it in the search box at the top of the page and click the Invoice row with your customer's name.")
    if t == 'In QuickBooks, open the credit memo with that number.': return "In QuickBooks, open the credit memo with that number: ShopView shows it on the customer's Invoices tab as \"CM…-\" and some digits" + (' (switch "Open only" off to see it)' if refund else '') + ". Type only the digits after the dash in QuickBooks' search box and click the Credit Memo row with your customer's name."
    m = re.match(r"In QuickBooks, open that customer's (cheque|check) for the refund\.$", t)
    return f"In QuickBooks, open that customer's {m[1]} for the refund: search for the same digits again and click the {m[1].capitalize()} row with your customer's name." if m else t
def pre(t):
    t = t.replace('its Sales Tax page shows no set-up steps left to do.', 'its Sales Tax page opens on "Overview" with the sales tax due (a "Fix now" message about missing agency information may show there).')
    return t.replace('its Sales Tax page lists California.', 'Sales Tax → "Sales tax settings" lists a California agency.').replace('its Sales Tax page does not list Texas.', 'Sales Tax → "Sales tax settings" lists no Texas agency.')
P, I = {}, {}
for i, c in B.items():
    refund = 'Issue Refund' in c['steps']; ch = []
    def sub(f):
        def g(m):
            t = html.unescape(m[1]); n = f(t)
            if n == t: return m[0]
            ch.append(n); return '<li>' + e(n) + '</li>'
        return g
    s = re.sub(r'<li>([^<]*)</li>', sub(lambda t: step(t, refund)), c['steps']); p = re.sub(r'<li>([^<]*)</li>', sub(pre), c['preconditions'])
    x, n = re.subn(r'<p>Partly checked against[^<]*</p>\s*<p>AUTOMATION:[^<]*</p>\s*$', ST, c['expected']); assert n == 1 and s != c['steps'], i
    P[i] = {'steps': s, 'expected': x, **({'preconditions': p} if p != c['preconditions'] else {})}; I[i] = {'base_version': c['version_no'], 'updated_by': c['updated_by']}; print(i, c['version_no'], len(ch), c.get('latest_result'))
os.makedirs(D, exist_ok=True); json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); json.dump(B, open(D + '/before.json', 'w')); print(ch)
