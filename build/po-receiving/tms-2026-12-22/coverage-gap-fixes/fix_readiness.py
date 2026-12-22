"""22 Dec 2026, after edit_gaps.py: wording that tripped the Rule 141 gate (PR-S3-46 said "today's PO numbers"; it is not a comparison) and
the one earlier draft that failed the gate already (PR-S18-26: both screenshots kept, side-by-side step). Drafts only."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draftlib import Drafts, check
D = Drafts(); LOG = json.load(open('GAP-FIX-LOG.json'))
c = D.get('PR-S3-46'); r = c['expected'][5]['results']
old = 'The PO number at the top has changed to a new number that starts with the letter "A", then the location\'s number as today\'s PO numbers show it (for example A2-3001 at a location whose numbers read S2-…).'
assert r[1] == old
r[1] = 'The PO number at the top has changed to a new number that starts with the letter "A", then the location\'s number as it shows in the location\'s other PO numbers (for example A2-3001 at a location whose numbers read S2-…).'
check(c)
c = D.get('PR-S18-26')
assert c['steps'] == ['Open vendor invoice "PRS18-26-LEGACY-LONG1".', 'In Accounting Hub, open its bill.']
c['preconditions'].insert(4, 'Keep both screenshots of each screen (the "before" ones and the ones you take now) with the test result.')
c['steps'].append('Put the "before" screenshots side by side with the two screens.')
c['expected'].append({'step': 3, 'results': ['Both screens match their "before" screenshots in number, date, line and total.']})
D.mark_update(c); check(c)
LOG.append({'key': 'PR-S18-26', 'tms_id': c['tms_id'], 'op': 'update', 'why': 'failed the Rule 141 gate before this pass (no "both screenshots kept", no side-by-side step); fixed so the readiness check passes', 'source': 'Rule 141; PRD v146 S18-R6 unchanged'})
D.save(); json.dump(LOG, open('GAP-FIX-LOG.json', 'w'), indent=1, ensure_ascii=False); print('ok')
