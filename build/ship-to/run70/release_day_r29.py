"""release_day_r29.py — second whole Staging run (28 Dec 2026 evening): the six QuickBooks tests of section 20 that compare a NEW document with the one kept from before Ship To. Every field of tonight's document is checked against stg/qb-before.json (only number, dates, unit, line wording and the contact line may differ), both documents are put side by side into the step pictures of tonight's result, and judged-r29.json is filled (under a lock). All numbers and dates come from tonight's results and from QuickBooks (stg/release-day-ca29, -us29: repeat-1229/rel_read.sh), none is typed. Usage: /usr/bin/python3 release_day_r29.py [id …]; then ST_ROUND=r29 post_run70.py 20. Old documents' pictures = /tmp/claude-0/qbo/after, new ones = /tmp/claude-0/qbo/new29."""
import fcntl, json, os, sys, glob, re
from datetime import date
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../stg/'; T0 = float(open('/tmp/claude-0/shipto/r29.start').read()); B = json.load(open(S + 'qb-before.json')); A = {}
for f in ('release-day-us29/qb-before.json', 'release-day-ca29/qb-before.json'):
    if os.path.exists(S + f): assert os.path.getmtime(S + f) > T0, f; A.update(json.load(open(S + f)))
NEW = '/tmp/claude-0/qbo/new29/'; F = lambda n, b=True: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", n); JF = H + '/judged-r29.json'; J = {}
CH = r'^\d\d/\d\d/\d{4}$|^[SP](GOKU|2)-\d+$|^CM\w*-\d+|^WO |CM\w*-\d+|Part line - |^ZZ BillTo .*|^ST-QB-\d Contact '
def new(k, det=''): p = f'{NEW}{k}{det}.png'; assert os.path.getmtime(p) > T0, p; return p
def diff(k):   # the fields that differ in more than number, dates, unit and wording of the line
    o, n = B[k], A[k]; f = lambda d: [tuple(x) for x in d['fields']]; a, b = f(o), f(n); assert o['shippingBox'] == n['shippingBox'] and o['money'] == n['money'], (k, o['money'], n['money']); bad = [x for x in a if x not in b and not re.search(CH, x[1])] + [x for x in b if x not in a and not re.search(CH, x[1])]
    assert not bad, (k, bad); strip = lambda s: re.sub(r'^(ZZ BillTo|ST-QB-\d Contact) ', '', s); ad = lambda d: sorted(strip(x[1]) for x in d if 'ZZAUTOTEST Street' in x[1] or 'ZZAUTOTEST Avenue' in x[1] or 'Shipping Lane' in x[1]); assert ad(a) == ad(b), (k, ad(a), ad(b)); con = [x[1].split(' ST-QB')[0] for x in b if x[1].startswith('ZZ BillTo')]; return bool(con)
def pair(k, t1, t2, crop=900, det=''):
    a, b = Image.open(f'/tmp/claude-0/qbo/after/{k}{det}.png').convert('RGB'), Image.open(new(k, det)).convert('RGB'); h = min(crop, a.height, b.height); a, b = a.crop((0, 0, a.width, h)), b.crop((0, 0, b.width, h)); m = Image.new('RGB', (a.width + b.width + 24, h + 54), 'white'); d = ImageDraw.Draw(m); m.paste(a, (0, 54)); m.paste(b, (a.width + 24, 54)); d.text((14, 12), t1, font=F(24), fill='#111'); d.text((a.width + 38, 12), t2, font=F(24), fill='#111'); return m
def tall(k, t1, t2):   # a US invoice is longer than the window: both documents in one tall picture each, with the tax and the total (qbo/full.mjs, tonight)
    f = [f'/tmp/claude-0/qbo/out/{k}-{w}-full.png' for w in ('old', 'new')]; assert all(os.path.getmtime(x) > T0 for x in f), f; txt = [json.load(open(x.replace('-full.png', '-boxes.json'))) for x in f]; assert any(val(A, k, DOC) in x[0] for x in txt[1]) and any(val(B, k, DOC) in x[0] for x in txt[0]), (k, 'another document on the tall picture')
    a, b = [Image.open(x).convert('RGB') for x in f]; m = Image.new('RGB', (a.width + b.width + 24, a.height + 54), 'white'); d = ImageDraw.Draw(m); m.paste(a, (0, 54)); m.paste(b, (a.width + 24, 54)); d.text((14, 12), t1, font=F(24), fill='#111'); d.text((a.width + 38, 12), t2, font=F(24), fill='#111'); return m
def best(c):   # tonight's newest result of the test
    fs = [f for f in glob.glob(f'/tmp/claude-0/out/st-grel29{c}*/*/result.json') if os.path.getmtime(f) > T0]; assert fs, (c, 'no result of tonight'); f = max(fs, key=os.path.getmtime); assert not json.load(open(f)).get('stopped'), (c, 'stopped'); return f
