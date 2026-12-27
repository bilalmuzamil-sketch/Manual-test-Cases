"""27 Dec 2026: the filter tests of question 33 (C10008079, C10008162, C10008163) and the long labor rate list (C10008169, SV-15044) seen as written on v26.52.3-bf6f0e9 (probe/p221_link.mjs, p225_ticks.mjs, p224_rate.mjs).
Only the last lines change. Dry run unless 'write'."""
import sys, re, subprocess; sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; B = 'v26.52.3-bf6f0e9'; IDS = [10008079, 10008162, 10008163, 10008169]
assert B in subprocess.run(['curl', '-s', 'https://sv13755.qa.shopview.com/'], capture_output=True, text=True).stdout, 'the site has another version now'
END = f'<p>Last checked against build {B} (QA site sv13755) on 12/27/2026.</p><p>AUTOMATION: READY</p>'
for n in IDS:
    c = t.case(n); assert c['created_by'] == 4 and c['automation_status'] != 3
    e, k = re.subn(r'(?:<p>Last checked against build [^<]*</p>)?<p>AUTOMATION: (?:HOLD - waiting for the version that has this change[^<]*|Not available on Build to test Yet - Last checked 12/27/2026)</p>\s*$', END, c['expected']); assert k == 1, n
    print(n, 'only the ending differs:', e.startswith(c['expected'][:c['expected'].rindex('<p></p>')]), '->', e[-150:])
    if W:
        t.update_case(n, {'expected': e}); r = t.case(n); print('  read back equal:', r['expected'] == e, '| rest untouched:', all(r[x] == c[x] for x in ('title', 'preconditions', 'steps')), '| version', r['version_no'])
if W: print('run 90', str(t.call('POST', '/runs/90/items/update-version', {'case_ids': IDS}))[:200])
