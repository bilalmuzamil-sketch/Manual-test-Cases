# Bill To: what to press in the payment window after "Create Invoice" (QA lead, 23 Dec 2026: "4. a", steps only). Window and buttons seen on sv13430 (w31, w51) and sv11315 labels; "Charge Account" is offered only when the paying customer's terms are not COD.
# UNPAID: a later line needs the invoice still owed or its status Invoiced. PAID: payment does not matter. The checked line is NOT re-stamped: this is a wording fix, not a build check.
import json, sys, re, html, os; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); D = os.path.abspath(sys.argv[1]); os.chdir('../../bill-to-bv'); from tms_client import TMS; from concurrent.futures import ThreadPoolExecutor
X = 'closing that window with its X removes the invoice'
A = f' In the "New Customer Payment" window that opens, pick "Charge Account" in Payment Method and click "Charge Account", so the invoice stays unpaid (it is offered only when the customer who pays has credit terms such as "Net 30"; {X}).'
P_ = f' In the "New Customer Payment" window that opens, pick "Cash" in Payment Method and click "Make Payment" ({X}).'
UNPAID = [10000715, 10000780, 10001737, 10000843, 10001745, 10000845, 10000848, 10000850, 10000851, 10000875, 10005341, 10005943, 10005346]
PAID = [10000722, 10000727, 10000728, 10000733, 10000734, 10000735, 10000745, 10000751, 10000752, 10000834, 10000841, 10000842, 10000844, 10000847, 10000852, 10000889, 10005317, 10005322, 10005324, 10005329, 10005330, 10005331, 10005343, 10005353, 10006518, 10006549]
LAST_ONLY = {10000733, 10000734}  # their first "Create Invoice" is refused: no window opens
ids = UNPAID + PAID; 
with ThreadPoolExecutor(4) as p: B = dict(zip(ids, p.map(lambda i: TMS().case(i), ids)))
P, I = {}, {}; tot = 0
for i, c in B.items():
    assert c['created_by'] == 4 and c['automation_status'] != 3, i; ms = [m for m in re.finditer(r'<li>((?:(?!</li>).)*)</li>', c['steps'], re.S) if re.search(r'click "Create Invoice"', html.unescape(re.sub('<[^>]+>', '', m[1])), re.I)]
    if i == 10006549: ms = [m for m in re.finditer(r'<li>((?:(?!</li>).)*)</li>', c['steps'], re.S) if 'Create Invoice' in m[1]]
    if i in LAST_ONLY: ms = ms[-1:]
    assert ms and 'New Customer Payment' not in ' '.join(m[1] for m in ms), i; s = c['steps']
    for m in reversed(ms):
        body = m[1]; k = body.rfind('</p>') if body.rstrip().endswith('</p>') else len(body); s = s[:m.start(1)] + body[:k].rstrip() + html.escape(A if i in UNPAID else P_, quote=True) + body[k:] + s[m.end(1):]
    tot += len(ms); P[i] = {'steps': s}; I[i] = {'base_version': c['version_no'], 'updated_by': c['updated_by']}; print(i, 'UNPAID' if i in UNPAID else 'PAID', len(ms), [html.unescape(re.sub('<[^>]+>', '', m[1]))[:70] for m in ms])
os.makedirs(D, exist_ok=True); json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); json.dump(B, open(D + '/before.json', 'w')); print(len(P), 'tests', tot, 'places')
