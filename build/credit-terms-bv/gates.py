# Runs this lane's two readiness gates (check_tester_runnable.scan_case, check_runnable_cases.audit) on TMS case bodies.
import json, sys, os, collections
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
import check_tester_runnable as T, check_runnable_cases as R
B = json.load(open(sys.argv[1])); only = set(sys.argv[2].split(',')) if len(sys.argv) > 2 and sys.argv[2] else None
def tr(c): return {'id': c['id'], 'title': c['title'], 'custom_preconds': c['preconditions'], 'custom_steps': c['steps'], 'custom_steps_separated': c['steps_separated'], 'custom_expected': c['expected'], 'created_by': c['created_by']}
bad = collections.Counter(); out = {}
for k, c in B.items():
    if only and k not in only: continue
    t = T.scan_case(tr(c)); a = R.audit(tr(c))
    if any(t) or a: out[k] = {'tester_runnable': t, 'runnable': a}; bad[k] += 1
print('cases', len(only or B), '| with issues', len(out))
for k, v in list(out.items())[:400]: print(k, json.dumps(v)[:300])