def fill(c, no, steps):
    f = best(c); r = json.load(open(f)); mt = os.path.getmtime(f); assert no in json.dumps(r['jobs']), (c, no)
    for st, (img, seen) in steps.items():
        s, k = st.split('.')
        if img: img.save(f'{os.path.dirname(f)}/step-{s}.png')
        for l in r['lines']:
            if str(l['step']) == s and str(l['k']) == k: assert l['st'] in ('look', 'doubt', 'seen', 'ok'), (c, st, l['st']); l['box'] = None; l['was'] = seen; l['st'] = 'look' if l['st'] == 'doubt' else l['st']
        J.setdefault(c, {})[st] = seen
    json.dump(r, open(f, 'w'), indent=1, ensure_ascii=False); os.utime(f, (mt, mt)); print(c, 'filled', no, ' | '.join(f'{k}: {v}' for k, (_, v) in steps.items())[:900])
O = 'Before the release: '; N = 'After the release: '; CON = ' The contact name in the address block is another contact of the same customer; the address is the same.'
con = lambda b: CON if b else ''
def val(d, k, rx): m = [x[1] for x in d[k]['fields'] if re.fullmatch(rx, x[1])]; assert m, (k, rx); return m[0]
def job(c): return next(iter(json.load(open(best(c)))['jobs'].values()))['number']
DOC = r'[SP](?:GOKU|2)-\d+'; CMR = r'CM\w*-\d+\(' + DOC + r'\)'
def day(d, k):   # the document's own date in QuickBooks, as "28 Dec" (Canada day first, US month first)
    a = [int(x) for x in val(d, k, r'\d\d/\d\d/\d{4}').split('/')]; t = date(a[2], a[1], a[0]) if d[k]['company'] == 'STAGING Canada' else date(a[2], a[0], a[1]); return f'{t.day} {t:%b}'
def names(k, rx, c):   # old and new number; the new one must be the document of tonight's result
    o, n = val(B, k, rx), val(A, k, rx); assert o != n and job(c) in n, (k, o, n, job(c)); assert day(A, k) != day(B, k), (k, day(A, k)); return o, n
def titles(k, rx, c): o, n = names(k, rx, c); return (O + f'{o}, {day(B, k)}', N + f'{n}, {day(A, k)}'), o, n
short = lambda cm: cm.split('(')[0]
def money(k, *must):   # the amount stands on the page or in a box (a Canadian invoice has its tax in a box, without the $)
    have = set(A[k]['money']) | {x[1] for x in A[k]['fields']}; [need(v in have or v[1:] in have, k, v) for v in must]
def need(ok, *t): assert ok, t
def refund(k, n):   # the rows one refund adds in the customer's list: the same kinds, amounts and states as before
    pick = lambda D, cm: [re.sub(r'^\d\d/\d\d/\d\d ', '', r).replace(cm, '#') for r in D[k]['rows'] if cm in r]; norm = lambda L: sorted((re.match(r'(Payment|Cheque|Check|Credit Memo)', r).group(1), re.search(r'(.?\$[\d,.]+) (\w+)$', r).group(0).strip()) for r in L); oc = short(next(m.group(0) for r in B[k]['rows'] if (m := re.search(CMR, r)))); a, b = pick(B, oc), pick(A, short(n)); assert len(b) == 3 and norm(a) == norm(b), (k, a, b); return norm(a), norm(b)
def listed(k, n):   # the picture cuts the Amount column off: the three rows of the refund, as read from the two lists, are written under it
    a, b = refund(k, n); im = pair(k, O + 'Transaction List', N + 'Transaction List', 1000); h = im.height; m = Image.new('RGB', (im.width, h + 190), 'white'); m.paste(im, (0, 0)); d = ImageDraw.Draw(m); half = im.width // 2 + 26
    for x, L in ((14, a), (half, b)):
        d.text((x, h + 12), 'The rows of this refund in the list, with their amount and status:', font=F(20), fill='#111'); [d.text((x + 20, h + 50 + 38 * i), f'{t}: {v}', font=F(22, False), fill='#111') for i, (t, v) in enumerate(L)]
    return m
