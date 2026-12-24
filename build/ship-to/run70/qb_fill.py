# qb_fill.py — puts what QuickBooks showed (testing-tools/qbo pictures + boxes) into each Ship To QuickBooks test's newest result: step pictures, marks and judged lines, ready for post_run70.py
import glob, json, os, re, shutil, time
from PIL import Image, ImageDraw, ImageFont
O = '/tmp/claude-0/qbo/out/'; H = os.path.dirname(os.path.abspath(__file__)); JF = f'{H}/judged.json'; J = json.load(open(JF))
F = lambda n, b=False: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", n)
best = {}
for f in glob.glob('/tmp/claude-0/out/*/*/result.json'):
    j = json.load(open(f)); 
    if not j.get('stopped'): best[j['id']] = max([best.get(j['id'], f), f], key=os.path.getmtime)
def box(stem, pat, which=0, wide=True):
    b = json.load(open(f'{O}{stem}-boxes.json')); m = [x for x in b if re.search(pat, x[0])]
    if not m: raise SystemExit(f'{stem}: nothing matches {pat}')
    x = m[which]; return [x[1] - 4, x[2] - 3, x[3] + 8, x[4] + 6]
def join(a, b): x, y = min(a[0], b[0]), min(a[1], b[1]); return [x, y, max(a[0] + a[2], b[0] + b[2]) - x, max(a[1] + a[3], b[1] + b[3]) - y]
def pic(stem, h, panel=None):
    im = Image.open(f'{O}{stem}').convert('RGB'); im = im.crop((0, 0, im.width, min(h, im.height)))
    pb = None
    if panel:
        ph = 80 + 34 * len(panel); n = Image.new('RGB', (im.width, im.height + ph), 'white'); n.paste(im, (0, 0)); d = ImageDraw.Draw(n); y = im.height + 14
        d.rectangle([0, im.height, im.width, im.height + 3], fill='#666'); d.text((30, y), 'Stored on this record in QuickBooks, read from the record\'s own data (QuickBooks shows it on no screen):', font=F(19, True), fill='#111'); y += 40; y0 = y
        for t in panel: d.text((50, y), t, font=F(21), fill='#111'); y += 34
        pb = [36, y0 - 6, 900, y - y0 + 6]; im = n
    return im.resize((im.width * 2, im.height * 2), Image.LANCZOS), pb
CA, AZ, NT = [195, 765, 1118, 21], [195, 861, 1118, 21], [195, 933, 1118, 21]
def rep(a): d = json.load(open(f'{O}rep-{a}.json')); return [d[k] for k in ('California Department of Tax and Fee Administration', 'Arizona Department of Revenue', 'No Tax Agency')]
def put(cid, step, im, lines):  # lines: {k: (seen, box or None)}
    im, pb = im; d = os.path.dirname(best[cid]); im.save(f'{d}/step-{step}.png'); r = json.load(open(best[cid]))
    for k, (seen, b) in lines.items():
        J.setdefault(cid, {})[f'{step}.{k}'] = seen; l = next(l for l in r['lines'] if l['step'] == step and l['k'] == k); b = pb if b == 'panel' else b
        l['box'] = [v * 2 for v in b] if b else None; l['was'] = seen
    mt = os.path.getmtime(best[cid]); json.dump(r, open(best[cid], 'w'), indent=1, ensure_ascii=False); os.utime(best[cid], (mt, mt))
