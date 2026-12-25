#!/usr/bin/env python3
"""edit_1225e.py — 25 Dec 2026: the sentence "One part sold at $100.00 on it is enough" was too short: carried out by hand, the tester does not know that a vendor part must be received, a stock part picked, the line completed, before Create Invoice can be clicked.
Replaced by the route walked by hand on sv13430 (work order S13430-31327 and -31328, part sale P13430-595). Also: tests that invoice a job with a part get the hint "in stock"; one-off addresses whose test gives no Name say that any Name will do.
Usage: python3 edit_1225e.py (dry → edits-1225/proposed-e.json) · --only id,id --apply (after a literal run passed)"""
import concurrent.futures as cf, glob, html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_1225.py').read().split('NL = ')[0]; E = type(sys)('E'); E.__file__ = f'{H}/edit_1225.py'; exec(compile(src, 'e', 'exec'), E.__dict__)
S = ' One part sold at $100.00 on it is enough.'; UNP = ' (To leave the invoice unpaid: click "Create Invoice". '
LINE = 'on the Lines tab click "New Line", type a Title, type 1 in "Estimated Time", tick "Line Approved" and click "Save & Close". Click "Complete" on the line, write a Tech Story and click "Complete All Lines". '
PART = 'click "Add Part", type "filter" in Part Number and pick a part whose Inventory Qty is not 0; type 100 in Sell Price and 1 in Amount and click "Save & Close". Click "Authorize", then "Pick" on the part. '
FIN = {'WO': 'On the Finance tab click "Mark Reviewed" if it shows, then "Create Invoice"', 'PS': 'On the Finance tab click "Create Invoice"'}
PAY = '. In the "New Customer Payment" window that opens pick a Payment Method and click "Make Payment"; do not click its X, because the X deletes the invoice.)'
STOCK = ' (Take a part that is in stock: type "filter" in Part Number and pick one whose Inventory Qty is not 0. A part from a vendor would have to be received first.)'
STOCKP = ' (Take a part that is in stock: type "filter" in Part Number and pick one whose Inventory Qty is not 0. Click "Authorize", then "Pick" on the part, or "Create Invoice" stays grey.)'
LEAVE = '. When the "New Customer Payment" window opens, do not pay and do not click its X, because the X deletes the invoice. Refresh the page in the browser instead (F5). The invoice stays and is not paid.)'
OFF = 'fill it in, untick'; OFFN = 'fill it in (any Name will do, this test gives none), untick'
def new(i, pre):
    """changed precondition lines of one test: list of (old line, new line)"""
    out = []; P = ' '.join(pre)
    for l in pre:
        n = l; kind = 'PS' if re.search(r'^Have (?:a|an|two|three)?.{0,20}part sale', l) else 'WO'; body = PART if kind == 'PS' else LINE
        if S in n:
            if 'not invoiced)' in n.split(S)[0]: n = n.replace(S, ' (One line is enough: click "New Line", type a Title, type 1 in "Estimated Time" and click "Save & Close".)')
            elif UNP in n: n = n.replace(S + UNP, f' (To invoice {"each" if re.match("Have (two|three)", n) else "it"}, not paid: {body}{FIN[kind]}. ').replace('The invoice stays and is not paid.)', 'The invoice stays and is not paid.)')
            else: n = n.replace(S, f' (To invoice {"each" if re.match("Have (two|three)", n) else "it"}: {body}{FIN[kind]}{PAY if re.search(chr(92) + "bpaid", n.split(S)[0]) else LEAVE}')
        elif re.search(r'part sold at|parts? sold at|one part that can be credited', n) and re.search(r'^Have ', n) and re.search(r'invoiced|Complete\b|ready to invoice', n) and 'only a developer' not in P.lower(): h = STOCKP if kind == 'PS' else STOCK; n = n.replace(UNP, h + UNP) if UNP in n else n + h
        if OFF in n and not re.search(r'one-off (?:Ship To|address)[^"]{0,40}"ST-', n.split('(To make')[0]): n = n.replace(OFF, OFFN)
        if n != l: out.append((l, n))
    return out
if __name__ == '__main__':
    C = {c['id']: c for f in glob.glob(f'{H}/../e2e/cases/*.json') for c in json.load(open(f))}; F = {i: new(i, c['pre']) for i, c in C.items()} if not os.path.exists(f'{H}/edits-1225/changes-e.json') else json.load(open(f'{H}/edits-1225/changes-e.json')); F = {i: v for i, v in F.items() if v}
    only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else list(F)
    if '--apply' not in sys.argv: json.dump(F, open(f'{H}/edits-1225/changes-e.json', 'w'), indent=1)
    with cf.ThreadPoolExecutor(8) as ex: D = dict(zip(only, ex.map(E.case, only)))
    P = {}; bad = []
    for i, d in D.items():
        if d['created_by'] == 2 or d['automation_status'] == 3: continue
        t = d['preconditions']
        for a, b in F[i]:
            h = next((v for v in (E.q(a), a, html.escape(a)) if v in t), None)
            if not h: bad.append((i, a[:80])); continue
            t = t.replace(h, E.q(b))
        P[i] = {'preconditions': t, 'steps': d['steps'], 'expected': d['expected']}
        if '--apply' in sys.argv:
            f = f'{H}/edits-1225/{i}-before-e.json'; os.path.exists(f) or json.dump({k: d.get(k) for k in ('id', 'title', 'preconditions', 'steps', 'expected', 'version_no')}, open(f, 'w'), indent=1)
            E.c('PATCH', f'/cases/{i}', {'preconditions': t}); E.c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); print(i, 'read back', html.unescape(E.case(i)['preconditions']) == html.unescape(t))
    if '--apply' not in sys.argv: json.dump(P, open(f'{H}/edits-1225/proposed-e.json', 'w'), indent=1)
    k = lambda s: sum(any(s in b for a, b in F[i]) for i in P); print(len(P), 'tests | how to invoice:', k('(To invoice '), '| in stock:', k('Take a part that is in stock'), '| any Name:', k('any Name will do'), '| one line:', k('One line is enough'), '| NOT FOUND', bad)
