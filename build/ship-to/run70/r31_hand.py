"""r31_hand.py — a whole Staging run (30: 29/30 Dec 2026): the results written by hand (release day, address suggestions, portal, old QuickBooks invoices) from those of 26 Dec with tonight's build, numbers and pictures → hand/r31-<id>.json; post: ST_ROUND=r31 python3 post_hand.py hand/r31-*.json"""
import glob, json, os, re, subprocess, time
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); S = '/tmp/claude-0/shipto/'; V = os.environ.get('ST_V') or re.search(r'content="(v[0-9][^"]*)"', subprocess.run(['curl', '-s', '-m', '20', 'https://app.staging.shopview.com/'], capture_output=True, text=True).stdout).group(1); C = S + 'rd/c31/'
W = '10005776 10005785 10005786 10005789 10005790 10005797 10005777 10005778 10005779 10005772 10007845'.split(); DAY = time.strftime('%-d %b %Y', time.gmtime())   # time and day of each test come from its own newest picture
NUM = 'S-' + re.findall(r'NEW work order 10005776 S\d-(\d+)', open(sorted(glob.glob('/tmp/claude-0/st-rd*10005776*.log'), key=os.path.getmtime)[-1]).read())[-1]
def box(k, words, title):   # rows of a customer's Transaction List that name one of these documents: the mark around them (picture is made twice as large)
    R = [r for r in json.load(open(f'/tmp/claude-0/qbo/after/{k}-customer-tall.json')) if any(re.search(r'(^|\s)' + re.escape(w) + r'(\s|$)', r['t']) for w in words)]; assert len(R) == len(words), (k, words, R); y = min(r['y'] for r in R); h = max(r['y'] + r['h'] for r in R) - y
    return f"1280,{round(2 * y)},1470,{round(2 * h) + 2}:good:{title}"
for k in (3, 5): m = Image.open(f'/tmp/claude-0/qbo/after/QB{k}-customer-tall.png').convert('RGB'); m.resize((m.width * 2, m.height * 2), Image.LANCZOS).save(f'{S}rd/QB{k}-tall.png')
for k in ('10005772-invoice', '10005772-customer', 'QB5-invoice'): m = Image.open(f'/tmp/claude-0/qbo/after/{k}.png').convert('RGB'); m.resize((m.width * 2, m.height * 2), Image.LANCZOS).save(f'{S}rd/{k}-2x.png')
m = Image.open(S + 'portal/run-2-2.png').convert('RGB'); ImageDraw.Draw(m).rectangle((2195, 265, 2600, 385), fill='#ffffff'); m.save(S + 'portal/run-2-2-clean.png')
F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n)
t = json.load(open(S + 'portal/data-1.json'))[0]['at'][0]; ship = json.loads(re.search(r'"shipTo":(\{.*?\})', t).group(1)); m = Image.new('RGB', (1900, 820), 'white'); d = ImageDraw.Draw(m); d.text((60, 40), f'Data the portal loaded for invoice S2-54905 ({DAY})', font=F(34, '-Bold'), fill='#111'); d.text((60, 110), '"shipTo"', font=F(32, '-Bold'), fill='#1f3f7a')
for i, (k, v) in enumerate(ship.items()): d.text((90, 200 + 68 * i), f'{k}: {v if v is not None else "(empty)"}', font=F(30), fill='#111')
m.save(S + 'portal/data.png'); assert ship['address1'] == '1501 Ellis Street' and ship['city'] == 'Kelowna'
for a, b in [(f'/tmp/claude-0/qbo/after/QB{k}-customer-tall.png', f'{S}rd/QB{k}-tall.png') for k in (3, 5)] + [(f'/tmp/claude-0/qbo/after/{k}.png', f'{S}rd/{k}-2x.png') for k in ('10005772-invoice', '10005772-customer', 'QB5-invoice')] + [(S + 'portal/run-2-2.png', S + 'portal/run-2-2-clean.png'), (S + 'portal/data-1.json', S + 'portal/data.png')]: q = os.path.getmtime(a); os.utime(b, (q, q))   # the time in the result is the time the screen was seen
P = lambda src, title, *marks: {'src': src, 'title': title, 'marks': list(marks)}
N = {
 '10005776': [P(S + 'rd/after/10005776-1.png', 'Step 1 · The invoice in AccountingHub', '495,565,2325,95:good:The new invoice, $116.03, Posted'), P(C + '10005776.png', 'Step 2 · The invoice, before and now', '270,235,1310,515:good:Before: S-48476, made before Ship To', '1890,235,1310,515:good:Now: ' + NUM + ', the same lines, tax and total')],
 '10005786': [P(C + '10005786.png', 'Steps 1 and 2 · Finance tab of S2-48477, before and now', '975,590,380,100:good:Before: GST (5%) $5.00, total $105.00', '2595,590,380,100:good:Now: GST (5%) $5.00, total $105.00')],
 '10005787': [P(C + '10005787.png', 'Step 2 · Customer card of S2-48472, before and now', '30,585,265,250:good:Before: contact, phone, authorizer and Bill To', '1650,585,265,305:good:Now: the same fields, and under them Ship To "This customer"')],
 '10005789': [P(C + '10005789.png', 'Step 3 · Sales Tax Collected, before and now', '300,270,1240,150:good:Before: no Ship To column', '2598,270,95,150:good:Now: Ship To, blank on both')],
 '10005797': [P(S + 'rd/after/10005797-3.png', 'Steps 2 and 3 · Edit Asset with the typed note', '880,1215,1115,245:good:The note is typed'), P(C + '10005797.png', 'Step 4 · After the X, before and now', '30,130,265,390:good:Before: the window closed, nothing was asked', '1650,130,265,390:good:Now: the same')]}
