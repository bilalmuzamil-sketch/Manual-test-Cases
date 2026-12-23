# QA lead's yes by number (23 Dec 2026): in Vladimir's C293-C299 correct two lines, nothing else.
#  - "A list of customers is displayed" (steps 2 and 4)  -> "The customer's page is displayed"
#  - the "Creation/change was successful" line (step 2)  -> removed: no message appears (walks w175, product code)
# Usage (from build/bill-to-bv): plan_c293.py <out dir> [write]
import sys, json, os, copy, re; sys.path.insert(0, 'tms'); from tms_client import TMS
D = sys.argv[1]; os.makedirs(D, exist_ok=True); t = TMS(); out = []
OLD = 'A list of customers is displayed'; NEW = 'The customer&#39;s page is displayed'
MSG = re.compile(r'<li>A &#34;Creation/change was successful&#34; notification appears on the screen</li>\n?')
for i in range(293, 300):
    c = t.case(i); assert c['created_by'] == 2 and c['version_no'] == 2, i
    s = copy.deepcopy(c['steps_separated']); assert len(MSG.findall(s[1]['expected'])) == 1 and s[1]['expected'].count(OLD) == 1 and s[3]['expected'].count(OLD) == 1, i
    s[1]['expected'] = MSG.sub('', s[1]['expected']).replace(OLD, NEW); s[3]['expected'] = s[3]['expected'].replace(OLD, NEW)
    json.dump(c, open(f'{D}/before-{i}.json', 'w')); r = {'case': i}
    if len(sys.argv) > 2:
        code, d = t.update_case(i, {'steps_separated': s}); g = t.case(i)
        ig = {'steps_separated', 'version_no', 'updated_at', 'updated_by'}; r.update(http=code, version=g['version_no'], other_fields_changed=[k for k in c if k not in ig and c[k] != g[k]], steps_as_planned=[(a['content'], a['expected']) for a in g['steps_separated']] == [(a['content'], a['expected']) for a in s])
        if not r['steps_as_planned']: r['live'] = [g['steps_separated'][k]['expected'] for k in (1, 3)]
    else: r['new'] = [s[1]['expected'], s[3]['expected']]
    print(json.dumps(r)); out.append(r)
if len(sys.argv) > 2: open('../ship-to-bv/apply/write-log-c293-2026-12-23.jsonl', 'w').writelines(json.dumps(r) + '\n' for r in out)
