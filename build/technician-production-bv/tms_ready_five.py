"""26 Dec 2026: C10006255/269/303/326/378 leave hold. Their records are on the QA site (made behind the screens, read twice on the report).
Set-up lines and the names of our records change; every expected sentence stays as written apart from those names (Rule 112). dry run unless 'write'."""
import sys, re, json, os
sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
t = TMS(); W = 'write' in sys.argv; B = 'v26.50.1-9c5014a'; G = '&#34;'; T = 'Test-SV-13755 '
q = lambda s: G + s + G
LOC = f"<li>Work at the location {q(T+'Location D')}: click the name at the top right → the button under {G}Change Location:{G} → {T}Location D.</li>"
WIN = "<li>Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.</li>"
READY = "<li>The records below are already on the test site. Do not make them again and do not change them: they cannot be made on the screens.</li>"
DATE = "<li>All of them are dated Dec 26, 2026. The report opens on This month. If you run this test after December 2026, first click the Date chip and pick the choice that covers that day (Last month in January 2027, Last year later in 2027).</li>"
SIGN = "<li>Sign in as a user whose role has &#039;Page Access → Reports&#039;.</li>"
NEW = {
 10006255: (SIGN + LOC + WIN + READY + f"<li>Technician {q(T+'Fee Tech')}.</li><li>Invoice S-19910 for {q(T+'Customer A')} with two lines, {q(T+'Fee Line A')} and {q(T+'Fee Line B')}: each Estimated time 1.00 hours, labor $0.00, no parts, 1.00 hour clocked by {T}Fee Tech, marked Complete. A $40.00 labor fee is on the work order's labor as a whole.</li>".replace("order's", 'order&#039;s') + DATE,
   {'TP-S4-12 Ana': T+'Fee Tech', 'TP-S4-12 Line A': T+'Fee Line A', 'TP-S4-12 Line B': T+'Fee Line B'}),
 10006269: (SIGN + LOC + WIN + READY + f"<li>Technician {q(T+'Shared Tech')}, and a second technician who was deleted after the work below.</li><li>Invoice S-19911 for {q(T+'Customer A')} with one line, {q(T+'Shared Line')}: Estimated time 3.00 hours, labor $300.00, no parts, marked Complete. {T}Shared Tech clocked 2.00 hours on it, the deleted technician 1.00 hour.</li>" + DATE,
   {'TP-S4-26 Ana': T+'Shared Tech'}),
 10006303: (f"<li>You need a user who can open only the location {q(T+'Location D')}. Make one as an admin: Settings → Staff → New Staff Member, with your own email address, Role Office User, any department and Location {T}Location D. Open the mail you get, click Accept Invitation, type a password twice and click Login.</li><li>Sign in as that user for all steps.</li>" + WIN + READY + f"<li>Technician {q(T+'Rate Tech')}.</li><li>Labor rate {q(T+'Location C rate')}, which belongs to {T}Location C, a location this user cannot open.</li><li>Invoice S-19912 at {T}Location D for {q(T+'Customer A')} with one line, {q(T+'Location C Line')}, that carries {T}Location C rate: Estimated time 1.00 hours, labor $100.00, no parts, 1.00 hour clocked by {T}Rate Tech, marked Complete.</li><li>Labor rate {q(T+'D Rate 80')} at $80.00 per hour, which belongs to {T}Location D.</li>" + DATE,
   {'TP-S5-32 Rate-A': T+'D Rate 80', 'TP-S5-32 Rate-B': T+'Location C rate', 'TP-S5-32 Ana': T+'Rate Tech', 'TP-S5-32 Line 1': T+'Location C Line'}),
 10006326: ("<li>Sign in as a user whose role has &#039;Page Access → Reports&#039; and &#039;Customers → View&#039;.</li>" + LOC + WIN + READY + f"<li>Technician {q(T+'No Company Tech')}.</li><li>Invoice S-19920. Its work order has no customer, and it has one line, {q(T+'No Company Line')}: Estimated time 1.00 hours, labor $100.00, no parts, 1.00 hour clocked by {T}No Company Tech, marked Complete.</li>" + DATE,
   {'TP-S6-23 Ana': T+'No Company Tech', 'TP-S6-23 Line 1': T+'No Company Line'}),
}
def last(e): return re.sub(r'<p>(?:Last checked against|AUTOMATION:).*$', '', e, flags=re.S) + f'<p>Last checked against build {B} (QA site sv13755) on 12/26/2026.</p><p>AUTOMATION: READY</p>'
out = {}
for i, (pre, names) in NEW.items():
    c = t.case(i); old = {f: c[f] for f in ('preconditions', 'steps', 'expected')}; assert c['created_by'] == 4 and c['automation_status'] != 3
    pic = re.search(r'<p><strong>Attached pictures.*$', old['preconditions'], re.S)
    def sub(s):
        for a, b in names.items(): s = s.replace(a, b)
        return s
    new = {'preconditions': f'<ul>{pre}</ul>' + (pic.group(0) if pic else ''), 'steps': sub(old['steps']), 'expected': last(sub(old['expected']))}
    assert not re.search(r'TP-S\d', ''.join(new.values())), i; out[i] = (old, new)
c = t.case(10006378); old = {f: c[f] for f in ('preconditions', 'steps', 'expected')}
head = re.match(r'<p><strong>RUN THIS TEST AT THE END.*?</p>', old['preconditions']).group(0)
new = {'steps': old['steps'], 'expected': last(old['expected']), 'preconditions': head + '<ul>' + SIGN + f"<li>Work at the location {q(T+'Location C')}: click the name at the top right → the button under {G}Change Location:{G} → {T}Location C.</li>" + WIN
  + "<li>The data is already on the test site: over 50,000 rows on the Completed tab for the year 2026 with every location chosen (50,613 on 12/26/2026). Do not add or delete any of it.</li><li>After step 2, click the Date chip and pick This year (Last year if you run this in 2027). Then click the Location chip and choose every location, so that it reads All locations. Then go on with step 3.</li></ul>"
  + "<p><strong>What the data is, in case the test site is ever emptied</strong></p><ul><li>One row is one technician on one finished work order line, so a line shared by two technicians makes two rows.</li>" + f"<li>About 20,400 rows are the site&#039;s own. The other 30,000 are about 1,000 finished lines at {T}Location C, each shared by the 30 technicians {T}Load 01 to {T}Load 30.</li><li>The build verification session added them in bulk; it takes about 6 minutes.</li></ul>"}
out[10006378] = (old, new)
json.dump({str(k): {'old': v[0], 'new': v[1]} for k, v in out.items()}, open(os.environ.get('OUT5', '/tmp/tms-ready-five.json'), 'w'), indent=1, ensure_ascii=False)
strip = lambda s: re.sub(r'<[^>]+>', ' ', s)
for i, (o, n) in out.items():
    if not W: print('=====', i, '\n', re.sub(r'</li>|</p>', '\n', n['preconditions']).replace('<li>', '- '), '\n', re.sub(r'</li>|</p>', '\n', n['expected']).replace('<li>', '- ')[-900:]); continue
    t.update_case(i, n); b = t.case(i); print(i, 'written', all(strip(b[f]).split() == strip(n[f]).split() for f in n))
