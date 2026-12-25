#!/usr/bin/env python3
"""edit_1225d.py — 25 Dec 2026: the QA lead misread the sentence of edit_1225c.py about an unpaid invoice (he read "closing that window with its X" as the instruction). Same fact, said so that it cannot be misread, in the 9 tests that carry it.
Usage: python3 edit_1225d.py  (dry: writes edits-1225/proposed-d.json)   ·   python3 edit_1225d.py --only id,id --apply   (only after a literal run passed, Rule 173)"""
import concurrent.futures as cf, html, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_1225.py').read().split('NL = ')[0]; E = type(sys)('E'); E.__file__ = f'{H}/edit_1225.py'; exec(compile(src, 'e', 'exec'), E.__dict__)
OLD = '(To leave an invoice unpaid: when the "New Customer Payment" window opens after "Create Invoice", reload the page; closing that window with its X removes the invoice.)'
NEW = '(To leave the invoice unpaid: click "Create Invoice". When the "New Customer Payment" window opens, do not pay and do not click its X, because the X deletes the invoice. Refresh the page in the browser instead (F5). The invoice stays and is not paid.)'
IDS = '10005625 10005630 10005699 10005737 10005741 10005747 10007806 10007819 10007904'.split(); only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else IDS
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(6) as ex: D = dict(zip(only, ex.map(E.case, only)))
    P = {}
    for i, d in D.items():
        assert d['created_by'] != 2 and d['automation_status'] != 3; t = d['preconditions']; a = next((v for v in (E.q(OLD), OLD, html.escape(OLD)) if v in t), None); assert a, i; P[i] = {**{k: d[k] for k in ('steps', 'expected')}, 'preconditions': t.replace(a, E.q(NEW))}
        if '--apply' in sys.argv:
            f = f'{H}/edits-1225/{i}-before-d.json'; os.path.exists(f) or json.dump({k: d.get(k) for k in ('id', 'title', 'preconditions', 'steps', 'expected', 'version_no')}, open(f, 'w'), indent=1)
            E.c('PATCH', f'/cases/{i}', {'preconditions': P[i]['preconditions']}); E.c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); print(i, 'read back', html.unescape(E.case(i)['preconditions']) == html.unescape(P[i]['preconditions']))
    if '--apply' not in sys.argv: json.dump(P, open(f'{H}/edits-1225/proposed-d.json', 'w'), indent=1)
    print(len(P), 'tests')
