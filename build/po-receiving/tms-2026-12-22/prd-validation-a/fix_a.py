"""After edit_a.py: Rule 141 wording in PR-S15-S20 (it is not a comparison) and the Rule 134 read of PR-S17-01 (bundled Tax step, no way to the PO)."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(H + '/../coverage-gap-fixes'))
from draftlib import Drafts, check
D = Drafts(); LOG = json.load(open(H + '/A-CASE-LOG.json'))
c = D.get('PR-S15-S20')
i = [k for k, p in enumerate(c['preconditions']) if 'still showing the part as "Awaiting"' in p]; assert len(i) == 1
c['preconditions'][i[0]] = c['preconditions'][i[0]].replace('still showing the part as "Awaiting"', 'showing the part as "Awaiting"')
assert c['expected'][1]['results'] == ['"PR-S15-S20-A" still shows as "Awaiting".']
c['expected'][1]['results'] = ['"PR-S15-S20-A" shows "Awaiting".']
check(c)
c = D.get('PR-S17-01')
assert c['steps'][0] == 'Choose "Receive" on the PO for "PR-S17-1 Vendor".' and c['steps'][3] == 'Click "Tax" and type 6.00.'
old4 = c['expected'][3]['results']
c['steps'] = ['Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").', 'Click "Receive" on the row of the PO for "PR-S17-1 Vendor".'] + \
             c['steps'][1:3] + ['Click "Tax".', 'Type 6.00.'] + c['steps'][4:]
ex = [b['results'] for b in c['expected']]
c['expected'] = [{'step': i + 1, 'results': r} for i, r in enumerate([['The Purchase Orders list opens.']] + ex[:3] + [['A tax box opens.'], old4] + ex[4:])]
check(c)
LOG['PR-S17-01']['ops'].append({'op': 'update', 'why': 'Rule 134 read: a step to open the Purchase Orders list added, and "Click Tax and type 6.00" split in two (Rule 135)'})
D.save(); json.dump(LOG, open(H + '/A-CASE-LOG.json', 'w'), indent=1, ensure_ascii=False); print('ok')
