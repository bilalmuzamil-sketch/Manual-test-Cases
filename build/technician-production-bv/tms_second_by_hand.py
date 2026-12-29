"""29 Dec 2026, QA lead on C10006320: "you must unblock yourself and find a way". First set-up line and the ending change; the steps and what each step must show stay as they are. Dry run unless 'write'."""
import sys, re, html, subprocess; sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; B = 'v26.52.5-1bc8dfc'; S = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
assert B in subprocess.run(['curl', '-s', 'https://sv13755.qa.shopview.com/'], capture_output=True, text=True).stdout, 'the site has another version now'
c = t.case(10006320); assert c['created_by'] == 4 and c['automation_status'] != 3
def once(s, a, b): assert s.count(a) == 1, a; return s.replace(a, b)
pre = once(c['preconditions'], 'Automated check only, not for a manual tester: one second is too short to judge by eye or with a stopwatch.',
           'Have a phone ready to film step 5: the screen and your mouse hand together, with sound. Play the film at quarter speed. 1 second in real time then takes 4 seconds in the film.')
e = c['expected']; i = e.index('<p>Last checked against build'); new = e[:i] + f'<p>Last checked against build {B} (QA site sv13755) on 12/29/2026.</p><p>AUTOMATION: READY</p>'
p = {'preconditions': pre, 'expected': new}; print(S(e[i:])); print('now:', S(new)[-330:])
if W:
    t.update_case(10006320, p); r = t.case(10006320); print('read back equal', all(S(r[f]) == S(v) for f, v in p.items()), 'rest untouched', all(r[f] == c[f] for f in ('title', 'steps')), r['version_no'])
    print(t.call('POST', '/runs/90/items/update-version', {'case_ids': [10006320]}))