inv = lambda c: f'{c}-Invoice'; full = lambda s: f'{s}-full.png'
# Canada
def ca_ship(c, pat): return box(inv(c), pat)
def ca_tax(c, tax, tot): s = inv(c); return join(box(s, r'^GST/HST @'), box(s, rf'^{tot}$'))
put('10005761', 3, pic(full(inv('10005761')), 1090), {1: ('"Shipping to" reads "1301 Ellis Street", "Gate 3", "Kelowna British Columbia", "V1Y 8F1".', ca_ship('10005761', '^1301 Ellis')), 2: ('Invoice S13430-25943: tax 5.00, total 105.00, as in ShopView.', ca_tax('10005761', 5, '105.00'))})
put('10005762', 3, pic(full(inv('10005762')), 1090), {1: ('Invoice S13430-25993: tax 12.00, total 112.00, as in ShopView.', ca_tax('10005762', 12, '112.00')), 2: ('Every line has the tax code "ST Ship To 12%", the one this test\'s tax is matched to, although "Shipping to" is Spokane, Washington, USA.', join(box(inv('10005762'), '^ST Ship To 12%$', 0), box(inv('10005762'), '^ST Ship To 12%$', 1)))})
for c, n in (('10005763', 'CM-4439'), ('10005764', 'CM-4441')):
    s = f'{c}-CreditMemo'; put(c, 6, pic(full(s), 1050), {1: (f'Credit memo {n}: tax $5.00, total $105.00, as in ShopView.', join(box(s, '^GST/HST @'), box(s, r'^\$105.00$', 1)))})
s = '10005765-CreditMemo'; put('10005765', 7, pic(full(s), 1050), {1: ('Credit memo CM-4450: total $105.00, the same as in step 3.', join(box(s, '^Total$'), box(s, r'^\$105.00$', 0)))})
def chq(c, kind, tot, cm):
    s = f'{c}-{kind}'; w = kind.lower(); return pic(full(s), 900), {1: (f'The {w} "Refund of credit {cm}" is for ${tot}.', join(box(s, '^Total$'), box(s, rf'^\${tot}$', -1))), 2: (f'The {w} has only "Mailing address", the customer\'s own one. There is no Ship To or shipping address on it.', box(s, '^ZZ BillTo'))}
put('10005765', 8, *chq('10005765', 'Cheque', '105.00', 'CM-4450'))
s = inv('10005766'); put('10005766', 3, pic(full(s), 1090), {1: ('No shipping address: the invoice has only "Billing address". QuickBooks does not draw the "Shipping to" box when there is nothing in it.', box(s, '^ZZ BillTo')), 2: ('Invoice S13430-25946: total 105.00, as in ShopView.', box(s, '^105.00$', 0))})
J.setdefault('10005770', {})['1.1'] = 'The part sale\'s Finance tab is open with "Create Invoice".'; put('10005770', 3, pic(full(inv('10005770')), 1090), {1: ('Invoice P13430-509: "Shipping to" reads "422 Macaw Avenue", "Vancouver British Columbia", "V5K 9F1".', ca_ship('10005770', '^422 Macaw'))})
def stored(c, ab, addr, tail): return pic(full(f'{c}{ab}-CreditMemo'), 640, addr)
# United States
def us_tax(c, tot): s = inv(c); return join(box(s, '^Sales tax$'), box(s, rf'^\${tot}$', -1))
us_tot = lambda c, tot: join(box(inv(c), '^Invoice total$'), box(inv(c), rf'^\${tot}$', 0))
def us(c): return pic(full(inv(c)), 1420)
put('10007831', 3, us('10007831'), {1: ('"Ship to" reads "2 Frank H Ogawa Plaza", "Suite 300", "Oakland, California 94612 USA".', box(inv('10007831'), '^2 Frank')), 2: ('Invoice S13430-25945: sales tax $7.25, total $107.25, as in ShopView.', us_tax('10007831', '107.25'))})
put('10007836', 3, us('10007836'), {1: ('"Ship to" reads "7 Frank H Ogawa Plaza", "Oakland, California 94612 USA".', box(inv('10007836'), '^7 Frank')), 2: ('Invoice P13430-508: sales tax $7.25, total $107.25, as in ShopView.', us_tax('10007836', '107.25'))}); J['10007836']['1.1'] = 'The part sale\'s Finance tab is open with "Create Invoice".'
put('10007837', 3, us('10007837'), {1: ('"Ship to" reads "1307 Ellis Street", "Kelowna British Columbia", "V1Y 8G7", "CAN".', box(inv('10007837'), '^1307 Ellis')), 2: ('Invoice S13430-25951: sales tax $12.00, total $112.00, as in ShopView.', us_tax('10007837', '112.00'))})
s = '10007832-CreditMemo'; put('10007832', 6, pic(full(s), 1000), {1: ('Credit memo CM-4440: tax $12.00, total $112.00, as in ShopView.', join(box(s, r'^\$12.00$'), box(s, r'^\$112.00$', 1)))})
s = '10007833-CreditMemo'; put('10007833', 6, pic(full(s), 1000), {1: ('Credit memo CM-4442: total $107.25, the same as in step 3.', join(box(s, '^Total$'), box(s, r'^\$107.25$', 1)))})
s = '10007834-CreditMemo'; put('10007834', 7, pic(full(s), 1000), {1: ('Credit memo CM-4449: total $107.25, the same as in step 3.', join(box(s, '^Total$'), box(s, r'^\$107.25$', 0)))}); put('10007834', 8, *chq('10007834', 'Check', '107.25', 'CM-4449'))
# report tests
def report(c, prev, cur, inv_no, l4):
    a, b = rep(prev), rep(cur); put(c, 1, pic(f'rep-{prev}.png', 1020), {1: (f'Before: California {a[0]}, Arizona {a[1]}, No Tax Agency {a[2]}.', CA)}); put(c, 4, us(c), l4)
    D = lambda i: round(float(b[i][1:].replace(',', '')) - float(a[i][1:].replace(',', '')), 2); return a, b, D
