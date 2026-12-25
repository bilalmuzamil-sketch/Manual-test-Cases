# Second round (approved 25 Dec 2026): the 25 tests of NEEDS-DECISION-2026-12-25.md, the 7 staging tests. Dry run: reads live, writes plan2.json, prints old/new lines.
import sys, json, os, re, html; sys.path.insert(0, '../../bill-to-bv/tms'); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor as P; from tms_client import TMS; import rules as R
S = '/tmp/claude-0/s/251706331645/scratchpad/techprod/'; t = TMS(); Q = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;')
DEL = {6211, 6212, 6282, 6283, 6345, 6363, 6379, 6458}; NEG = {6260, 6440, 8061}
HOLD = {6217: 'a labor discount larger than the labor price brings the work order\'s labor to $0.00, never below, so no line can bill -$45.00. Can run when the Product Owner says how a line comes to negative labor',
 6255: 'the only fee on a whole work order\'s labor is a percentage, so with $0.00 labor it is always $0.00. Can run when a fixed-amount labor fee can be put on a work order',
 6269: 'a technician who has clocked time cannot be deleted (Delete is grey). Can run when the developers put a deleted technician with clocked time on the test site',
 6303: 'a line cannot be given another location\'s labor rate on any screen. Can run when the developers put such a line on the test site',
 6326: 'a work order cannot be saved without a customer. Can run when the developers put a work order without a customer on the test site',
 8098: 'no screen can make a labor rate for the whole organization. Can run when the developers put two such rates on the test site'}
