# The main site moved to v26.50.4-8e20e02 at 05:49 UTC on 23 Dec 2026, during the walks: 23 early walks were on v26.50.3-2d2209a, the rest on the new build. The 23 were walked again on the new build
# (evidence: private folder shipto-rewalk), so the "checked" line of every test checked on 23 Dec now names the new build. C10007848 also gets the marker "Not available": the "Show all" link is not there (walk w116).
# Usage: plan_build2.py <plan dir> [only <case>]. Nothing but the checked line (and that one marker) changes.
import json, sys, re, os; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); D = os.path.abspath(sys.argv[1]); only = sys.argv[3:] ; S = os.path.abspath(os.environ['BODIES']); os.chdir('../../bill-to-bv'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor
OLD, NEW = 'v26.50.3-2d2209a (QA site sv13430)', 'v26.50.4-8e20e02 (QA site sv13430)'
ids = only or [k for k, v in json.load(open(S)).items() if OLD in v['expected']]; P, I, B = {}, {}, {}
for i, c in zip(ids, ThreadPoolExecutor(8).map(lambda i: TMS().case(int(i)), ids)):
    e = c['expected']; assert e.count(OLD) == 1, (i, e.count(OLD)); x = e.replace(OLD, NEW)
    if i == '10007848': x, n = re.subn(r'<p>Last checked against build [^<]*</p>\s*<p>AUTOMATION: READY</p>\s*$', f'<p>Partly checked against build {NEW} on 12/23/2026; not seen on that build: the "Show all" link (all documents were listed).</p><p>AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026</p>'.replace('"', '&#34;'), x); assert n == 1
    P[i] = {'preconditions': c['preconditions'], 'steps': c['steps'], 'expected': x}; I[i] = {'base_version': c['version_no'], 'updated_by': c['updated_by']}; B[i] = c
os.makedirs(D, exist_ok=True); [json.dump(o, open(f'{D}/{n}.json', 'w')) for o, n in ((P, 'plan'), (I, 'plan-info'), (B, 'before'))]; print(len(P))
