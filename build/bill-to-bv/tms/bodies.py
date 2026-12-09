# Read-only: full body of every case in the survey file (GET /cases/{id}).
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tms_client import TMS
S = json.load(open(sys.argv[1])); t = TMS(); out = {}
for k in S['cases']: out[k] = t.case(int(k))
json.dump(out, open(sys.argv[2], 'w'), indent=1); print('bodies', len(out))
