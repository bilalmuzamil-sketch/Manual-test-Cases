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
# 20 Dec 2026, QA lead: "any tests for which we needed the snapshot before the release to staging, we need to exclude those tests from mudassir's
# handoff too" — the run-62 tests whose "as today" behaviour was confirmed against a Staging BEFORE snapshot (stg/BEFORE-VALUES-STAGING.md §11 B;
# the release-day ones of §10/§11 A are already out as post-release). Listed by run-62 test id.
BEFORE = {'296672', '296675', '296678', '296679', '296686', '296703', '296711', '296717', '296726', '296727', '296729', '296757', '296760', '296789',
          '296846', '296857', '296907', '296914', '396670'}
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
    if r['test'] in BEFORE: why.append('needed a Staging before-release snapshot')
    out.append({'test': r['test'], 'case': r['case'], 'area': r['area'], 'title': r['title'], 'handover': 'no' if why else 'yes', 'reason': '; '.join(why)})
# 20 Dec 2026, QA lead "A" (W14) + "mudassir's test should not include anything which requires before release snapshot or a special bandwidth
# setting": the five tests added to run 62 on 18 Dec (after this list was first built) — the four quick-click tests go in once proved twice headless
# and twice on screen; 10006545 needs a slowed connection to reach its step, so it stays out. Any test that needs a simulated slow connection is out.
LATER = {'10006546': ('yes', ''), '10006547': ('yes', ''), '10006548': ('no', 'depends on click timing: its message appears only in a short gap the app decides (not repeatable)'), '10006549': ('yes', ''),
         '10006545': ('no', 'needs a special connection setting (simulated slow connection)')}
MAP = {r['case_id']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'e2e', 'TMS-MAPPING.csv')))}
for c, (h, why) in LATER.items():
    if not any(o['case'] == c for o in out): out.append({'test': MAP[c]['run_item'], 'case': c, 'area': MAP[c]['section'], 'title': MAP[c]['title'], 'handover': h, 'reason': why})
with open(os.path.join(HERE, '..', 'e2e', 'handover-scope.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
yes = [o for o in out if o['handover'] == 'yes']
print(f"{len(out)} tests: {len(yes)} in the hand-over suite, {len(out) - len(yes)} left out")
from collections import Counter
print(Counter(o['reason'].split(';')[0].split(':')[0] for o in out if o['handover'] == 'no'))
