#!/usr/bin/env python3
"""edit_1225c.py — 25 Dec 2026, Rule 174: wording from the newcomer readings of ALL Ship To tests (ship-to/newcomer/reading-part1..5.md). PROPOSAL until the QA lead says yes; then run literally in the Staging run
(proposed_cases.py edits-1225/proposed-c.json) and written by apply_passed.py main --script edit_1225c.py --apply. Usage: python3 edit_1225c.py [-v] [--only id,id] [--apply]"""
import collections, glob, html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); A = '--apply' in sys.argv; V = '-v' in sys.argv; ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
src = open(f'{H}/edit_1225.py').read().split('NL = ')[0]; E = type(sys)('E'); E.__file__ = f'{H}/edit_1225.py'; exec(compile(src, 'edit_1225.py', 'exec'), E.__dict__); q = E.q
C = {c['id']: c for f in glob.glob(f'{H}/edits-1225/base-c/*.json') for c in json.load(open(f))}
ADMIN = 'An administrator makes the records and settings listed below.'
ONEOFF = '(To make a one-off Ship To: on the Customer card click "Ship To", then "Add Address", fill it in, untick "Save to this customer\'s Ship To addresses" and click "Save".)'
UNPAID = '(To leave an invoice unpaid: when the "New Customer Payment" window opens after "Create Invoice", reload the page; closing that window with its X removes the invoice.)'
SEE = ', then click the "Ship To" field to see its list'
COUNTER = 'Every company has one customer for walk-in sales, called its Counter Sale customer; no screen marks it. On the QA site it is "Bowline Energy Services", on Staging "Gennadiy\'s Mobile Truck Repair".'
WO = 'An administrator makes the records and settings listed below. (A new customer needs a contact and an asset before a work order can be made for it.)'
TAXON = ' with Tax Labor, Tax Parts and Tax Shop Supplies all on'
ANYPART = 'One part sold at $100.00 on it is enough.'
F = collections.defaultdict(list)   # test -> [(family, field, old, new)]; old '' with field+ = at the end of the line that holds `new[0]`
def add(i, fam, k, a, b): F[i].append((fam, k, a, b))
for i, c in C.items():
    p = c['pre']; txt = ' '.join(p)
    s1 = next((x for x in p if re.match(r'Sign in as a user whose role', x)), None)
    if s1 and not re.search(r'\ban admin', txt): add(i, 'who prepares', 'preconditions', s1, f'{s1} {WO if "work order" in txt.lower().replace(s1.lower(), "") else ADMIN}')
    l = next((x for x in p if 'one-off' in x and re.search(r'created|have', x, re.I)), None)
    if l and 'untick' not in txt: add(i, 'one-off address', 'preconditions', l, f'{l} {ONEOFF}')
    l = next((x for x in p if re.search(r'with no payment|not paid|unpaid', x)), None)
    if l: add(i, 'unpaid invoice', 'preconditions', l, f'{l} {UNPAID}')
    l = next((x for x in p if re.match(r'Have (a|two) tax(es)? created for this test', x)), None)
    if l and not re.search('Tax Parts|Tax Labor', txt): add(i, 'what the tax applies to', 'preconditions', l, l.rstrip('.') + ',' + TAXON + '.')
    l = next((x for x in p if re.match(r'Have .*(work order|part sale)', x) and 'invoiced' in x), None)
    if l and i not in ('10005718', '10005758') and not re.search(r'[$]\d|one part|one line|labor|No Charge', txt): add(i, 'what is sold on it', 'preconditions', l, f'{l} {ANYPART}')
    for s in c['steps']:
        if 'pick the customer and its asset' in s: add(i, 'asset', 'steps', 'pick the customer and its asset', 'pick the customer and its asset (make one for this customer first if it has none)')
    l = next((x for x in p if 'Counter Sale customer' in x), None)
    if l and i != '10005550': add(i, 'Counter Sale', 'preconditions', l, f'{re.sub(r" ?[(]on the QA site sv13430 it is listed as .Bowline Energy Services.[)]", "", l)} {COUNTER}')
for i, n in (('10005532', 10), ('10005534', 6), ('10005535', 6), ('10005536', 6), ('10005543', 10), ('10005576', 12), ('10005577', 13), ('10005580', 12), ('10005581', 6), ('10005582', 12), ('10005584', 11)):
    s = C[i]['steps'][n - 1]; add(i, 'list closed after saving', f'step{n}', s, s.rstrip('.') + SEE + '.')
for i, w, adr in (('10005639', 'ST-S6-4 Zorvix Freight', '604'), ('10005651', 'ST-S6-16 Halvorin Haul', '616'), ('10005653', 'ST-S6-18 Pimsoro Lines', '618')): add(i, 'address missing', 'preconditions', f'"{w}".', f'"{w}", with a complete own address (street, Kelowna, British Columbia, a postal code); a customer without one is never suggested.')
add('10005692', 'contact missing', 'preconditions', 'Have two customers created for this test, both with', 'Have two customers created for this test, both with a contact (Change Customer lists only customers that have one) and with')
for i, ns in (('10005899', (1, 3)), ('10005861', (4,))):
    for n in ns: s = C[i]['steps'][n - 1]; add(i, 'open the part sale', f'step{n}', s, s.replace('clear the Status filter if it is not listed; then click', 'clear the Status filter if it is not listed; click the part sale, then its Finance tab, then click'))
