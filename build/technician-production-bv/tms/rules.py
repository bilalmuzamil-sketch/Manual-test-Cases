# Technician Production (sv13755), 25 Dec 2026: which tests are written, and the wording aligned to what the screens show.
# Expected results are never touched except the last lines ("Last checked against build ..." and AUTOMATION).
import re
BUILD, DAY = 'v26.50.1-9c5014a', '12/25/2026'
B = 10000000
# Set-ups the product does not allow, or that no screen can make (Rule 126): reported, NOT written.
ASK = {6211, 6212, 6269, 6282, 6283, 6345, 6363, 6379, 6458, 6260, 6440, 8061, 6326, 6287, 8098, 6303, 6351, 6217, 6251, 6242, 6243, 6198, 6205, 6255, 6388}
STAGING = {6416, 6417, 6418, 6419, 6420, 8099, 8100, 6263}      # wait for the feature on staging (6263 also on hold)
HOLD = {6237, 8058, 8064, 6320, 6378}                            # stay on hold
MONTH_BEFORE = {6298, 6300, 8077}
OLD = '(clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record so it runs exactly the time given)'
OLD2 = '(clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record to these times)'
def pre(n, s):
    many = s.count(OLD) > 1 or bool(re.search(r'clocked into (each|both)|each clocked|that TP|more clock records', s)) and OLD in s
    s = s.replace(OLD, '(Reports → Timesheet Activities → New, with Start and End exactly that long apart' + (', no two records of one person overlapping)' if many else ')'))
    s = s.replace(OLD2, '(Reports → Timesheet Activities → New, with this Start and End)')
    s = s.replace('Work Orders →', 'Work orders →').replace('Invoicing &amp; Payments →', 'Invoicing &amp; payments →').replace('Settings → Locations → New location)', 'Settings → Locations → New Location)')
    if n in MONTH_BEFORE: s = ins(s, 'Prepare this case in the month before you run it: some lines below must be finished last month.')
    if n == 6238: s = s.replace('that invoice was then voided;', 'that invoice was then voided (Reverse in the invoice&#039;s three-dot menu);')
    if n in (6254, 8057): s = fee(n, s)
    if n == 6257: s = s.replace('of shop supplies, a $25.00 fee on the whole invoice and a $10.00 adjustment', 'of shop supplies (the pencil on Financial Info), and in the work order&#039;s three-dot menu → Add Work Order Fee / Discount a $25.00 fee and a $10.00 discount (the adjustment), both Flat Amount')
    if n == 6423: s = s.replace('of shop supplies', 'of shop supplies (the pencil on Financial Info)')
    if n == 6222: s = s.replace('(the size the PRD plans for)', '(the size the PRD plans for; for example South Dallas Service Center, 12,326 lines last year)')
    return s
def ins(s, line):  # after the sign-in and window lines (the first two items)
    p = [m.end() for m in re.finditer('</li>', s)][1]; return s[:p] + '<li>' + line + '</li>' + s[p:]
def fee(n, s):  # the only labor fee on a whole work order is a percentage: 10 of $400.00, 12.505 of $200.00 (typed on screen, 12.505 is kept)
    return s.replace('as a whole, not on one line.', 'as a whole, not on one line (the work order&#039;s three-dot menu → Add Work Order Fee / Discount, Calculation Type &#34;% of Labor Total&#34;, Percent ' + {6254: '10', 8057: '12.505'}[n] + ').')
def steps(n, s):
    s = s.replace('Save &amp; close', 'Save &amp; Close').replace('Create invoice', 'Create Invoice').replace('New labor rate', 'New Labor Rate').replace('Change Tech time to', 'Change Tech Time to')
    s = s.replace('Set Status to &#34;In Progress&#34;', 'Set Status to &#34;Authorized&#34;').replace('Click Service Advisor Analysis', 'Click Advisor Analysis')
    s = s.replace('the chevron in the column header row', 'the double chevron in the column header row')
    s = re.sub(r'(<li>)(Switch(?: back)? to [^<]*?) in the top bar\.', r'\1\2 (your name at the top right → the button under &#34;Change Location:&#34; → the location&#039;s name).', s)
    if n == 6266: s = s.replace('In the second browser, click Clock Out.', 'In the second browser, click the running time in the top bar (again if it opens the work order first), then Clock Out.')
    return s
def expected(x):
    assert len(re.findall(r'<p>AUTOMATION:[^<]*</p>', x)) == 1; x = re.sub(r'<p>Last checked against build[^<]*</p>', '', x)
    return re.sub(r'<p>AUTOMATION:[^<]*</p>', f'<p>Last checked against build {BUILD} (QA site sv13755) on {DAY}.</p><p>AUTOMATION: READY</p>', x)