def cheque(k, n): assert any(short(n) in x[1] for x in A[k]['fields']), (k, n); money(k, '$105.00')
def t40():
    c = '10007840'; k = 'QB1-invoice'; assert not diff(k); addr = lambda D: re.search(r'Billing address .*? CAN Shipping address .*? CAN', D['QB1-customer']['details']).group(0); assert addr(A) == addr(B) and 'Calgary' in addr(A) and '101 Shipping Lane NW, Edmonton' in addr(A), addr(A); T, o, n = titles(k, DOC, c); assert A[k]['shippingBox'] and any('101 Shipping Lane NW' in x[1] for x in A[k]['fields']) and any('Calgary' in x[1] for x in A[k]['fields']); money(k, '$5.00', '$105.00')
    fill(c, n, {'1.1': (pair('QB1-customer', O + 'customer page', N + 'customer page', 900, '-details'), 'The billing address in Calgary and the shipping address 101 Shipping Lane NW, Edmonton are the same as before.'), '4.1': (pair(k, *T, 1240), f'Every field of {n} was compared with {o}: the billing address in Calgary, "Shipping to" 101 Shipping Lane NW, Edmonton, tax $5.00 and total $105.00 are the same. Only the number, the dates, the unit\'s mileage and the words typed as the technician\'s story differ.')})
def t44():
    c = '10007844'; k = 'QB5-invoice'; cn = diff(k); T, o, n = titles(k, DOC, c); assert not A[k]['shippingBox'] and any('San Pablo' in x[1] for x in A[k]['fields']); money(k, '$5.00', '$105.00'); fill(c, n, {'3.1': (tall(k, *T), f'Every field of {n} was compared with {o}: bill to in San Pablo, no shipping address, sales tax $5.00 and total $105.00 are the same. Only the number, the dates, the unit\'s mileage and the words typed as the technician\'s story differ.' + con(cn))})
def t41():
    c = '10007841'; k = 'QB2-credit'; cn = diff(k); T, o, n = titles(k, CMR, c); assert not A[k]['shippingBox']; money(k, '$5.00', '$105.00'); fill(c, job(c), {'6.1': (pair(k, *T, 1240), f'Every field of {n} was compared with {o}: billing address only, no shipping address, tax $5.00 and total $105.00 are the same. Only the number and the dates differ.' + con(cn))})
def cash(c, q, w):   # a cash refund: the three rows in the list, the credit memo, the cheque (Canada) or check (US)
    k = q + '-credit'; h = f'{q}-{w}'; c1, c2 = diff(k), diff(h); T, o, n = titles(k, CMR, c); cheque(h, n); assert not A[k]['shippingBox'] and not A[h]['shippingBox']; money(k, '$5.00', '$105.00'); so, sn = short(o), short(n)
    fill(c, job(c), {'7.1': (listed(q + '-customer', n), f'The refund added the same three rows as before: credit memo {sn} ({job(c)}) -$105.00, a {w} $105.00 and a payment $0.00.'), '8.1': (pair(k, *T, 1240), f'Every field was compared with {so}: the same, apart from the number and the date. No shipping address, tax $5.00, total $105.00.' + con(c1)), '9.1': (pair(h, O + f'refund of {so}', N + f'refund of {sn}', 1240), f'Every field of the {w} was compared with the one for {so}: $105.00 and the same mailing address, no shipping address, no tax.' + con(c2))})
def t42():
    c = '10007842'; k, h = 'QB3-invoice', 'QB3-credit'; c1, c2 = diff(k), diff(h); T1, o1, n1 = titles(k, DOC, c); T2, o2, n2 = titles(h, CMR, c); assert not A[k]['shippingBox'] and not A[h]['shippingBox']; money(k, '$5.00', '$105.00'); money(h, '$5.00', '$105.00')
    fill(c, n1, {'5.1': (tall(k, *T1), f'Every field of {n1} was compared with {o1}: bill to in San Pablo, no shipping address, sales tax $5.00 and total $105.00 are the same. Only the number and the dates differ.' + con(c1)), '10.1': (pair(h, *T2, 1240), f'Every field of {n2} was compared with {o2}: the same, apart from the number and the date. No shipping address.' + con(c2))})
T = {'10007840': t40, '10007844': t44, '10007841': t41, '10007843': lambda: cash('10007843', 'QB4', 'cheque'), '10007846': lambda: cash('10007846', 'QB6', 'check'), '10007842': t42}
for c, f in T.items():
    if sys.argv[1:] and c not in sys.argv[1:]: continue
    try: f()
    except (AssertionError, FileNotFoundError, KeyError) as e: J.pop(c, None); print(c, 'NOT YET', type(e).__name__, str(e)[:900])
with open(JF + '.lock', 'w') as lk:   # other people write into this file too: lock, read again, only my tests, write
    fcntl.flock(lk, fcntl.LOCK_EX); now = json.load(open(JF)) if os.path.exists(JF) else {}; now.update(J); tmp = JF + '.tmp'; json.dump(now, open(tmp, 'w'), indent=1, ensure_ascii=False); os.replace(tmp, JF)