def four(c, no, tax, tot): return f'Invoice {no}: sales tax ${tax}, total ${tot}, as in ShopView.', us_tax(c, tot)
a, b, D = report('10005767', 'base', '10005767', '', {1: four('10005767', 'S13430-25994', '12.00', '112.00')}); assert (D(0), D(1), D(2)) == (12.0, 0, 0); put('10005767', 5, pic('rep-10005767.png', 1020), {1: (f'After: California {b[0]}, which is $12.00 more. Arizona {b[1]} and No Tax Agency {b[2]} did not change.', CA)})
a, b, D = report('10005768', '10005767', '10005768', '', {1: four('10005768', 'S13430-25995', '12.00', '112.00')}); assert (D(0), D(1), D(2)) == (0, 0, 12.0); put('10005768', 5, pic('rep-10005768.png', 1020), {1: (f'After: California {b[0]} and Arizona {b[1]}, the same as before. The $12.00 is under "No Tax Agency" ({a[2]} before, {b[2]} now), which belongs to none of the states.', join(CA, AZ))})
a, b, D = report('10007902', '10005768', '10007902', '', {1: ('"Ship to" reads "1500 Marilla Street", "Dallas, Texas 75201 USA".', box(inv('10007902'), '^1500 Mar')), 3: four('10007902', 'S13430-25996', '12.00', '112.00'), 2: ('The lines show "Taxable (8%)"; "See the math" on the invoice shows the sales tax rate "California (8%)".', join(box(inv('10007902'), r'^Taxable \(8%\)$', 0), box(inv('10007902'), r'^Taxable \(8%\)$', 1)))}); assert (D(0), D(1), D(2)) == (12.0, 0, 0); put('10007902', 5, pic('rep-10007902.png', 1020), {1: (f'After: California {b[0]}, which is $12.00 more. Arizona {b[1]} and No Tax Agency {b[2]} did not change.', CA)})
f = f"{os.path.dirname(best['10007902'])}/step-4.png"; im = Image.open(f); m = Image.open(f'{O}10007902-Invoice-math.png').convert('RGB').crop((860, 0, 1440, 250)); m = m.resize((m.width * 2, m.height * 2), Image.LANCZOS); n = Image.new('RGB', (im.width, im.height + m.height + 90), 'white'); n.paste(im, (0, 0)); ImageDraw.Draw(n).text((40, im.height + 24), 'The same invoice after "See the math" was clicked:', font=F(38, True), fill='#111'); n.paste(m, (40, im.height + 90)); n.save(f)
r = json.load(open(best['10007902'])); l = next(l for l in r['lines'] if l['step'] == 4 and l['k'] == 2); l['box'] = [40 + 60, im.height + 90 + 185, 1040, 140]; json.dump(r, open(best['10007902'], 'w'), indent=1, ensure_ascii=False)
a, b, D = report('10007835', '10007902', '10007835', '', {1: ('There is no "Ship to" box on the invoice, only "Bill to". QuickBooks offers "Add shipping info" instead.', box(inv('10007835'), '^Add shipping info$')), 2: four('10007835', 'S13430-26000', '5.00', '105.00')}); assert (D(0), D(1), D(2)) == (5.0, 0, 0); put('10007835', 5, pic('rep-10007835.png', 1020), {1: (f'After: California {b[0]}, which is $5.00 more. Arizona {b[1]} and No Tax Agency {b[2]} did not change.', CA)})
# stored addresses
def raw(stem): m = set(re.findall(r'"shipAddress":\{"freeFormAddressLine":"([^"]*)"', open(f'{O}{stem}-raw.txt').read())); assert len(m) == 1, (stem, m); return [x for x in m.pop().split('\\r\\n') if x.strip()]
def cm(c, step, stem, num, extra=''):
    a = raw(stem); put(c, step, pic(full(stem), 640, a), {1: (extra or f'Credit memo {num} is in QuickBooks.', 'panel' if extra else None)}); return a
