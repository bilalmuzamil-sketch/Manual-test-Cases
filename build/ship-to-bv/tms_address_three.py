"""27 Dec 2026, QA lead: "Yes to all three". C10005589, C10005590, C10005591 seen on staging v26.52.3-752692a exactly as written (probe/sB2_google.mjs): only the ending lines. Dry run unless 'write'."""
import sys, re, html, subprocess; sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; IDS = [10005589, 10005590, 10005591]; B = 'v26.52.3-752692a'
OLD = '<p>Last checked against build v26.50.4-8e20e02 (QA site sv13430) on 12/23/2026.</p><p>AUTOMATION: HOLD - Google address suggestions do not open on the QA site sv13430; released when Ship To is on Staging, where they work</p>'
END = f'<p>Last checked against build {B} (staging) on 12/27/2026.</p><p>AUTOMATION: READY</p>'
assert B in subprocess.run(['curl', '-s', 'https://app.staging.shopview.com/'], capture_output=True, text=True).stdout, 'staging has another version now'
S = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
for i in IDS:
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3 and c['expected'].count(OLD) == 1, i; e = c['expected'].replace(OLD, END)
    if not W: print(i, S(e)[-130:]); continue
    t.update_case(i, {'expected': e}); b = t.case(i); print(i, 'read back equal:', S(b['expected']) == S(e), all(b[f] == c[f] for f in ('title', 'preconditions', 'steps')), 'version', b['version_no'])
if W: print('run 70', str(t.call('POST', '/runs/70/items/update-version', {'case_ids': IDS}))[:200])