STG = 'v26.52.3-1bd91f7 (staging, before this feature arrived there)'
def li(s): return '<li>' + Q(s) + '</li>'
def sub(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
def org(tag, num, shop):
    return [f'Make a second organization (shop): signed in as Admin, open the address of the test site with /register at its end. Fill Administrator Email (an address whose inbox you can open and that no ShopView user has yet), Administrator First Name, Administrator Last Name, Company Name "{tag} Organization" and Work Order Start Number {num}, then click Register.',
     'Open the email that says you have been invited to join that organization, click Accept Invitation, type a password in Password and in Repeat Password, and click Login. You are now signed in as the administrator of the new organization, on its Locations page.',
     f'Make its first location: click New Location, fill Name "{tag} Location", Shop Id "{shop}", Address 1, City, Country, then State/Province, ZIP/Postal Code, Timezone and Telephone, and click Save & Close.']
def signin(p, new): x = re.sub(r'<li>Sign in as a user whose role.*?</li>', li(new), p, count=1); assert x != p; return x
def after2(p, lines): m = [m.end() for m in re.finditer('</li>', p)][1]; return p[:m] + ''.join(map(li, lines)) + p[m:]
def stage(n, x, what): x2 = re.sub(r'<p>AUTOMATION:[^<]*</p>', f'<p>Last checked against build {what} on {R.DAY}.</p><p>AUTOMATION: READY</p>', x); assert x2 != x; return x2
def build(n, c):
    p, s, x = c['preconditions'], c['steps'], c['expected']
    if n in HOLD: return p, s, re.sub(r'<p>AUTOMATION:[^<]*</p>', f'<p>Last checked against build {R.BUILD} (QA site sv13755) on {R.DAY}.</p><p>AUTOMATION: HOLD - {Q(HOLD[n])}</p>', x)
    if n in DEL:
        p, k = re.subn(r'<li>(TP-[\w-]+ (?:Dan|Dee)) clocked into (&#34;[^&]+&#34;) for exactly .*?</li>', r'<li>Only \1 is assigned to \2, and nobody clocks into it.</li>', p); assert k == (2 if n == 6211 else 1), (n, k)
        if n == 6211: x = sub(x, 'Clocked Hrs 3.00', 'Clocked Hrs 0.00'); p = after2(p, ['Use a location where no other deleted technician has a line completed this month (a location made for this test, if yours has one).'])
        if n == 6283: p = after2(p, ['Use a location where no deleted technician has a line completed last year (a location made for this test, if yours has one).'])
        if n == 6379: p = after2(p, ['Use a location where no other line without a technician and no line of another deleted technician was completed this month (a location made for this test, if yours has one).'])
    if n in NEG: p = sub(p, 'no labor, and one part credited back (quantity -1 at $17.61), so the work order&#039;s parts net -$17.61', 'no labor, and one $100.00 part with a $117.61 discount on it (the part&#039;s three-dot menu → Add Part Fee / Discount), so the work order&#039;s parts net -$17.61')
    if n == 6242: p = sub(p, '(Estimated time 2.00 hours, labor $200.00)', '(Estimated time 2.00 hours)')
    if n in (6242, 6243): p = sub(p, 'marked Complete today, and invoiced today.', 'marked Complete today, and closed today (Close Work Order).')
    if n == 6251: p = re.sub(r'<li>TP-S4-8 Ana clocked into .*?</li>', li('TP-S4-8 Ana clocked in at TP-S4-8 Location-A and out while switched to TP-S4-8 Location-B: signed in as TP-S4-8 Ana at TP-S4-8 Location-A, click Clock In on "TP-S4-8 Line 1"; click the name at the top right → the button under "Change Location:" → TP-S4-8 Location-B; click the name at the top right → Clock Out & Logout → Clock Out.') + li('Then, back at TP-S4-8 Location-A, that clock record is set to exactly 2.00 hours today (Reports → Timesheet Activities → the record\'s pencil, with Start and End exactly 2 hours apart).'), p); assert 'Clock Out &amp; Logout' in p
    if n == 6287: p = sub(p, '<li>Have an organization-wide labor rate &#34;TP-S5-16 Rate-M&#34;.</li>', '<li>Have a labor rate &#34;TP-S5-16 Rate-M&#34; at TP-S5-16 Location-A.</li>')
    if n == 6388:
        p = sub(p, 'for exactly 1.00 hour today (', 'for exactly 1.00 hour yesterday, before it was marked Complete ('); x = sub(x, 'Status reads &#34;In Progress&#34;', 'Status reads &#34;Authorized&#34;'); x = sub(x, 'TP-S9-9 Line 1&#34; is In Progress', 'TP-S9-9 Line 1&#34; is Authorized')
    if n in (6198, 6205):
        tag = {6198: 'TP-S1-8', 6205: 'TP-S1-15'}[n]
        p = signin(p, 'Sign in as the administrator of a second organization, made as below; its role Admin has \'Page Access → Reports\'.')
        p = re.sub(r'<li>Use (an organization whose Reports menu|a second organization \(shop\)).*?</li>', '', p); assert 'whose Reports' not in p and 'Use a second' not in p
        p = after2(p, org(tag, '1', 'T1') + [{6198: 'Change nothing else: the Reports menu of a new organization does not list Internal Work Orders.', 6205: 'Change nothing else: nobody has changed any setting for this report in a new organization.'}[n]])
    if n == 6351:
        p = signin(p, 'Sign in as the administrator of a second organization, made as below; its role Admin has \'Page Access → Reports\'. Its first two work orders get the numbers 9999 and 10000.')
        p = after2(p, org('TP-S7-22', '9998', '2') + ['Make a department in it (Settings → Departments → New Department): a new organization has none, and a staff member cannot be saved without one.', 'In this organization type a clock record\'s Start and End like "Jan 5, 2026 09:30 AM".'])
    if 6416 <= n <= 6419: p = sub(p, 'on staging on 14 Dec 2026, before this feature was deployed there:', 'on staging on 14 Dec 2026, before this feature was deployed there (read again on 25 Dec 2026: the same figures):'); return p, s, stage(n, x, STG)
    if n == 6420:
        A = json.load(open('pics-6420.json')) if os.path.exists('pics-6420.json') else {}; b = '<p><strong>Attached pictures</strong></p>'
        p = sub(p, 'on staging on 14 Dec 2026, before this feature was deployed there:', 'on staging on 25 Dec 2026, before this feature was deployed there:')
        p = sub(p, 'together they show every row and the totals.</li>', 'together they show every row and the totals.</li><li>A clock record that somebody adds or edits in these dates after 25 Dec 2026 does not count (Modified By and Modified Date show it): the totals then differ by exactly the hours of those records.</li>')
        p = p[:p.index(b)] + b + ''.join(f'<p>{k}</p><p><img src="/api/v1/attachments/{v}" alt="{k}" /></p>' for k, v in sorted(A.items())); return p, s, stage(n, x, STG)
    if n == 8099:
        p = sub(p, 'Complete today, if it is not Complete yet.', 'Complete today (the line&#039;s green Complete button), if it is not Complete yet. A finished line shows &#34;Closed&#34; and its date under its status.'); return p, s, stage(n, x, STG + f' and {R.BUILD} (QA site sv13755, the report itself)')
    if n == 8100: s = sub(s, 'On the calendar, click September 8, 2026.', 'On the calendar, go back to September 2026 with the arrow beside the month and click September 8, 2026.'); return p, s, stage(n, x, STG)
    return R.pre(n, p), R.steps(n, s), R.expected(x)
if __name__ == '__main__':
    N = sorted(DEL | NEG | set(HOLD) | {6242, 6243, 6251, 6287, 6388, 6198, 6205, 6351, 6416, 6417, 6418, 6419, 6420, 8099, 8100}); live3 = {c['id']: c for c in json.load(open(S + 'live3.json'))}; plan = {}
    with P(4) as ex: C = list(ex.map(t.case, [R.B + n for n in N]))
    for n, c in zip(N, C):
        assert c['created_by'] == 4 and c['automation_status'] != 3 and c['version_no'] == live3[c['id']]['version_no'], c['id']
        new = dict(zip(('preconditions', 'steps', 'expected'), build(n, c))); plan[c['id']] = {'version_no': c['version_no'], 'title': c['title'], 'new': {k: v for k, v in new.items() if v != c[k]}, 'old': {k: c[k] for k in new}}
        print('\n##', n, c['title'])
        for f in new:
            sp = lambda z: re.split(r'(?<=</li>)|(?<=</p>)', z or ''); a, b = sp(c[f]), sp(new[f]); T = lambda z: html.unescape(re.sub('<[^>]+>', '', z)).strip()
            for l in b:
                if l not in a and T(l): print('  ', f[0].upper(), T(l)[:600])
            assert len(re.findall('<li>', c['steps'])) == len(re.findall('<li>', new['steps'])), n
    json.dump(plan, open(S + 'plan2.json', 'w')); print('\nto write', len(plan))