s = C['10007830']['steps'][4]; add('10007830', 'open the window', 'step5', s, s.replace("In the customer's Edit Customer window, fill in", 'Open the customer page of "ST-V35-15 Shop" (Customers in the top menu, then click the name), click the edit icon at the top right of the customer card and, in the Edit Customer window, fill in'))
add('10005794', 'page or window', 'expected', 'The page opens.', 'The "Edit Location" window opens.'); add('10005795', 'page or window', 'expected', 'The organization window opens.', "The Organization tab shows the company's address fields."); add('10005795', 'page or window', 'expected', 'The window closes; nothing was changed.', 'Nothing was changed.')
add('10005710', 'how to delete', 'step2', C['10005710']['steps'][1], 'Click the bin icon on the row of "ST-S9-10 Used", if it can be clicked.')
for i in ('10005856', '10005857', '10005863', '10005864'): s = next(x for x in C[i]['pre'] if x.startswith('Sign in as a user')); add(i, 'right missing', 'preconditions', "Sign in as a user whose role has '", "Sign in as a user whose role has 'Customers → View', '")
for i, o, w in (('10007801', 'ST-S9-25', 'ST-S9-45'), ('10007802', 'ST-S9-26', 'ST-S9-46')):   # 10006536 and 10006537 use the same names
    for k in ('preconditions', 'steps', 'expected'): add(i, 'same names in two tests', 'ALL' + k, o, w)
add('10005760', 'earlier day', 'preconditions', 'are outside a date range of today only', 'are outside a date range of today only; to do it all today, type yesterday\'s date in the invoice\'s Invoice Date on the Finance tab before "Create Invoice" and in "Payment Date" of the "New Customer Payment" window')
add('10005894', 'how to make it', 'preconditions', 'that is not issued from any invoice.', 'that is not issued from any invoice (on the customer\'s Invoices tab click "Issue Credit", type an amount, pick "Issue Store Credit", type a Reason and click "Issue Credit").')
s = C['10005557']['steps'][9]; add('10005557', 'list closed after saving', 'step10', s, s.rstrip('.') + SEE + '.')
add('10005586', 'list closed after saving', 'step6', 'Click "Add Address" in the Ship To list.', 'Click the "Ship To" field if its list is closed, then click "Add Address" in the list.')
add('10005888', 'same names in two tests', 'step5', 'Type "brovan" in Name', 'Type "brovander" in Name')
for i, n in (('10007818', 9), ('10007828', 0)):
    for k, s in enumerate(C[i]['steps'], 1):
        if s.startswith('Click the print icon ("Print") on the Finance tab'): add(i, 'open the Finance tab', f'step{k}', s, s.replace('Click the print icon ("Print") on the Finance tab', 'Open the Finance tab and click the print icon ("Print")'))
T = 'Make sure the company has the taxes "GST" at 5% and "HST BC" at 12%. '
for i in ('10005801', '10005803', '10005805', '10005807'): l = next(x for x in C[i]['pre'] if 'saved Ship To address' in x); add(i, 'tax missing', 'preconditions', l, T + l)
if __name__ == '__main__':
    PB = json.load(open(f'{H}/edits-1225/proposed-b.json')); fam = collections.defaultdict(set); P = {}; bad = []
    from concurrent.futures import ThreadPoolExecutor
    ids = [i for i in F if not ONLY or i in ONLY]
    with ThreadPoolExecutor(8) as ex: D = dict(zip(ids, ex.map(E.case, ids)))
    for i in ids:
        d = D[i]; pb = PB.get(i); live = d
        if pb and any(html.unescape(pb[k]) != html.unescape(d[k]) for k in pb): d = {**d, **pb}   # on top of the approved wording of edit_1225b.py
        if d['created_by'] == 2 or d['automation_status'] == 3: continue
        ch = {k: d[k] for k in ('preconditions', 'steps', 'expected') if html.unescape(d[k]) != html.unescape(live[k])}   # the approved wording of edit_1225b.py goes in with it
        for fm, k, a, b in F[i]:
            if k.startswith('ALL'):
                f = k[3:]; t = ch.get(f, d[f])
                if a in t: ch[f] = t.replace(a, b); fam[fm].add(i)
                continue
            f = 'steps' if k.startswith('step') else k; t = ch.get(f, d[f]); n = [v for v in (q(a), a, html.escape(a)) if t.count(v) >= 1]
            if f != 'expected' and len(n) and t.count(n[0]) > 1 and k.startswith('step'):   # the same step twice: change the n-th one only
                li = re.findall(r'<li>.*?</li>', t, re.S); w = int(k[4:]) - 1
                if n[0] in li[w]: li2 = li[w].replace(n[0], q(b)); parts = re.split(r'(<li>.*?</li>)', t, flags=re.S); parts[2 * w + 1] = li2; ch[f] = ''.join(parts); fam[fm].add(i); continue
            if not n: bad.append((i, fm, a[:70])); continue
            ch[f] = t.replace(n[0], q(b), 1); fam[fm].add(i)
        P[i] = {k: ch.get(k, d[k]) for k in ('preconditions', 'steps', 'expected')}
        if A:
            f = f'{H}/edits-1225/{i}-before-c.json'
            if not os.path.exists(f): json.dump({k: d.get(k) for k in ('id', 'title', 'preconditions', 'steps', 'expected', 'version_no')}, open(f, 'w'), indent=1)
            E.c('PATCH', f'/cases/{i}', ch); E.c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = E.case(i); print(i, 'read back', all(html.unescape(z[k]) == html.unescape(v) for k, v in P[i].items()))
    if not A and not ONLY: json.dump(P, open(f'{H}/edits-1225/proposed-c.json', 'w'), indent=1)
    print(len(P), 'tests'); [print(f'{len(v):4} {k}', sorted(v)[:12] if len(v) < 13 or V else '') for k, v in sorted(fam.items(), key=lambda x: -len(x[1]))]; print('NOT FOUND', len(bad), bad[:12])
