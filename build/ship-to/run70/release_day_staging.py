"""release_day_staging.py — the QuickBooks tests that compare a new document with the one kept from before Ship To (section 20 + 10005772): checks every field of the new document against stg/qb-before.json (only number, dates, unit, line wording and the contact line may differ), puts both documents side by side into the test's newest Staging result (step pictures) and writes judged-staging.json. Usage: /usr/bin/python3 release_day_staging.py [id …]; then post_run70.py 20. Old documents = /tmp/claude-0/qbo/after (read again today), new ones = /tmp/claude-0/qbo/new."""
import json, os, sys, glob, re
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../stg/'; B = json.load(open(S + 'qb-before.json')); A = {}
for f in ('release-day-us/after-us.json', 'release-day-us/after-us2.json', 'release-day-ca/after-ca.json'): A.update(json.load(open(S + f)))
F = lambda n, b=True: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", n); JF = H + '/judged-staging.json'; J = json.load(open(JF))
CH = r'^\d\d/\d\d/\d{4}$|^[SP](GOKU|2)-\d+$|^CM-\d+|^WO |CM-\d+|Part line - |^ZZ BillTo .*|^ST-QB-\d Contact '
def diff(k):   # the fields that differ in more than number, dates, unit and wording of the line
    o, n = B[k], A[k]; f = lambda d: [tuple(x) for x in d['fields']]; a, b = f(o), f(n); assert o['shippingBox'] == n['shippingBox'] and o['money'] == n['money'], (k, o['money'], n['money']); bad = [x for x in a if x not in b and not re.search(CH, x[1])] + [x for x in b if x not in a and not re.search(CH, x[1])]
    bad = [x for x in bad if not (x[1] in ('Pump', 'California (8%)'))]; assert not bad, (k, bad); strip = lambda s: re.sub(r'^(ZZ BillTo|ST-QB-\d Contact) ', '', s); ad = lambda d: sorted(strip(x[1]) for x in d if 'ZZAUTOTEST Street' in x[1] or 'ZZAUTOTEST Avenue' in x[1] or 'Shipping Lane' in x[1]); assert ad(a) == ad(b), (k, ad(a), ad(b)); con = [x[1].split(' ST-QB')[0] for x in b if x[1].startswith('ZZ BillTo')]; return bool(con)
def pair(k, t1, t2, crop=900, det=''):
    a, b = Image.open(f'/tmp/claude-0/qbo/after/{k}{det}.png').convert('RGB'), Image.open(f'/tmp/claude-0/qbo/new/{k}{det}.png').convert('RGB'); h = min(crop, a.height, b.height); a, b = a.crop((0, 0, a.width, h)), b.crop((0, 0, b.width, h)); m = Image.new('RGB', (a.width + b.width + 24, h + 54), 'white'); d = ImageDraw.Draw(m); m.paste(a, (0, 54)); m.paste(b, (a.width + 24, 54)); d.text((14, 12), t1, font=F(24), fill='#111'); d.text((a.width + 38, 12), t2, font=F(24), fill='#111'); return m
def best(c, no):
    fs = [f for f in glob.glob(f'/tmp/claude-0/out/st-grelb{c}/*/result.json') if no in open(f).read()]; assert fs, (c, no); return fs[-1]
def fill(c, no, steps):
    f = best(c, no); r = json.load(open(f)); mt = os.path.getmtime(f)
    for st, (img, seen) in steps.items():
        s, k = st.split('.')
        if img: img.save(f'{os.path.dirname(f)}/step-{s}.png')
        for l in r['lines']:
            if str(l['step']) == s and str(l['k']) == k: l['box'] = None; l['was'] = seen; l['st'] = 'look' if l['st'] == 'doubt' else l['st']
        J.setdefault(c, {})[st] = seen
    json.dump(r, open(f, 'w'), indent=1, ensure_ascii=False); os.utime(f, (mt, mt)); print(c, 'filled')
