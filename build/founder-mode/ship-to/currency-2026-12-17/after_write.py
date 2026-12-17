"""Ship To, 17 Dec 2026, after apply_v28.py: add the new case to run 70 (union only, Rule 34), repoint run 70's entries for the
8 rewritten cases to the new version ONLY where the entry has no result (Rule 142), and re-stamp folder 10000170's currency note (Rule 140).
Reads the before snapshot to decide which entries have results. Dry run by default; APPLY=1 writes."""
import json, os, sys
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.environ.get('APPLY') == '1'
res = json.load(open(os.path.join(HERE, 'apply-result-2026-12-17.json')))
NEW = res['new']['id']; IDS = [int(k) for k in res['cases']]
if os.path.exists(os.path.join(HERE, 'apply-pictures-result-2026-12-17.json')):
    IDS += [int(k) for k in json.load(open(os.path.join(HERE, 'apply-pictures-result-2026-12-17.json')))]
t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-17.jsonl'))
items = t.get_all('/runs/70/items')
byc = {it.get('case_id'): it for it in items}
print('run 70 entries', len(items), '| new case already in run:', NEW in byc)
def has_result(it):  # TMS run item: current_status 3 = Untested, latest_result None = no result recorded
    return it.get('latest_result') is not None or it.get('current_status') != 3
repoint, keep = [], []
for cid in IDS:
    it = byc.get(cid)
    if it is None: print('NOT IN RUN 70', cid); continue
    (keep if has_result(it) else repoint).append(cid)
print('repoint (no result):', repoint, '| keep pinned (has a result):', keep)
print('sample entry keys:', sorted(byc[IDS[0]].keys()) if IDS[0] in byc else None)
if not APPLY: sys.exit('dry run: nothing written')
out = {}
if NEW not in byc:
    c, d = t.call('POST', '/runs/70/items', {'selection': {'mode': 'ids', 'case_ids': [NEW]}}); t.log('run_add', 70, c, str(NEW)); out['add'] = c
if repoint:
    c, d = t.call('POST', '/runs/70/items/update-version', {'case_ids': repoint}); t.log('run_update_version', 70, c, str(repoint)); out['repoint'] = c
note = ("Test cases are current as of 12/17/2026. Before you start testing, check whether the PRD, design or any other source has "
        "changed since then; if it has, update the test cases first.")
c, _ = t.call('PATCH', '/sections/10000170', {'description': note}); t.log('update_section_description', 10000170, c); out['note'] = c
items2 = t.get_all('/runs/70/items'); byc2 = {it.get('case_id'): it for it in items2}
out['run70_after'] = len(items2); out['new_in_run'] = NEW in byc2
out['missing_after'] = sorted(set(byc) - set(byc2))
c, s = t.call('GET', '/sections/10000170'); out['note_read_back'] = (s.get('data', s) or {}).get('description')
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, 'after-write-2026-12-17.json'), 'w'), indent=1)