q = lambda a: ', '.join(f'"{" ".join(x.split())}"' for x in a)
NOCA = ' For a Canadian address QuickBooks leaves the country out, as this test says.'
for c, n1, n2, s1, s2, t in (('10007838', 'CM-4452', 'CM-4453', 'S13430-25992', 'P13430-517', NOCA), ('10007839', 'CM-4446', 'CM-4447', 'S13430-25976', 'P13430-516', '')):
    a = cm(c, 1, f'{c}a-CreditMemo', f'{n1} (work order {s1})'); b = cm(c, 2, f'{c}b-CreditMemo', f'{n2} (part sale {s2})'); assert a == b, (a, b)
    ia, _ = pic(full(f'{c}a-CreditMemo'), 640, a); ib, _ = pic(full(f'{c}b-CreditMemo'), 640, b); n = Image.new('RGB', (ia.width, ia.height + ib.height)); n.paste(ia, (0, 0)); n.paste(ib, (0, ia.height)); put(c, 3, (n, [36, 640 + 48, 900, 34 * len(a) + 6]), {1: (f'Both credit memos hold {q(a)}.{t}', 'panel')})
for c, n, s, kind, t in (('10007905', 'CM-4448', 'S13430-25982', 'Cheque', NOCA), ('10007906', 'CM-4451', 'S13430-25983', 'Check', '')):
    st = f'{c}-CreditMemo'; w = kind.lower(); tot = '105.00' if kind == 'Cheque' else '107.25'
    put(c, 5, pic(full(st), 1000), {1: (f'Credit memo {n} for {s} is in QuickBooks, marked paid by a refund, and the {w} for ${tot} is there too (it is on the last screenshot).', join(box(st, '^Total$'), box(st, rf'^\${tot}$', 0)))})
    cm(c, 6, st, n, f'Credit memo {n} holds {q(raw(st))}.{t}'); p, l = chq(c, kind, tot, n); assert 'shipAddress":{' not in open(f'{O}{c}-{kind}-raw.txt').read(); put(c, 7, p, {1: l[2]})
json.dump(J, open(JF, 'w'), indent=1, ensure_ascii=False); print('ok')