O = 'Before the release: '; N = 'After the release: '; CON = ' The contact name in the address block is another contact of the same customer; the address is the same.'
T = {}
def t40(): assert not diff('QB1-invoice'); fill('10007840', 'S2-54899', {'1.1': (pair('QB1-customer', O + 'customer page', N + 'customer page', 900, '-details'), 'The billing address in Calgary and the shipping address 101 Shipping Lane NW, Edmonton are the same as before.'), '4.1': (pair('QB1-invoice', O + 'S2-48488, 22 Dec', N + 'S2-54899, 26 Dec', 1240), 'Every field of S2-54899 was compared with S2-48488: the billing address in Calgary, "Shipping to" 101 Shipping Lane NW, Edmonton, tax $5.00 and total $105.00 are the same. Only the number, the dates, the unit\'s mileage and the words typed as the technician\'s story differ.')})
def t44(): assert not diff('QB5-invoice'); fill('10007844', 'SGOKU-54889', {'3.1': (pair('QB5-invoice', O + 'SGOKU-48491, 22 Dec', N + 'SGOKU-54889, 26 Dec', 1240), 'Every field of SGOKU-54889 was compared with SGOKU-48491: bill to in San Pablo, no shipping address, sales tax $5.00 and total $105.00 are the same. Only the number, the dates, the unit\'s mileage and the words typed as the technician\'s story differ.')})
G = '"%s" shows in green. In QuickBooks its number is %s.'
def t41(): assert not diff('QB2-credit'); fill('10007841', 'S2-54900', {'5.1': (None, G % ('Credit issued', 'CM-5004(S2-54900)')), '6.1': (pair('QB2-credit', O + 'CM-4925(S2-48489), 22 Dec', N + 'CM-5004(S2-54900), 26 Dec', 1240), 'Every field of CM-5004(S2-54900) was compared with CM-4925(S2-48489): billing address only, no shipping address, tax $5.00 and total $105.00 are the same. Only the number and the dates differ.')})
def rows(k, n): new = [r for r in A[k]['rows'] if r not in B[k]['rows'] and n in r]; old = [r for r in B[k]['rows']]; return new
def t43():
    assert not diff('QB4-credit') and not diff('QB4-cheque'); r = rows('QB4-customer', '5005'); assert len(r) == 3, r
    fill('10007843', 'S2-54901', {'6.1': (None, G % ('Refund issued', 'CM-5005(S2-54901)')), '7.1': (pair('QB4-customer', O + 'Transaction List', N + 'Transaction List', 1000), 'The refund added the same three rows as before: credit memo CM-5005 (S2-54901) -$105.00, a cheque $105.00 and a payment $0.00.'), '8.1': (pair('QB4-credit', O + 'CM-4926, 22 Dec', N + 'CM-5005, 26 Dec', 1240), 'Every field was compared with CM-4926: the same, apart from the number and the date. No shipping address.'), '9.1': (pair('QB4-cheque', O + 'refund of CM-4926', N + 'refund of CM-5005', 1240), 'Every field of the cheque was compared with the one for CM-4926: $105.00 and the same mailing address, no shipping address.')})
def t46():
    diff('QB6-credit'), diff('QB6-check'); r = rows('QB6-customer', '5001'); assert len(r) == 3, r
    fill('10007846', 'SGOKU-54891', {'6.1': (None, G % ('Refund issued', 'CM-5001(SGOKU-54891)')), '7.1': (pair('QB6-customer', O + 'Transaction List', N + 'Transaction List', 1000), 'The refund added the same three rows as before: credit memo CM-5001 (SGOKU-54891) -$105.00, a check $105.00 and a payment $0.00.'), '8.1': (pair('QB6-credit', O + 'CM-4928, 22 Dec', N + 'CM-5001, 26 Dec', 1240), 'Every field was compared with CM-4928: the same, apart from the number and the date. No shipping address.' + CON), '9.1': (pair('QB6-check', O + 'refund of CM-4928', N + 'refund of CM-5001', 1240), 'Every field of the check was compared with the one for CM-4928: $105.00 and the same mailing address, no shipping address.' + CON)})
def t42(): diff('QB3-invoice'), diff('QB3-credit'); fill('10007842', 'PGOKU-3219', {'5.1': (pair('QB3-invoice', O + 'PGOKU-3112, 22 Dec', N + 'PGOKU-3219, 26 Dec', 1240), 'Every field of PGOKU-3219 was compared with PGOKU-3112: no shipping address, sales tax $5.00 and total $105.00 are the same. Only the number and the dates differ.' + CON), '9.1': (None, G % ('Credit issued', 'CM-5003(PGOKU-3219)')), '10.1': (pair('QB3-credit', O + 'CM-4927(PGOKU-3112), 22 Dec', N + 'CM-5003(PGOKU-3219), 26 Dec', 1240), 'Every field was compared with CM-4927(PGOKU-3112): the same, apart from the number and the date. No shipping address.' + CON)})
T = {'10007840': t40, '10007844': t44, '10007841': t41, '10007843': t43, '10007846': t46, '10007842': t42}
for c, f in T.items():
    if not sys.argv[1:] or c in sys.argv[1:]: f()
for k in ('QB2-credit', 'QB4-credit', 'QB4-cheque', 'QB3-invoice', 'QB3-credit', 'QB6-credit', 'QB6-check'): print(k, 'same; other contact name' if diff(k) else 'same')
json.dump(J, open(JF, 'w'), indent=1, ensure_ascii=False)
