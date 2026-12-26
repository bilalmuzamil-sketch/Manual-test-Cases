"""reply_stefan.py — 26 Dec 2026: the QA result of Stefan's Ship To list as a reply to his comment 84906 on SV-13430 (QA lead: "post the results in the reply there too with the annotated screenshots … mention in that reply the link of that defect").
One reply with every point, as he asked. Usage: python3 reply_stefan.py text | post | fix <commentId>"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../testing-tools'); import jira_comment_as_him as J
K = 'SV-13430'; PIC = '/tmp/claude-0/shipto/reply/p/'; DEF = 'SV-15020'; DU = 'https://shopview.atlassian.net/browse/SV-15020'; HOLD = '/tmp/claude-0/shipto/reply/media.json'
T = lambda s, *m: {'type': 'text', 'text': s, **({'marks': list(m)} if m else {})}; B = {'type': 'strong'}; L = lambda u: {'type': 'link', 'attrs': {'href': u}}; G = {'type': 'textColor', 'attrs': {'color': '#36b37e'}}; R = {'type': 'textColor', 'attrs': {'color': '#de350b'}}
Pp = lambda *c: {'type': 'paragraph', 'content': list(c)}; H = lambda s: {'type': 'heading', 'attrs': {'level': 3}, 'content': [T(s)]}
SECT = [
 ('1. QuickBooks', [
  ('An invoice with a Ship To shows the shipping address in QuickBooks. Checked for a work order and a part sale, in a Canadian and in a US company.', ['01']),
  ('US, a credit with $0 tax and a Ship To: QuickBooks adds no tax and the total is the same as in ShopView. Checked for a work order and a part sale.', ['02']),
  ('US, a part sale credit with tax and no Ship To: the tax and the total are the same as in ShopView.', ['03'])]),
 ('2. Customer and addresses', [
  ('Change Customer, to a customer with a default Ship To and to one without: the address and the tax follow the new customer. When the tax of the default address was deleted, the location\'s own tax is used.', ['04', '05']),
  ('Save clicked while the Google address is still loading: the whole address is saved.', ['06']),
  ('A Quebec address is saved with the right province.', ['07']),
  ('"v2a3c3" typed and Save clicked straight away: the tax that was already selected stays.', ['08']),
  ('Deleting a default address, and deleting an address that somebody else has already deleted: a message appears for the second one.', ['09', '10']),
  ('"Use This Customer" on a work order.', ['11'])]),
 ('3. Work orders, part sales and assets', [
  ('Update All after changing an address\'s tax, also when its old tax was deleted: the open work order and the open part sale get the new tax.', ['12']),
  ('The asset window opened from a Counter Sale has no Ship To field, in New Asset and in Edit Asset.', ['13']),
  ('VIN split: the asset keeps its Ship To.', ['14']),
  ('Create Invoice clicked before the Ship To has finished saving: the invoice has the address that was picked.', ['15']),
  ('Part sales with a Ship To: split, reverse and reissue.', ['16', '17'])]),
 ('4. Documents and reports', [
  ('Prints and history of work orders, estimates and invoices: the Ship To prints where it should, and the history and the log show it.', ['18', '19', '20'], 'one defect: ' + DEF),
  ('Sales tax report: the Ship To column, sorting by it, and the CSV.', ['21', '22']),
  ('The invoice in the customer portal shows the Ship To.', ['23'])]),
 ('5. Customers who don\'t use Ship To', [
  ('Create, invoice, print and sync one work order: nothing looks different. The new documents were compared with ones made on Staging before the release, in ShopView and in QuickBooks.', ['24', '25'])])]
def doc(media):
    fig = lambda n: J.figure(media[n], PIC + n + '.png') if n in media else Pp(T(f'[picture {n}]'))
    c = [Pp(T('→ QA Status: Passed', B), T(', except point 15, which has one defect: '), T(DEF, L(DU))),
         Pp({'type': 'mention', 'attrs': {'id': STEFAN, 'text': '@Stefan Mitrovic'}}, T(' every point of your list was checked on Staging ('), T('https://app.staging.shopview.com', L('https://app.staging.shopview.com')), T('), 26 Dec 2026, builds v26.52.3-96e24f7 and v26.52.3-6122ad8, with QuickBooks connected (one Canadian and one US company). All the results are in '), T('test run 70', L('https://tms.shopview.com/runs/70')), T('.')),
         H('Defect found'), Pp(T('The phone number in the Ship To banner breaks across two lines on printed invoices that have both a Bill To and a Ship To. It happens with an ordinary address in the older invoice design, and with a long address in the modern one. '), T(DEF, L(DU))), fig('00')]
    n = 0
    for h, items in SECT:
        c.append(H(h))
        for t, ps, *bad in items:
            n += 1; c.append(Pp(T(f'{n}. ', B), T(t + ' '), *([T('(PASSED)', B, G)] if not bad else [T('(FAILED', B, R), T(' for the phone number in the banner: ', B, R), T(DEF, L(DU), B), T(')', B, R), T(' Everything else passed.')]))); c += [fig(p) for p in ps]
    return {'type': 'doc', 'version': 1, 'content': c}
s, me = J.call('GET', f'/issue/{K}/comment/84906'); STEFAN = me['author']['accountId']; a = sys.argv[1]
def flat(x): return x.get('text', x.get('attrs', {}).get('text', '')) + ''.join(flat(y) for y in x.get('content', [])) + ('\n' if x['type'] in ('paragraph', 'heading') else '') if isinstance(x, dict) else ''
if a == 'text': print(flat(doc({})))
if a in ('post', 'fix'):
    need = ['00'] + [p for _, i in SECT for t in i for p in t[1]]; M = json.load(open(HOLD)) if os.path.exists(HOLD) else {}
    for n in need:
        if n not in M: M[n] = J.attach(K, PIC + n + '.png'); json.dump(M, open(HOLD, 'w'))
    d = doc(M)
    if a == 'fix': s, j = J.call('PUT', f'/issue/{K}/comment/{sys.argv[2]}', {'body': d}); print(s, str(j)[:200] if s != 200 else j['id'])
    else:
        s, j = J.call('POST', f'/issue/{K}/comment', {'body': d, 'parentId': '84906'})   # a reply under his comment
        if s != 201: print('as a reply:', s, str(j)[:300])
        else: print('posted', j['id'], 'parent', j.get('parentId'))
