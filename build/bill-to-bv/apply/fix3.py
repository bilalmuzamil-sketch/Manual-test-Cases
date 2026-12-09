# Three small guarded fixes after the final read (9 Dec 2026): 10000716 step label "Submit Deposit" -> "Record Deposit" (the build's Create Deposit
# window button, probe q21); 10000827/10000828 checked line -> Partly (the "Convert to Billable" item shows only on a No Charge work order; not seen).
import json, sys, os, html, re, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms')); from tms_client import TMS
t = TMS(); F = json.load(open('apply/final-ours.json')); log = open('apply/write-log-fix3.jsonl', 'a')
STAMP = 'Last checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026.'
PART = 'Partly checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026; not yet seen on that build: the &#34;Convert to Billable&#34; menu item (it shows only on a No Charge work order).'
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
plan = {'10000716': {'steps': F['10000716']['steps'].replace('Click &#34;Submit Deposit&#34;.', 'Click &#34;Record Deposit&#34;.')}}
for k in ('10000827', '10000828'): plan[k] = {'expected': F[k]['expected'].replace(STAMP, PART)}
done = []
for k, f in plan.items():
    old = F[k][list(f)[0]]; assert f[list(f)[0]] != old, k
    c = t.case(int(k)); assert c['version_no'] == F[k]['version_no'] and c['created_by'] != 2, k
    code, d = t.update_case(int(k), f); g = t.case(int(k)); ok = all(norm(g[x]) == norm(f[x]) for x in f)
    rec = dict(case=k, op='update', http=code, version=g['version_no'], readback='OK' if ok else 'DIFF', at=time.strftime('%H:%M:%S', time.gmtime())); log.write(json.dumps(rec) + '\n'); print(rec); done.append(int(k))
code, d = t.call('POST', '/runs/62/items/update-version', {'case_ids': done}); print('run62', code, d)
