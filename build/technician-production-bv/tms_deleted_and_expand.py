"""27 Dec 2026: C10008155, C10008156, C10008157, C10008159 walked on v26.52.3-5a5b6fa (QA site): only the ending lines. Dry run unless 'write'. C10008161 with arg 161 when its midnight has passed."""
import sys, re, html, subprocess; sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; IDS = [10008161] if '161' in sys.argv else [10008155, 10008156, 10008157, 10008159]; B = 'v26.52.3-5a5b6fa'
OLD = '<p>AUTOMATION: Not available on Build to test Yet - Last checked 12/27/2026</p>'; END = f'<p>Last checked against build {B} (QA site sv13755) on 12/27/2026.</p><p>AUTOMATION: READY</p>'
assert B in subprocess.run(['curl', '-s', 'https://sv13755.qa.shopview.com/'], capture_output=True, text=True).stdout, 'the site has another version now'
S = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
for i in IDS:
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3 and c['expected'].count(OLD) == 1; e = c['expected'].replace(OLD, END)
    if not W: print(i, S(e)[-170:]); continue
    t.update_case(i, {'expected': e}); b = t.case(i); print(i, 'read back equal:', S(b['expected']) == S(e), all(b[f] == c[f] for f in ('title', 'preconditions', 'steps')), 'version', b['version_no'])
if W: print('run 90', str(t.call('POST', '/runs/90/items/update-version', {'case_ids': IDS}))[:200])
