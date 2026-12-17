"""handover_scope.py — 17 Dec 2026: which Bill To run-62 tests go into the Playwright suite handed to Mudassir, and which are left out.
QA lead 17 Dec 2026 (verbatim): "exclude it from playwrite automated script too while excluding the design and post release and Quick books and
portal related tests and all those tests in which we required help from the developers" ("it" = 296631 / case 10000673, the old paid work order).
Left out: Design (area "Design — how it looks") · post-release (kind "Release-day check" or area "Release day") · QuickBooks (area "QuickBooks sync")
· Customer portal (area "Customer portal") · tests that needed a developer's help (DEV below — found by scanning every run-62 result comment for
developer / Dipesh, 17 Dec 2026; the three AccountingHub tests only quote a developer's explanation of a delay, no help was needed, so they stay in).
The spec files of left-out tests stay in build/bill-to/e2e (Rule 115); the hand-over run simply does not include them.
Reads bill-to-staging-status.csv (make_staging_csv.py). Writes build/bill-to/e2e/handover-scope.csv and prints the counts.
Usage: python3 handover_scope.py"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
DEV = {'10000673': 'old paid work order prepared by a developer (QA site, 11 Dec)', '10006522': 'ShopView-unreachable state needs a developer'}
rows = list(csv.DictReader(open(os.path.join(HERE, 'bill-to-staging-status.csv'))))
out = []
for r in rows:
    why = []
    if r['area'].startswith('Design'): why.append('design')
    if r['kind'] == 'Release-day check' or r['area'] == 'Release day': why.append('post-release')
    if r['area'] == 'QuickBooks sync': why.append('QuickBooks')
    if r['area'] == 'Customer portal': why.append('customer portal')
    if r['case'] in DEV: why.append('developer help: ' + DEV[r['case']])
    out.append({'test': r['test'], 'case': r['case'], 'area': r['area'], 'title': r['title'], 'handover': 'no' if why else 'yes', 'reason': '; '.join(why)})
with open(os.path.join(HERE, '..', 'e2e', 'handover-scope.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
yes = [o for o in out if o['handover'] == 'yes']
print(f"{len(out)} tests: {len(yes)} in the hand-over suite, {len(out) - len(yes)} left out")
from collections import Counter
print(Counter(o['reason'].split(';')[0].split(':')[0] for o in out if o['handover'] == 'no'))
