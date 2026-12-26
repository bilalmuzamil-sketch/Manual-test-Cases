"""26 Dec 2026: the seven new tests that run on the QA site, walked on v26.52.3-c7d8395: ending lines, one button label (C10008153), one set-up line made complete (C10008152). Dry run unless 'write'."""
import sys, re, html; sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; OLD = '<p>AUTOMATION: Not available on Build to test Yet - Last checked 12/26/2026</p>'; END = '<p>Last checked against build v26.52.3-c7d8395 (QA site sv13755) on 12/26/2026.</p><p>AUTOMATION: READY</p>'
S = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip(); q = lambda s: '&#34;' + s + '&#34;'
def once(s, a, b): assert s.count(a) == 1, a; return s.replace(a, b)
for i in (10008146, 10008147, 10008148, 10008151, 10008152, 10008153, 10008154):
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3; p = {'expected': once(c['expected'], OLD, END)}
    if i == 10008153: p['steps'] = once(c['steps'], 'Save &amp; close', 'Save &amp; Close')
    if i == 10008152:
        m = re.findall(r'<li>In Settings → Staff, put your own administrator record.*?</li>', c['preconditions'], re.S); assert len(m) == 1
        p['preconditions'] = c['preconditions'].replace(m[0], f'<li>In Settings → Staff, on your own row, click {q("0 Department")}, pick that department in Select Department, click {q("Enroll")} and close the window.</li>'
          f'<li>On the same row click the pencil icon, choose {q("TP-S11-27 Location")} in Location, turn Time Clock on and click {q("Save &amp; Close")}. ShopView then signs you out: sign in again as the same administrator. My Timesheets is now in your profile menu.</li>')
    if not W: print(i, {f: S(v)[-600 if f != 'expected' else -150:] for f, v in p.items()}); continue
    t.update_case(i, p); b = t.case(i); print(i, 'written, read back equal:', all(S(b[f]) == S(p[f]) for f in p), 'version', b['version_no'])
if W: print('run 90 versions', str(t.call('POST', '/runs/90/items/update-version', {'case_ids': [10008146, 10008147, 10008148, 10008151, 10008152, 10008153, 10008154]}))[:200])
