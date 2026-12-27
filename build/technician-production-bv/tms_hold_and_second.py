"""27 Dec 2026, QA lead: "Yes to all three". C10008079 on hold until Chris Ward's filter change is on the QA site (ending only); C10006320 marked as checked by our tool with the result, "double chevron" in step 5, and its start texts no longer ask the tester to find a way to measure. Dry run unless 'write'."""
import sys, re, html, subprocess; sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; B = 'v26.52.3-5a5b6fa'; S = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
assert B in subprocess.run(['curl', '-s', 'https://sv13755.qa.shopview.com/'], capture_output=True, text=True).stdout, 'the site has another version now'
def once(s, a, b): assert s.count(a) == 1, a; return s.replace(a, b)
a, b = t.case(10008079), t.case(10006320)
for c in (a, b): assert c['created_by'] == 4 and c['automation_status'] != 3
pre = b['preconditions']; i = pre.index('<p><strong>RUN THIS TEST AT THE END.'); j = pre.index('</p>', i) + 4; pre = pre[:i] + pre[j:]; pre = once(pre, '<ul><li>Sign in as', '<ul><li>Automated check only, not for a manual tester: one second is too short to judge by eye or with a stopwatch.</li><li>Sign in as')
k = pre.index('<p><strong>What is needed for this test</strong></p>'); assert pre[k:].count('<ul>') == 1 and pre.rstrip().endswith('</ul>'); pre = pre[:k].rstrip()
P = {10008079: {'expected': once(a['expected'], '<p>AUTOMATION: READY</p>', '<p>AUTOMATION: HOLD - waiting for the version that has this change on the QA site (Chris Ward, 27 Dec 2026)</p>')},
     10006320: {'preconditions': pre, 'steps': once(b['steps'], 'Click the chevron in the column header row.', 'Click the double chevron in the column header row.'),
                'expected': once(b['expected'], '<p>AUTOMATION: HOLD - run at the end; needs a way to measure one second exactly. Can run when the person running it has agreed with ' + b['expected'].split('has agreed with ')[1].split(' ')[0] + ' how to measure it</p>',
                                 f'<p>Last checked against build {B} (QA site sv13755) on 12/27/2026.</p><p>AUTOMATION: HOLD - not manually testable (developer/automated check only); measured with a script on 12/27/2026, five times: all 22 technicians open within 0.1 second</p>')}}
for n, p in P.items():
    if not W: print(n, *[f'\n  {f}: ' + (S(v) if f != 'expected' else S(v)[-330:]) for f, v in p.items()]); continue
    o = t.case(n); t.update_case(n, p); r = t.case(n); print(n, 'read back equal:', all(S(r[f]) == S(v) for f, v in p.items()), 'rest untouched:', all(r[f] == o[f] for f in ('title', 'preconditions', 'steps', 'expected') if f not in p), 'version', r['version_no'])
if W: print('run 90', str(t.call('POST', '/runs/90/items/update-version', {'case_ids': list(P)}))[:200])