def old85():   # the wording and marks of the last round, with this round's invoice number and pictures
    j = json.loads(open(f'{H}/hand/r3' + '0-10005785.json').read().replace('/rd/c3' + '0/', '/rd/c31/')); lg = open('/tmp/claude-0/st-rd3110005785.log', errors='replace').read(); n = re.findall(r'NEW work order 10005785 (S\d-\d+)', lg)[-1]
    j['lines'] = [re.sub(r'new invoice INV-S\d-\d+', 'new invoice INV-' + n, x) for x in j['lines']]; j['lines'][0] = re.sub(r', \d+ Dec 2026(, \d\d:\d\d UTC)?', ', 26 Dec 2026', j['lines'][0]); return j
for c in W:
    j = json.load(open(f'{H}/hand/stg-{c}.json')) if c != '10005785' else old85(); L = j['lines'];
    if c in N: j['pics'] = N[c]
    if c == '10005776': j['lines'] = [x.replace('S-49085', NUM) for x in L]
    if c == '10005788': j['pics'][1]['marks'] = ['870,795,1125,300:good:Ship To reads "This customer"; the list holds only this customer and Add Address']; assert all(os.path.getmtime(p['src']) > os.path.getmtime(S + 'r31.start') for p in j['pics'])
    if c == '10005790':
        j['pics'][1]['marks'] = ['600,500,2240,85:good:Step 2: the invoice is listed']; j['pics'][3] = P(C + 'pair-90.png', 'Step 4 · The PDF before the release (left) and now (right)', '1165,335,935,160:good:Now (right) the same Bill To and Remit Payment To as before (left), and no Ship To')
    if c == '10007845':
        L[2] = '- Step 1: PGOKU-3112 and CM-4927(PGOKU-3112) are listed once each with the amounts of the picture from before the release. Seen: one row each, dated 12/22/26, $105.00 each. → Verified (Screenshot 1)'; L[3] = '- Step 2: SGOKU-48491 is listed once, $105.00. Seen: one row, dated 12/22/26. → Verified (Screenshot 2)'
        L.append('- The rows dated 12/26/26 and later in both lists are new invoices and credit memos that my own test runs made after the release.')
        j['pics'][0].update(src=S + 'rd/QB3-tall.png', marks=[box('QB3', ['PGOKU-3112', 'CM-4927(PGOKU-3112)'], 'Step 1: one invoice and one credit memo from before the release')]); j['pics'][1].update(src=S + 'rd/QB5-tall.png', marks=[box('QB5', ['SGOKU-48491'], 'Step 2: one row for SGOKU-48491')]); j['pics'][2]['marks'] = ['170,985,850,250:good:Step 3: only Bill to, no Ship to address', '1040,1225,250,65:good:Step 3: "Add shipping info" is still offered']
    if c == '10005772': j['pics'][0]['src'] = S + 'rd/10005772-invoice-2x.png'; j['pics'][1]['src'] = S + 'rd/10005772-customer-2x.png'
    if c == '10005591': j['pics'][0]['marks'] = ['1035,560,440,70:good:Step 4: the Edit Address window']
    if c == '10005779': j['pics'][0]['marks'] = ['60,185,1000,580:good:The invoice\'s Ship To, complete']
    if c in ('10005777', '10005779'): j['lines'].append('- Invoice S2-54905 was made on Staging on 26 Dec 2026, after the release of Ship To there.')
    if c == '10007845': j['pics'][2]['src'] = S + 'rd/QB5-invoice-2x.png'
    for p in j['pics']: assert os.path.getmtime(p['src']) > os.path.getmtime(S + 'r31.start'), (c, p['src'])
    at = time.strftime('%-d %b %Y, %H:%M', time.gmtime(max(os.path.getmtime(p['src'].replace('c31/', 'after/').replace('.png', '-2.png') if 'c31/' in p['src'] and os.path.exists(p['src'].replace('c31/', 'after/').replace('.png', '-2.png')) else p['src']) for p in j['pics'])))
    j['lines'][0] = re.sub(r'build v[0-9.]+-[0-9a-f]+, 26 Dec 2026(, \d\d:\d\d UTC)?', f'build {V}, {at} UTC', j['lines'][0]); assert V in j['lines'][0], c
    json.dump(j, open(f'{H}/hand/r31-{c}.json', 'w'), indent=1, ensure_ascii=False)
print(len(W), 'written')
