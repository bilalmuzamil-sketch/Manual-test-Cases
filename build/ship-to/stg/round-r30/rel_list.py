#!/usr/bin/env python3
"""rel_list.py — the six QuickBooks tests of section 20 that compare a NEW document with one kept from before Ship To (second full Staging run, 28 Dec 2026): works out which documents to open. Every number comes from tonight's results and from QuickBooks' own customer list, none is typed here.
Usage: rel_list.py customers ca|us  -> stg/release-day-<c>30/list.json with the customers | rel_list.py jobs ca|us -> read.mjs jobs, one per line | rel_list.py docs ca|us -> list.json with every document's own QuickBooks number (from read.mjs' address)"""
import glob, json, os, re, sys
S = '/home/user/Manual-test-Cases/build/ship-to/stg/'; O = '/tmp/claude-0/qbo/out/'; T0 = float(open('/tmp/claude-0/shipto/r30.start').read()); what, c = sys.argv[1:3]; DIR = f'{S}release-day-{c}30/'; os.makedirs(DIR, exist_ok=True)
CO = {'ca': 'STAGING Canada', 'us': 'QA 2 US'}[c]; CASE = {'ca': {'QB1': '10007840', 'QB2': '10007841', 'QB4': '10007843'}, 'us': {'QB3': '10007842', 'QB5': '10007844', 'QB6': '10007846'}}[c]
DOCS = {'QB1': ['invoice'], 'QB2': ['credit'], 'QB4': ['credit', 'cheque'], 'QB3': ['invoice', 'credit'], 'QB5': ['invoice'], 'QB6': ['credit', 'check']}; TYPE = {'invoice': 'Invoice', 'credit': 'Credit Memo', 'cheque': 'Cheque', 'check': 'Check'}
def doc(q):
    fs = [f for f in glob.glob(f'/tmp/claude-0/out/st-grel30{CASE[q]}*/*/result.json') if os.path.getmtime(f) > T0]; assert fs, f'{CASE[q]} not run tonight'; j = json.load(open(max(fs, key=os.path.getmtime))); assert not j.get('stopped'), j['stopped']; return next(iter(j['jobs'].values()))['number']
cust = [x for x in json.load(open(S + 'qb-before-list.json')) if x['company'] == CO and x['type'] == 'Customer' and x['key'][:3] in CASE]
if what == 'customers': json.dump(cust, open(DIR + 'list.json', 'w'), indent=1); print(len(cust), 'customers', {q: doc(q) for q in CASE}); sys.exit()
A = json.load(open(DIR + 'qb-before.json')); L = []
for q in CASE:
    n = doc(q); rows = [r for r in A[f'{q}-customer']['rows'] if n in r]; cm = {m.group(1) for r in rows if (m := re.search(r'(CM\w*-\d+)\(' + re.escape(n) + r'\)', r))}
    num = None
    for d in DOCS[q]:
        num = n if d == 'invoice' else cm.pop() if len(cm) == 1 and d == 'credit' else num; assert num, (q, d, rows)  # the credit must be in the customer's own list
        if d == 'credit' and num == n and len(DOCS[q]): raise SystemExit(f'{q}: no credit of {n} in the customer list: {rows}')
        if what == 'jobs': print(f'{q}r30|{num}|{TYPE[d]}|ST-QB-{q[2]} Customer')
        else:
            j = json.load(open(f"{O}{q}r30-{TYPE[d].replace(' ', '')}.json")); assert 'ERR' not in j and os.path.getmtime(f"{O}{q}r30-{TYPE[d].replace(' ', '')}.json") > T0, (q, d, j.get('ERR')); m = re.search(r'txnId=(\d+)', j['url']); assert m and j['company'] == CO, (q, d, j['url'], j.get('company')); L.append({'key': f'{q}-{d}', 'company': CO, 'type': TYPE[d], 'name': f'ST-QB-{q[2]} Customer', 'id': m.group(1)})
if what == 'docs': json.dump(L + cust, open(DIR + 'list.json', 'w'), indent=1); print(len(L), 'documents', [(x['key'], x['id']) for x in L])
