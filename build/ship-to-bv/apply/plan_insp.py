# C10005691: the route to a work order from an inspection, found on 23 Dec 2026 (walks w104 to w113). Expected lines untouched except the checked line and marker.
# Asset page → Inspections tab → Action column "Build lines" → "A new work order". The button shows only for a completed inspection with an item marked "Not OK".
import json, sys, re, html, os; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); D = os.path.abspath(sys.argv[1]); os.chdir('../../bill-to-bv'); from tms_client import TMS
e = lambda s: html.escape(s, quote=True); V = 'against build v26.50.3-2d2209a (QA site sv13430) on 12/23/2026.'; NEW = 'click Work Orders in the top menu, then "Create Work Order", pick the customer and the asset, then "Save".'
def lit(b, old, new):
    a = '<li>' + old + '</li>'; assert b.count(a) == 1, (b.count(a), old); return b.replace(a, ''.join('<li>' + e(x) + '</li>' for x in ([new] if isinstance(new, str) else new)))
def items(b): return re.findall(r'<li>((?:(?!</li>).)*)</li>', b, re.S)
P, I, B = {}, {}, {}
def run(i, pre, steps, marker='AUTOMATION: READY'):
    c = TMS().case(i); p, s = c['preconditions'], c['steps']; n0 = len(items(s))
    for k, v in pre: x = [m for m in items(p) if html.unescape(m).startswith(k)]; assert len(x) == 1, (i, k, len(x)); p = lit(p, x[0], v(html.unescape(x[0])))
    for k, v in steps: x = [m for m in items(s) if html.unescape(m).startswith(k)]; assert len(x) == 1, (i, k, len(x)); s = lit(s, x[0], v)
    assert len(items(s)) == n0, i; x, n = re.subn(r'<p>Partly checked against[^<]*</p>\s*<p>AUTOMATION:[^<]*</p>\s*$', f'<p>Last checked {V}</p><p>{marker}</p>', c['expected']); assert n == 1, i
    P[i] = {'preconditions': p, 'steps': s, 'expected': x}; I[i] = {'base_version': c['version_no'], 'updated_by': c['updated_by']}; B[i] = c; print('==', i, c.get('version_no')); print('\n'.join(html.unescape(q) for q in items(p) + ['--'] + items(s)))
run(10005691, [('Sign in', lambda t: t.replace(" and 'Work orders → Create & Edit', and can create work orders from Inspections.", ", 'Work orders → Create & Edit' and 'Work order lines → Create & Edit'.")), ('Have a customer created', lambda t: t.replace("and a completed inspection that can create a work order.", 'and a completed inspection with one item marked "Not OK".'))],
 [('Create a work order from that inspection', 'Open the asset "ST-S8-12 Unit" (on the customer page, "Assets" tab), open its "Inspections" tab, click "Build lines" on the completed inspection, then "A new work order" (work order ST-S8-12).')])
os.makedirs(D, exist_ok=True); json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); json.dump(B, open(D + '/before.json', 'w'))
