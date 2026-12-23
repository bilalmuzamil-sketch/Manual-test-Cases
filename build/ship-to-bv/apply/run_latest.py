# Move the named tests in a run to their newest version. Usage: run_latest.py <run id> <plan dir>...
import json, sys, os; ds = [os.path.abspath(d) for d in sys.argv[2:]]; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); r = int(sys.argv[1]); its = t.get_all(f'/runs/{r}/items'); want = {int(k) for d in ds for k in json.load(open(d + '/plan.json'))}; ids = sorted(want & {i['case_id'] for i in its}); print('in run', len(ids), 'of', len(want), 'not in run', sorted(want - set(ids)))
if ids: print('run', r, json.dumps(t.call('POST', f'/runs/{r}/items/update-version', {'case_ids': ids}))[:200])
