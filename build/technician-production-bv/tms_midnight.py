"""27 Dec 2026: C10008161 walked over a real midnight in our own shop (probe/p213_run.mjs, p223_month.mjs), v26.52.3-5a5b6fa. My Timesheets opens on "Today" and keeps the chosen range, so the two rows show only after Date Range -> "This month":
two steps added in the words of C10008085, the step 4 result text moved to the last step unchanged, ending lines. Dry run unless 'write'."""
import sys, re, html, subprocess; sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; B = 'v26.52.3-5a5b6fa'; N = 10008161; S = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
assert B in subprocess.run(['curl', '-s', 'https://sv13755.qa.shopview.com/'], capture_output=True, text=True).stdout, 'the site has another version now'
def once(s, a, b): assert s.count(a) == 1, a; return s.replace(a, b)
m = t.case(10008085); ms = re.findall(r'<li>(.*?)</li>', m['steps'], re.S); i = next(k for k, x in enumerate(ms) if 'This month' in x); me = re.findall(r'<p><strong>Step (\d+):</strong></p>(<ul>.*?</ul>)', m['expected'], re.S)
print('sibling steps:', ms[i-1:i+1], '| results:', [S(x) for n, x in me if int(n) in (i, i+1)])
c = t.case(N); assert c['created_by'] == 4 and c['automation_status'] != 3
steps = once(c['steps'], '</ol>', f'<li>{ms[i-1]}</li><li>{ms[i]}</li></ol>')
e = once(c['expected'], '<p><strong>Step 4:</strong></p>', '<p><strong>Step 4:</strong></p><ul><li>My Timesheets shows again.</li></ul><p><strong>Step 5:</strong></p>' + next(x for n, x in me if int(n) == i) + '<p><strong>Step 6:</strong></p>')
e = once(e, '<p>AUTOMATION: Not available on Build to test Yet - Last checked 12/27/2026</p>', f'<p>Last checked against build {B} (QA site sv13755) on 12/27/2026.</p><p>AUTOMATION: READY</p>')
print('STEPS', S(steps)); print('EXPECTED', S(e))
if W:
    t.update_case(N, {'steps': steps, 'expected': e}); r = t.case(N); print('read back equal:', S(r['steps']) == S(steps) and S(r['expected']) == S(e), 'set-up untouched:', r['preconditions'] == c['preconditions'] and r['title'] == c['title'], 'version', r['version_no'])
    print('run 90', str(t.call('POST', '/runs/90/items/update-version', {'case_ids': [N]}))[:200])
