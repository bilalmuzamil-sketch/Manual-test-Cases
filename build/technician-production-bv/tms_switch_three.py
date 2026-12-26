"""26 Dec 2026, QA lead's yes: C10006205 and C10006198 on hold for Chris Ward's answers (questions 27 and 31); C10006351 gets a set-up in the main QA shop.
The technician's name comes from a private file (this repo is public). dry run unless 'write'."""
import sys, re, html; sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; NAME = open(sys.argv[1]).read().strip(); q = lambda s: '&#34;' + s + '&#34;'; assert NAME
OLD = '<p>AUTOMATION: READY</p>'; new = {}
for i, why in {10006205: "question 27 is with Chris Ward: will every shop have the report on release day? Can run when he has answered it",
               10006198: "question 31 is with Chris Ward: the report has to be switched on for the second test shop. Can run when it is switched on there"}.items():
    e = t.case(i)['expected']; assert e.count(OLD) == 1; new[i] = {'expected': e.replace(OLD, f'<p>AUTOMATION: HOLD - {why}</p>')}
pre = ["Sign in as a user whose role has &#039;Page Access → Reports&#039;.",
 f"Work at the location {q('South Dallas Service Center')}: click the name at the top right → the button under {q('Change Location:')} → South Dallas Service Center.",
 "Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.",
 f"No data has to be made. From September 15 to 19, 2025, the technician {NAME} has finished lines with four-digit work order numbers (S2-9910 to S2-9948) and with five-digit ones (S2-10031 to S2-10081)."]
st = [("Click Reports in the top menu.", "The Reports menu opens."), ("Click Technician Production in the Performance group.", "The &#34;Technician Production&#34; report opens on the Completed tab."),
 ("Click the Date chip.", "The Date panel opens."), ("With the arrows beside the month and the year, show September 2025 in the calendar.", "The calendar shows September 2025."),
 ("Click September 15, 2025.", "The start date is set."), ("Click September 19, 2025.", "The panel reads &#34;Range: 5 days&#34;."), ("Click &#34;Apply&#34;.", "The Date chip reads &#34;Date: Sep 15 – 19, 2025&#34;."),
 (f"Click the chevron on the {NAME} row.", f"{NAME}&#039;s lines show."),
 ("Click the Work Order column header.", "The lines with a four-digit number (for example S2-9910) are above the lines with a five-digit one (for example S2-10031).")]
new[10006351] = {'preconditions': '<ul>' + ''.join(f'<li>{x}</li>' for x in pre) + '</ul>', 'steps': '<ol>' + ''.join(f'<li>{a}</li>' for a, _ in st) + '</ol>',
 'expected': ''.join(f'<p><strong>Step {n}:</strong></p><ul><li>{b}</li></ul>' for n, (_, b) in enumerate(st, 1)) + '<p></p><p>Last checked against build v26.52.3-c7d8395 (QA site sv13755) on 12/26/2026.</p>' + OLD}
S = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
for i, p in new.items():
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3
    if not W: print(i, {f: S(v)[-420:].replace(NAME, '<name>') for f, v in p.items()}); continue
    t.update_case(i, p); b = t.case(i); print(i, 'written, read back equal:', all(S(b[f]) == S(p[f]) for f in p), 'version', b['version_no'])
