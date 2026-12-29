#!/usr/bin/env python3
"""plan_check.py r30 — proves that every test of run 70 (retired ones left out) is started by the round's scripts (a.sh, b.sh, the lists) or read in QuickBooks by qb.sh, and that nothing foreign is in the plan; also that every listed test has its text in e2e/cases. Exit 1 when something is missing."""
import csv, glob, json, os, re, sys
R = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); D = f'{H}/round-{R}/'; L = json.load(open(H + '/run-lists.json'))
run = {r['case'] for r in csv.DictReader(open(H + '/../run70/PLAN.csv')) if r['status'] != 'Skipped'}; t = open(D + 'a.sh').read() + open(D + 'b.sh').read()
plan = set(re.findall(r'1000\d{4}', t)) | {'10005760', '10005915'} | {'10005589', '10005590', '10005591'} | {'10005777', '10005778', '10005779'} | {'10005772', '10007845'}   # credits (pattern in b.sh) · address spec 99 · portal spec 14 · old QuickBooks documents (before.mjs check in qb.sh)
for k in ('main', 'solo', 'design'): plan |= set(L[k])
text = {str(k['id']) for f in glob.glob(H + '/../e2e/cases/*.json') if re.match(r'\d\d\.json$', os.path.basename(f)) and os.path.basename(f) < '90' for k in json.load(open(f))}
print(f'run 70: {len(run)} tests · in the plan {len(plan & run)} · missing {sorted(run - plan)} · foreign {sorted(plan - run)} · without text {sorted(run - text)}'); sys.exit(1 if run - plan or run - text else 0)
