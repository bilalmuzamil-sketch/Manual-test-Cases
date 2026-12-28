"""W1: drafts from REPORT-A and REPORT-F of 28 Dec 2026 (Sales by Technician). Run it: writes drafts-W1.json."""
import sys, json, re, os
sys.dont_write_bytecode = True
from fx import load, dump, KEY, LIVE
E = {}; N = []; REJECTED = []
IMG = 'build/technician-production/sources/design-7XW1BTKe-2026-12-14b/img/'
IMG28 = 'build/technician-production/sources/design-7XW1BTKe-2026-12-28/project/img/'
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
NOTYET = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'
MENU = 'The Reports menu opens.'; OPENS = 'The "Technician Production" report opens on the Completed tab.'
R1 = 'Click Reports in the top menu.'; R2 = 'Click Technician Production in the Performance group.'
ESC = 'Press Escape to close the panel.'
STATE = 'Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).'
WIN = 'Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
CLK = '(Reports → Timesheet Activities → New, with Start and End exactly that long apart)'
CLKN = '(Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping)'

def sub(L, old, new, n=1):
    """replace text inside one list item; the old text must be there exactly n times"""
    assert sum(old in x for x in L) == n, (old, sum(old in x for x in L))
    L[:] = [x.replace(old, new) for x in L]
def drop(L, start):
    hit = [x for x in L if x.startswith(start)]; assert len(hit) == 1, (start, hit); L.remove(hit[0])
def after(L, start, *new):
    i = [k for k, x in enumerate(L) if x.startswith(start)]; assert len(i) == 1, (start, i); L[i[0]+1:i[0]+1] = list(new)
def step(d, n, s, *e): d['steps'].insert(n-1, s); d['exp'].insert(n-1, list(e))
def add(d, s, *e): step(d, len(d['steps'])+1, s, *e)
def kill(d, n, text): assert d['steps'][n-1] == text, d['steps'][n-1]; del d['steps'][n-1]; del d['exp'][n-1]
def was(d, n, s, *e):
    assert d['steps'][n-1] == s, (d['steps'][n-1], s)
    if e: assert d['exp'][n-1] == list(e), d['exp'][n-1]
def setexp(d, n, *e): d['exp'][n-1] = list(e)
def save(d, finding, kind, why, **kw):
    if kind == 'content':
        last = d['tail'][-1]; assert last.startswith('AUTOMATION: ')
        d['tail'] = ['', NOTYET if ('Not available' in last or 'HOLD' in last) else last]
    E[d['id']] = dict(d, finding=finding, kind=kind, why=why, **kw)
def new(key, folder, title, refs, pre, steps, finding, why, pics=(), tail=None):
    N.append(dict(key=key, folder=folder, title=title, refs=refs, pre=pre, steps=[s for s, *_ in steps], exp=[list(e) for _, *e in steps],
                  tail=tail or ['', 'AUTOMATION: READY'], pics=list(pics), finding=finding, why=why))
def tech(names, extra=''):
    q = ', '.join(f'"{n}"' for n in names)
    return (f'Have a technician {q}: active staff member' if len(names) == 1 else f'Have technicians {q}: active staff members') + ' at this location with Time Clock on.' + extra

# ---------------------------------------------------------------- REPORT A
d = load(10006198)
drop(d['pre'], 'Have a developer switch Technician Production on for this new organization')
for x in ('Organization', 'Location'): sub(d['pre'], f'"TP-S1-8 {x}"', f'"TP-S1-2 {x}"')
save(d, 'A-02', 'content', 'The report has no on/off switch any more: every new shop shows it at once, so the set-up line that asked a developer to switch it on is gone. The new shop now carries this test\'s own name.')

d = load(10006385)
sub(d['pre'], "'Page Access → Reports' and 'Work orders → View mode → Full View', at two", "'Page Access → Reports', at two")
after(d['pre'], 'Sign in as', 'TP-S9-6 Location-A is the active location when you start.')
sub(d['pre'], 'active staff members at this location with Time Clock on.', 'active staff members with Time Clock on. Both work at TP-S9-6 Location-A; TP-S9-6 Ben also works at TP-S9-6 Location-B.')
drop(d['pre'], 'TP-S9-6 Ana and TP-S9-6 Ben each have a counted')
d['pre'] += ['At TP-S9-6 Location-A, have work order 1 for "TP-S9-6 Customer" with two approved lines, "TP-S9-6 Line 1" and "TP-S9-6 Line 2", each Estimated time 1.00 hours, labor $100.00 and no parts.',
 'At TP-S9-6 Location-B, have work order 2 for "TP-S9-6 Customer" with one approved line, "TP-S9-6 Line 3": Estimated time 1.00 hours, labor $100.00 and no parts.',
 f'TP-S9-6 Ana clocked into "TP-S9-6 Line 1", and TP-S9-6 Ben into "TP-S9-6 Line 2" and "TP-S9-6 Line 3", for exactly 1.00 hour each today {CLKN}.',
 'All three lines are marked Complete today. Neither technician has a line finished yesterday.']
was(d, 4, 'In the Technician list, leave only TP-S9-6 Ana selected (clear every other technician).')
kill(d, 4, d['steps'][3])
step(d, 4, 'Click "Select all" to untick every technician.', 'No technician is selected.')
step(d, 5, 'Tick TP-S9-6 Ana.', 'Only TP-S9-6 Ana is selected.')
was(d, 6, ESC, 'The table shows only the TP-S9-6 Ana row and the Totals row.')
setexp(d, 6, 'The table shows only the TP-S9-6 Ana row, with Labor Earned $100.00, and the Totals row.')
assert d['steps'][6].startswith('Switch to TP-S9-6 Location-B') and d['exp'][6] == ['The report shows TP-S9-6 Location-B.']
setexp(d, 7, 'The name at the top right shows TP-S9-6 Location-B.', 'The report still covers TP-S9-6 Location-A: only the TP-S9-6 Ana row, with Labor Earned $100.00, and the Totals row show.')
assert d['steps'][7].startswith('Switch back to TP-S9-6 Location-A') and d['exp'][7] == ['The report shows TP-S9-6 Location-A.']
setexp(d, 8, 'The name at the top right shows TP-S9-6 Location-A.', 'The same two rows show.')
was(d, 9, 'Click the Technician chip.', 'TP-S9-6 Ben is listed and still not selected; TP-S9-6 Ana is selected.')
add(d, ESC, 'The panel closes.')
add(d, 'Click the Date chip.', 'The Date panel opens.')
add(d, 'Click "Yesterday".', 'The report shows yesterday. Neither technician finished work then, so both leave the list and no technician row shows.')
add(d, 'Click the Date chip.', 'The Date panel opens.')
add(d, 'Click "Today".', 'The TP-S9-6 Ana row shows again; there is no TP-S9-6 Ben row.')
add(d, 'Click the Technician chip.', 'TP-S9-6 Ben is listed again and still not selected; TP-S9-6 Ana is selected.')
save(d, 'A-08, A-35', 'content', 'After a location switch at the top right the report keeps its own Location filter, so the test no longer expects it to show the other location; it now also checks a technician who leaves the list and comes back.')

d = load(10006238)
d['title'] = 'A work order whose only invoice was reversed is not on Invoiced'
d['refs'] = 'SV-13756, S3-R12, S3-N3'
sub(d['pre'], '"TP-S3-14 Line 1" (Estimated time 1.00 hours, labor $100.00) marked Complete today, and "TP-S3-14 Line 2" (Estimated time 2.00 hours, labor $200.00) never marked Complete.',
    '"TP-S3-14 Line 1" (Estimated time 1.00 hours, labor $100.00) and "TP-S3-14 Line 2" (Estimated time 2.00 hours, labor $200.00), no parts, both marked Complete today.')
sub(d['pre'], "Work order 1 was invoiced today and that invoice was then voided (Reverse in the invoice's three-dot menu); it has no other invoice.",
    "Work order 1 was invoiced today and that invoice was then reversed (Reverse in the invoice's three-dot menu); it has no other invoice.")
d['pre'].append('After the reversal, "TP-S3-14 Line 2" was set back to Authorized (click the line, set Status to "Authorized", click "Save & close"). "TP-S3-14 Line 1" is still Complete.')
sub(d['pre'], 'TP-S3-14 Ana clocked into each line today', 'Before the lines were marked Complete, TP-S3-14 Ana clocked into each line today')
setexp(d, 3, 'On Completed, TP-S3-14 Ana reads Estimated Hrs 1.00 and Labor Earned $100.00.', 'Only "TP-S3-14 Line 1" is listed; "TP-S3-14 Line 2", no longer Complete, is not.')
was(d, 4, 'Click the Invoiced tab.', 'The Invoiced tab shows no TP-S3-14 Ana row from work order 1.')
setexp(d, 4, 'There is no TP-S3-14 Ana row on the Invoiced tab.')
save(d, 'A-10', 'content', 'A work order with an unfinished line cannot be invoiced, so the old set-up could not be made; now both lines are finished, the invoice is reversed and one line is reopened.')

d = load(10006222)
sub(d['pre'], 'Use a location holding about a year of finished work, about 8,600 counted lines (the size the PRD plans for; for example South Dallas Service Center, 12,326 lines last year).',
    'Use a location with about 8,600 lines last year, the size the 5 seconds are meant for (to count them: "Download Expanded View (CSV)" for "Last year" and count the line rows). If only a bigger one is at hand, for example South Dallas Service Center with 12,326 lines, write its size beside the result; more than 5 seconds there is reported, not failed.')
was(d, 4, 'Click "Last year".'); assert d['steps'][4].startswith('Start the stopwatch as you close')
kill(d, 5, d['steps'][4])
d['steps'][3] = 'Start the stopwatch and click "Last year" at the same moment.'
setexp(d, 4, "Within 5 seconds the table shows last year's technician rows and Totals row.")
save(d, 'A-11', 'wording', 'The time is now measured from the click on "Last year", when loading starts; the run of 27 Dec already measured 4.7 seconds from that click.')

d = load(10006388)
sub(d['pre'], 'Prepare this case over two days.', 'Prepare this case over two days, and do not run it on the first day of a month: yesterday would then fall outside "This month".')
sub(d['steps'], 'Click "Save & Close".', 'Click "Save & close".', 2)
save(d, 'A-12', 'wording', 'On the first of a month the line finished yesterday is outside "This month", so the test must not be run that day.')

d = load(10006386)
sub(d['pre'], 'Use a location with about a year of work, so the report takes a moment to load.',
    'Use a location with about a year of work last year, so the report takes a moment to load, and with at least one technician row on Date "This month". If it has none this month, finish one clocked work order line there today.')
save(d, 'A-13', 'wording', 'The test needs rows this month to see that they stay on screen while last year loads.')

d = load(10006241)
kill(d, 3, 'Click the chevron on the TP-S3-17 Ana row.')
setexp(d, 2, 'The "Technician Production" report opens on the Completed tab.', 'There is no TP-S3-17 Ana row: her only line is not marked Complete and its work order is not invoiced.')
save(d, 'A-14', 'wording', 'The last step asked to open a row that must not be there; the result now simply says there is no such row.')

d = load(10006384)
sub(d['pre'], 'Have a technician "TP-S9-5 Ana": active staff member at this location with Time Clock on.', 'Have technicians "TP-S9-5 Ana", "TP-S9-5 Ben": active staff members at TP-S9-5 Location-A with Time Clock on.')
after(d['pre'], 'Sign in as', 'TP-S9-5 Location-A is the active location when you start.')
drop(d['pre'], 'Have work order 1 for'); drop(d['pre'], 'TP-S9-5 Ana clocked into'); drop(d['pre'], '"TP-S9-5 Line 1" is marked')
d['pre'] += ['Have labor rates named "TP-S9-5 Rate-A" and "TP-S9-5 Rate-B", each at $100.00 per hour, at TP-S9-5 Location-A.',
 'Have work order 1 for "TP-S9-5 Customer" at TP-S9-5 Location-A with one approved line, "TP-S9-5 Line 1", on labor rate TP-S9-5 Rate-A: Estimated time 1.00 hours, labor $100.00 and no parts.',
 'Have work order 2 for "TP-S9-5 Customer" at TP-S9-5 Location-A with one approved line, "TP-S9-5 Line 2", on labor rate TP-S9-5 Rate-B: Estimated time 1.00 hours, labor $100.00 and no parts.',
 f'TP-S9-5 Ana clocked into "TP-S9-5 Line 1" and TP-S9-5 Ben into "TP-S9-5 Line 2", for exactly 1.00 hour each today {CLK}.',
 'Both lines are marked Complete today. Both work orders are invoiced, with a date in last month as the Invoice Date.']
assert d['steps'][8].startswith('Switch to TP-S9-5 Location-B'); sw = d['steps'][8]; kill(d, 9, sw)
for s, e in [('Click the Hours chip.', 'The Hours panel opens.'), ('Click "Tech time".', 'Hours reads Tech time.'), ('Click the Lines chip.', 'The Lines panel opens.'),
             ('Click "Clocked lines only".', 'Lines reads Clocked lines only.'), ('Click the Technician chip.', 'The Technician panel opens. TP-S9-5 Ana and TP-S9-5 Ben are listed.'),
             ('Click "Select all" to untick every technician.', 'No technician is selected.'), ('Tick TP-S9-5 Ana.', 'Only TP-S9-5 Ana is selected.'), (ESC, 'The panel closes.'),
             ('Click the Labor Rate chip.', 'The Labor Rate panel opens.'), ('Click "Select all" to untick every labor rate.', 'No labor rate is selected.'),
             ('Tick TP-S9-5 Rate-A.', 'Only TP-S9-5 Rate-A is selected.'), (ESC, 'The table shows only the TP-S9-5 Ana row, with Labor Invoiced $100.00, and the Totals row.')]: add(d, s, e)
add(d, sw, 'The name at the top right shows TP-S9-5 Location-B.', 'The report stays on Invoiced, with Date Last month, Hours Tech time, Lines Clocked lines only and Location "All locations".',
    'The table still shows only the TP-S9-5 Ana row, with Labor Invoiced $100.00, and the Totals row.')
add(d, 'Click the Technician chip.', 'TP-S9-5 Ana is selected and TP-S9-5 Ben is not.')
add(d, ESC, 'The panel closes.')
add(d, 'Click the Labor Rate chip.', 'TP-S9-5 Rate-A is selected and TP-S9-5 Rate-B is not.')
save(d, 'A-17, G-12', 'content', 'The test said "every filter" but changed only Date and Location; now Hours, Lines, Technician and Labor Rate are changed and checked too.')

d = load(10006381)
d['title'] = 'Clear all filters does not show when only Date or Hours differs'
sub(d['pre'], "whose role has 'Page Access → Reports', at", "whose role has 'Page Access → Reports' and 'Work orders → View mode → Full View', at")
was(d, 7, 'Click "Apply".')
add(d, 'Click the Hours chip.', 'The Hours panel opens.')
add(d, 'Click "Tech time".', 'Hours reads Tech time. There is still no "Clear all filters" button.')
add(d, 'Click the Lines chip.', 'The Lines panel opens.')
add(d, 'Click "Clocked lines only".', 'Lines reads Clocked lines only. A "Clear all filters" button now shows under the text.')
save(d, 'A-18', 'content', 'The button must stay away when only Date or Hours is changed and must come when Lines is changed; neither Hours nor Lines was tried alone.')

d = load(10008055)
d['refs'] = 'SV-13758, SV-13762, S5-N5, S9-R1, S9-R2'
d['exp'][4].append('A "Clear all filters" button shows.')
save(d, 'A-18', 'content', 'With every labor rate cleared the empty table must also offer "Clear all filters"; that was not checked.')

d = load(10006230)
d['refs'] = 'SV-13756, S3-R3, S3-R6, S3-E1'
add(d, 'Click the Invoiced tab.', 'On Invoiced, still for today, TP-S3-6 Ana reads Labor Invoiced $100.00.')
add(d, 'Click the chevron on the TP-S3-6 Ana row.', '"TP-S3-6 Line 1" is dated today, the invoice date.')
add(d, 'Click the Date chip.', 'The Date panel opens.')
add(d, 'Click "Yesterday".', 'There is no TP-S3-6 Ana row on Invoiced for yesterday.')
save(d, 'A-19', 'content', 'The same line must show its completion date on Completed and its invoice date on Invoiced; only the first was checked.')

d = load(10006233)
add(d, 'Open Work Orders from the top menu.', 'Work Orders opens.')
add(d, R1, MENU)
add(d, R2, 'The report opens on the Invoiced tab: the tab the link opened on is now the remembered one.')
save(d, 'A-20', 'content', 'A tab opened through a link must also be the one the browser remembers; that was not checked for a link that names Invoiced.')

d = load(10006239)
sub(d['pre'], 'approved (Estimated time 1.00 hours, labor $100.00) and "TP-S3-15 Line 2" declined (Estimated time 3.00 hours, labor $300.00).',
    'approved (Estimated time 1.00 hours, labor $100.00, no parts) and "TP-S3-15 Line 2" declined (Estimated time 3.00 hours, labor $300.00, parts $50.00).')
sub(d['exp'][2], 'Estimated Hrs 1.00, Clocked Hrs 1.00 and Labor Earned $100.00.', 'Estimated Hrs 1.00, Clocked Hrs 1.00, Labor Earned $100.00 and Parts Earned $0.00.')
sub(d['exp'][3], 'Clocked Hrs 1.00 and Labor Invoiced $100.00:', 'Clocked Hrs 1.00, Labor Invoiced $100.00 and Parts Invoiced $0.00:')
save(d, 'A-21', 'content', 'The declined line now also has $50.00 of parts, so the test shows that its parts are not counted either.')

d = load(10006425)
d['title'] = 'Estimated Hrs read the same line estimate as the other reports'
sub(d['pre'], 'Open both pages in one sitting', 'Open the four reports in one sitting'); sub(d['pre'], 'and screenshot both.', 'and screenshot each.')
sub(d['pre'], 'with one approved line, "TP-INV-11 Line 1": Estimated time 2.50 hours, labor $250.00 and no parts.', 'with one approved line, "TP-INV-11 Line 1": Estimated time 2.50 hours, labor $250.00 and no parts. The work order has a service advisor.')
d['pre'].append('Work order 1 is invoiced today (status Invoiced).')
assert len(d['steps']) == 4; d['steps'] = []; d['exp'] = []
for s, *e in [(R1, MENU), (R2, OPENS), ('Click the Invoiced tab.', "TP-INV-11 Ana's Estimated Hrs reads 2.50."),
  (R1, MENU), ('Click Technician Efficiency.', 'Technician Efficiency opens.'), ('Click the Invoiced tab.', 'The Invoiced tab shows.'), ('Set its date to "This month".', 'The TP-INV-11 Ana row reads Invoiced Tech Hrs 2.5, the same 2.50 hours.'),
  (R1, MENU), ('Click Sales.', 'Sales opens.'), ('Set its date to "This month".', "The row of work order 1's invoice reads Inv. Hrs 2.50."),
  (R1, MENU), ('Click Advisor Analysis.', 'Service Advisor Analysis opens.'), ('Set its date to "This month".', "The row of work order 1's invoice reads Hrs Invoiced 2.50.")]: add(d, s, *e)
save(d, 'A-23, A-29', 'content', 'The estimate is now compared with Sales and Advisor Analysis too, not only Technician Efficiency, and choosing the tab and the date are steps of their own.')

d = load(10006415)
sub(d['pre'], "'See Financial Data', 'Work orders → View' and 'Customers → View', at the test location.", "'See Financial Data', 'Work orders → View', 'Customers → View', 'Settings → App Settings' and 'Settings → View/Manage Wages', at the test location.")
sub(d['pre'], "Screenshot work order 1's Finance page and TP-INV-1 Ana's record in Reports → Timesheet Activities.",
    "Screenshot work order 1's Finance page, TP-INV-1 Ana's record in Reports → Timesheet Activities, and TP-INV-1 Ana's staff record with its pay fields (Settings → Staff).")
d['title'] = 'Opening and exporting the report changes no work order, timesheet or pay'
was(d, 6, 'Open Reports → Timesheet Activities.', "TP-INV-1 Ana's clock record matches the screenshot."); kill(d, 6, d['steps'][5])
add(d, R1, MENU)
add(d, 'Click Timesheet Activities.', "TP-INV-1 Ana's clock record matches the screenshot.")
add(d, "Open TP-INV-1 Ana's staff record (Settings → Staff).", 'Every field, the pay fields included, matches the screenshot.')
save(d, 'A-24', 'content', "The report may not change a pay setting either, so the technician's staff record is now compared as well.")

d = load(10008061)
d['title'] = 'Negative parts are taken off the Totals row'
d['refs'] = 'SV-13755, SV-13757, S4-R18, S2-R10, COL-ELR, S6-R11'
d['exp'][6].append("TP-S2-20 Ana's ELR reads $0.00/hr, not the long dash: she clocked 1.00 hour and the line has no labor.")
add(d, 'Click the chevron on the TP-S2-20 Ana row.', '"TP-S2-20 Line 1" also reads ELR $0.00/hr.')
save(d, 'A-25, A-36, F-11', 'content', 'Clocked time with no labor must read $0.00/hr, and no test looked at that; the title no longer speaks of a credit, because the report leaves credits out.')

d = load(10006391)
sub(d['pre'], 'in light mode.', 'in light mode, with the browser zoom at 100%.')
d['exp'][1] = [OPENS]
add(d, 'Take a screenshot of the report.', 'The screenshot shows the filter chips and the column headers.')
add(d, 'In an image editor, measure the gap from the bottom edge of the last row of chips to the top edge of the column header row.', 'The gap is 24 pixels (48 on a screen that saves screenshots at double size).')
save(d, 'A-26', 'wording', 'The test now says how to measure the 24 px gap.')

d = load(10006422)
sub(d['pre'], 'labor $300.00 and no parts, with a service advisor set.', 'labor $300.00 and no parts. The work order has a service advisor.')
was(d, 5, 'Click Advisor Analysis.'); setexp(d, 5, 'Service Advisor Analysis opens.')
add(d, 'Set its date to "This month".', "The row of work order 1's invoice reads ELR $200.00/hr, the same as TP-INV-8 Ana on Technician Production.")
save(d, 'A-27', 'wording', 'Advisor Analysis has one row per invoice, so the test now says which row to read and sets the date in its own step.')

d = load(10006423)
was(d, 5, 'Click Sales.'); setexp(d, 5, 'Sales opens.')
add(d, 'Set its date to "This month".', "The row of work order 1's invoice reads Labor Invoiced $300.00, Parts Invoiced $100.00, Shop Supplies $15.00 and Subtotal $415.00 (300.00 + 100.00 + 15.00).",
    'Sales takes the $40.00 credit memo off, which leaves $375.00 for this work (415.00 - 40.00).', 'Technician Production showed $400.00: labor plus parts, with no shop supplies and no credit.')
save(d, 'A-28', 'wording', 'The figures to look for in Sales are now written out, and setting its date is a step of its own.')

d = load(10006421)
assert d['steps'][7] == 'Click Technician Efficiency.' and '1.80 and 1.60' in d['exp'][7][0]
setexp(d, 8, 'Technician Efficiency opens.')
add(d, 'Click the Completed tab.', 'The Completed tab shows.')
add(d, 'Set its date to "This month".', "The TP-INV-7 Ana row reads Completed Tech Hrs 1.80 and Clocked Hrs 1.60 (a closing zero may be left out): the same hours as on Technician Production, within 0.01 for the line.")
save(d, 'A-29', 'wording', 'Choosing the Completed tab and the date on Technician Efficiency are now steps instead of being hidden in the result.')

d = load(10006240)
sub(d['pre'], 'for $500.00 of parts.', 'for $500.00 of parts. Apart from work order 1 and this part sale the customer has no work.')
d['exp'][1] = ["On Completed, TP-S3-16 Ana's Parts Earned reads $20.00."]
d['exp'][2] = ["On Invoiced, TP-S3-16 Ana's Parts Invoiced reads $20.00."]
step(d, 3, 'Click the chevron on the Unassigned row (skip this step if there is no Unassigned row).', 'No line of "TP-S3-16 Customer" is listed: the part sale is not counted there.')
add(d, 'Click the chevron on the Unassigned row (skip this step if there is no Unassigned row).', 'No line of "TP-S3-16 Customer" is listed.')
save(d, 'A-30', 'wording', 'Nobody can see one $500.00 sale inside a summed row, so the tester now opens Unassigned and looks for the customer.')

d = load(10006229)
d['refs'] = 'SV-13756, S3-R5'
d['pre'].append('The technician on "Change air filter" is Donna Wilson.')
step(d, 4, 'With the arrows beside the month and the year, show May 2026 in the calendar.', 'The calendar shows May 2026.')
was(d, 5, 'Click May 15, 2026 in the calendar.')
save(d, 'A-31', 'wording', 'The calendar opens on the current month, so a step now brings up May 2026, and the technician is named in the set-up.')

DARK = 'in dark mode (click your name at the top right, then "Dark").'
for i in (10006392, 10006459, 10006460, 10006464, 10008060):
    d = load(i); sub(d['pre'], 'in dark mode.', DARK)
    save(d, 'A-32', 'wording', 'Says where dark mode is switched on: the menu under your name at the top right.')
d = load(10006393)
was(d, 3, 'Switch the app to dark mode.', 'The same green and the same red show in dark mode.'); kill(d, 3, d['steps'][2])
add(d, 'Click your name at the top right.', 'The menu opens.')
add(d, 'Click "Dark".', 'The app turns dark. TP-S10-5 Ana\'s +0.50 keeps the same green and TP-S10-5 Ben\'s -0.50 the same red.')
save(d, 'A-32', 'wording', 'Says where dark mode is switched on: the menu under your name at the top right.')

d = load(10006395)
was(d, 4, R2, 'The filters show as the mobile chip row under the tabs. The rest of the page keeps the desktop layout.')
setexp(d, 4, 'The filter chips sit in one row under the tabs; they do not wrap onto a second line.', 'The title, the tabs and the table stay as on a desktop.')
add(d, 'Scroll the row of chips sideways.', 'The chips that did not fit come into view, up to the last one.')
save(d, 'A-33', 'content', 'A tester cannot know what "the mobile chip row" is, so the test now describes it: one row under the tabs that scrolls sideways.')

d = load(10006206)
sub(d['pre'], 'at the test location, which has more than one location in the organization.', 'at the test location. This user can open at least two locations; with only one the Location chip does not show.')
save(d, 'A-34', 'wording', 'The Location chip depends on how many locations this user can open, not on how many the company has.')

for i, k, ppl in ((10006218, 'S2-13', ['Ana', 'Ben']), (10006219, 'S2-14', ['Ana', 'Ben']), (10006220, 'S2-15', ['Ana']), (10006221, 'S2-16', ['Ana', 'Ben'])):
    d = load(i); who = ' and '.join(f'TP-{k} {p}' for p in ppl)
    was(d, 4, f'In the Technician list, leave only {who} selected (clear every other technician).'); kill(d, 4, d['steps'][3])
    step(d, 4, 'Click "Select all" to untick every technician.', 'No technician is selected.')
    for n, p in enumerate(ppl): step(d, 5+n, f'Tick TP-{k} {p}.', f'Only {who} {"are" if len(ppl) > 1 else "is"} selected.' if n == len(ppl)-1 else f'TP-{k} {p} is selected.')
    save(d, 'A-35', 'wording', 'One hidden step with dozens of clicks is now two or three simple ones: untick everyone, then tick the technicians of this test.')
d = load(10006382)
was(d, 11, 'In the Labor Rate list, leave only TP-S9-3 Rate-A selected.'); kill(d, 11, d['steps'][10])
step(d, 11, 'Click "Select all" to untick every labor rate.', 'No labor rate is selected.')
step(d, 12, 'Tick TP-S9-3 Rate-A.', 'Only TP-S9-3 Rate-A is selected.')
save(d, 'A-35', 'wording', 'One hidden step with many clicks is now two simple ones.')

d = load(10006213)
sub(d['pre'], "TP-S2-8 Ana's staff record was deactivated (not deleted).", 'TP-S2-8 Ana was deactivated, not deleted (Settings → Staff, Deactivate).')
save(d, 'A-37', 'wording', 'Says where a technician is deactivated.')

# ---------------------------------------------------------------- REPORT F
LOOK = 'Compare only the message and "Retry" with the attached picture; the rest of the picture is not judged here.'
d = load(10008149)
sub(d['pre'], 'Pick a location and a technician with many lines last year, so the lines take a moment to load (for example the technician with the most Jobs; turn on Jobs in Column Selection).', 'Use a location with finished work last year, and pick one technician who has work there last year.')
sub(d['pre'], "Be ready to turn off your computer's internet connection quickly (for example the Wi-Fi switch).", "Know how to turn off your computer's internet connection (for example the Wi-Fi switch).")
was(d, 4, 'Click "Last year".', '"Last year" is picked.'); setexp(d, 4, '"Last year" is picked and the report starts to load last year.')
was(d, 5, ESC, 'The table shows last year.'); setexp(d, 5, 'The panel closes and the table shows last year.')
was(d, 6, 'Click the chevron on the row of the technician you picked.'); assert d['steps'][6].startswith('Turn off your internet connection before'); msg = d['exp'][6]
kill(d, 7, d['steps'][6]); kill(d, 6, d['steps'][5])
step(d, 6, 'Turn off your internet connection.', 'The connection is off. The technician rows still show.')
step(d, 7, 'Click the chevron on the row of the technician you picked.', msg[0], 'The message is small red text in the middle of the table, in a row directly under that technician. To its right is a blue round arrow with a blue "Retry", with no box around them.', msg[1], LOOK)
save(d, 'F-02, G-24', 'content', 'The look of the message is now checked too. The internet is turned off before the row is opened, so the tester cannot miss the moment.', pics_add=[IMG28+'e_lines_failed.jpg'])

d = load(10008150)
sub(d['pre'], 'Use a location with a year of finished work, so the report takes a few seconds to load (for example Staging Heavy Duty - 9919).', 'Use a location with finished work last year (for example Staging Heavy Duty - 9919).')
sub(d['pre'], "Be ready to turn off your computer's internet connection quickly (for example the Wi-Fi switch).", "Know how to turn off your computer's internet connection (for example the Wi-Fi switch).")
was(d, 4, 'Click "Last year".'); was(d, 5, ESC); was(d, 6, 'Turn off your internet connection before the figures show.'); msg = d['exp'][5]
for n in (6, 5, 4): kill(d, n, d['steps'][n-1])
step(d, 4, 'Turn off your internet connection.', 'The connection is off. The Date panel is still open.')
step(d, 5, 'Click "Last year".', '"Last year" is picked and the report tries to load last year.')
step(d, 6, ESC, 'The panel closes.', msg[0], 'The message is red text that starts at the left edge of the table, between the filter chips and the column headers. Right after it is a blue round arrow with a blue "Retry". The column headers still show, and nothing covers the chips or the headers.', msg[1], LOOK)
save(d, 'F-03, G-24', 'content', 'The look of the message is now checked too. The internet is turned off before "Last year" is clicked, because the report starts to load at that click.', pics_add=[IMG28+'g_load_failed.jpg'])

d = load(10008160)
was(d, 4, 'Click "Last year".', '"Last year" is picked.'); setexp(d, 4, '"Last year" is picked and the report starts to load last year.')
was(d, 5, ESC, 'The table shows last year.'); setexp(d, 5, 'The panel closes and the table shows last year.')
assert d['steps'][7].startswith('Scroll down through the lines')
d['exp'][7] += ['The message is small red text in the middle of the table, in a row of its own. To its right is a blue round arrow with a blue "Retry", with no box around them.', LOOK]
save(d, 'F-02, G-24', 'content', 'The look of the message is now checked too, against the design picture.', pics_add=[IMG28+'e_lines_failed.jpg'])

d = load(10006474)
sub(d['exp'][5], "The chips keep their places; only the Hours chip's width changes with its text.", 'Only the Hours chip changes width. The other chips may shift with it; they keep their order and their own width, and no chip overlaps another.')
save(d, 'F-04', 'wording', 'When the Hours chip gets narrower the chips beside it move with it, so "keep their places" was not true; order and no overlap are what counts.')

d = load(10006437)
sub(d['pre'], "'Page Access → Reports', 'Work orders → View mode → Full View', 'See Financial Data', 'Work orders → View' and 'Customers → View'", "'Page Access → Reports', 'Work orders → View' and 'Customers → View'")
L1 = '"TP-D-12 Line 1 Replace both hoses at the upper radiator pipe"'
sub(d['exp'][2], 'Each line row has no chevron and a blank Technician cell; its first text is the date in the Date column, newest first.',
    f'No line row has a chevron, and each shows its date in the Date column. The Technician cell is blank on {L1} and "TP-D-12 Line 2", and reads "Not clocked" on "TP-D-12 Line 3".')
sub(d['exp'][2], 'Labor Delta reads +0.25 in green on the first line and 0.00 in the normal text colour, with no sign, on the second.',
    f'Labor Delta reads +0.25 in green on {L1} and 0.00 in the normal text colour, with no sign, on "TP-D-12 Line 2".')
save(d, 'F-05, F-06, F-15', 'content', 'The third line is not clocked, so its Technician cell shows "Not clocked" and is not blank; the lines are now named instead of "first" and "second".')

d = load(10006458)
d['refs'] = 'SV-13755, SV-13758, S2-R5, S2-R6, S5-R8, S6-R6'
after(d['pre'], 'Use a desktop browser window', 'Prepare this case over two days, and do not run it on the first day of a month: yesterday would then fall outside "This month".',
      "Every clock record and Complete mark named below is made at about midday (12:00) test location time. Every day named below is the test location's own date, in its time zone.")
after(d['pre'], '"TP-D-31 Line 2" is marked Complete today.',
      'Have work order 3 for "TP-D-31 Customer" at this location with one approved line, "TP-D-31 Line 3": Estimated time 1.00 hours, labor $100.00 and no parts, with no technician assigned and nobody clocked into it, marked Complete today.',
      f'Have work order 4 for "TP-D-31 Customer" at this location with one approved line, "TP-D-31 Line 4": Estimated time 1.00 hours, labor $100.00 and no parts. TP-D-31 Dan clocked into it for exactly 1.00 hour yesterday {CLK}, and it was marked Complete yesterday.')
add(d, ESC, 'The panel closes.')
add(d, 'Click the chevron on the "Deleted technician" row.', '"TP-D-31 Line 2" (today) is listed above "TP-D-31 Line 4" (yesterday): newest first.', 'No line row has a chevron. The Technician cell reads "Not clocked" on "TP-D-31 Line 2" and is blank on "TP-D-31 Line 4".')
save(d, 'F-07, F-08', 'content', 'The test looks for an Unassigned row but never made one; it now does, and it also opens the Deleted technician row to check that its lines show newest first.')

d = load(10006468)
sub(d['pre'], "whose role has 'Page Access → Reports', 'Work orders → View mode → Full View', 'See Financial Data', 'Work orders → View' and 'Customers → View', at", "whose role has 'Page Access → Reports', at")
sub(d['exp'][1], 'Each long technician name stays on one line and covers no other text; it may use the empty cells beside it.', 'Each long technician name stays on one line, is cut with three dots where it does not fit in the Technician column, and covers no other text.')
save(d, 'F-09, F-15', 'content', 'The requirement asks for three dots on a technician name that is too long; the old result allowed it to run over the cells beside it.')

d = load(10006319)
sub(d['pre'], "'Page Access → Reports' and 'Work orders → View mode → Full View', at two locations, TP-S6-16 Location-A and TP-S6-16 Location-B.",
    "'Page Access → Reports', at two locations, \"TP-S6-16 Location-A North Side Truck and Trailer Service Center\" (a long name) and \"TP-S6-16 Location-B\". The first is the active location.")
sub(d['pre'], 'for that customer at TP-S6-16 Location-A with', 'for that customer at the active location with')
drop(d['pre'], 'Make sure both locations are selected on the Location chip')
step(d, 3, 'Click the Location chip.', 'The Location panel opens.')
step(d, 4, 'Click "Select all".', 'Both locations are selected.')
step(d, 5, ESC, 'The panel closes. The table has a Location column.')
was(d, 7, 'Hover the WO Line text of the line.')
add(d, 'Hover the technician name on the technician row.', 'The full technician name shows on hover.')
add(d, 'Hover the Location text of the line.', 'The full location name shows on hover.')
save(d, 'F-10', 'content', 'A cut technician name and a cut location name must also show in full when you point at them. Choosing both locations is now a step, because the report opens on the active location only.')

d = load(10006370)
was(d, 2, R2); d['exp'][1].append("On screen, TP-S8-14 Ana's ELR reads $1,000.00/hr, with a comma (1,500.00 ÷ 1.50).")
d['refs'] = 'SV-13761, S8-R15, COL-ELR'
save(d, 'F-13', 'content', 'No test looked at an ELR of $1,000.00 or more on screen, where the comma must show.')

d = load(10006456)
d['exp'][6].append('The double chevron in the column header row is a paler blue than when the table has rows.')
save(d, 'F-14', 'content', 'The design draws the open-all double chevron paler when there is nothing to open; no test looked at it.')

d = load(10006461)
sub(d['pre'], 'in dark mode.', DARK)
sub(d['pre'], "'Page Access → Reports', 'Work orders → View mode → Full View', 'See Financial Data', 'Work orders → View' and 'Customers → View'", "'Page Access → Reports', 'Work orders → View' and 'Customers → View'")
save(d, 'A-32, F-15', 'wording', 'Says where dark mode is switched on, and asks only for the permissions the steps need.')
d = load(10006481)
sub(d['pre'], "'Page Access → Reports', 'Work orders → View mode → Full View', 'See Financial Data', 'Work orders → View' and 'Customers → View', at", "'Page Access → Reports', at")
save(d, 'F-15', 'wording', 'Asks only for the permission the steps need.')

# ---------------------------------------------------------------- NEW TESTS
SIGN = "Sign in as a user whose role has 'Page Access → Reports', at the test location."
k = 'TP-S2-21'
new('S2-21', 'S2', 'Jobs counts a work order once even when it has two lines', 'SV-13755, COL-JOBS',
 [SIGN, WIN, STATE, tech([k+' Ana']), f'Have a customer named "{k} Customer".',
  f'Have work order 1 for "{k} Customer" at this location with two approved lines, "{k} Line 1" and "{k} Line 2", each Estimated time 1.00 hours, labor $100.00 and no parts.',
  f'Have work order 2 for "{k} Customer" at this location with one approved line, "{k} Line 3": Estimated time 1.00 hours, labor $100.00 and no parts.',
  f'{k} Ana clocked into each of the three lines for exactly 1.00 hour today {CLKN}.', 'All three lines are marked Complete today.'],
 [(R1, MENU), (R2, OPENS), ('Click Column Selection.', 'The Column Selection list opens.'), ('Turn on Jobs.', 'Jobs is checked.'),
  (ESC, f"{k} Ana's Jobs reads 2, not 3: two of her three lines are on the same work order.", f"{k} Ana's Estimated Hrs reads 3.00 (1.00 + 1.00 + 1.00), so all three lines are counted.")],
 'A-04', 'Every test with a Jobs figure had one line per work order, so counting lines instead of work orders would not be noticed.')

k = 'TP-S2-22'
new('S2-22', 'S2', 'Labor, parts and rates show without See Financial Data', 'SV-13755, KD-PERM, COL-LAB, COL-PARTS, COL-ELR',
 ["Sign in as a user whose role has 'Page Access → Reports' but not 'See Financial Data' and not 'Invoicing & payments → View', at the test location.", WIN, STATE, tech([k+' Ana']), f'Have a customer named "{k} Customer".',
  f'Have a labor rate named "{k} Rate-A" at $100.00 per hour at this location.',
  f'Have work order 1 for "{k} Customer" at this location with one approved line, "{k} Line 1", on labor rate {k} Rate-A: Estimated time 1.00 hours, labor $100.00 and parts $20.00.',
  f'{k} Ana clocked into "{k} Line 1" for exactly 1.00 hour today {CLK}.', f'"{k} Line 1" is marked Complete today.'],
 [(R1, MENU), (R2, OPENS, f'The {k} Ana row reads ELR $100.00/hr, Labor Earned $100.00, Parts Earned $20.00 and Subtotal $120.00.'),
  ('Click Column Selection.', 'The Column Selection list opens.'), ('Turn on Billed Labor Rate.', 'Billed Labor Rate is checked.'), (ESC, 'The Billed Labor Rate column shows.'),
  (f'Click the chevron on the {k} Ana row.', f'"{k} Line 1" reads ELR $100.00/hr, Billed Labor Rate $100.00, Labor Earned $100.00, Parts Earned $20.00 and Subtotal $120.00.')],
 'A-06', 'Everyone who can open the report must see its money columns; no test failed if they were hidden from a user without See Financial Data.')

new('S2-23', 'S2', 'Clocked Hrs of 1,000 or more show no thousands separator', 'SV-13755, COL-CLK',
 [SIGN, WIN, STATE, 'Use a location where at least one technician clocked more than 1,000 hours last year (for example South Dallas Service Center). No data has to be made.'],
 [(R1, MENU), (R2, OPENS), ('Click the Date chip.', 'The Date panel opens.'),
  ('Click "Last year".', 'The report shows last year.', 'Every Clocked Hrs figure of 1,000 or more, on the technician rows and on the Totals row, has two decimals and no comma: for example 1666.71, not 1,666.71.')],
 'A-22', 'Only Estimated Hrs was tried above 1,000; Clocked Hrs is a separate column and must have no comma either.')

k = 'TP-S2-24'
new('S2-24', 'S2', 'Opened again from the menu, every filter is back on its default', 'SV-13755, SV-13760, S2-R1, S7-R22',
 [f"Sign in as a user whose role has 'Page Access → Reports' and 'Work orders → View mode → Full View', at two locations, {k} Location-A and {k} Location-B.", f'{k} Location-A is the active location.', WIN, STATE,
  f'Have a technician "{k} Ana": active staff member at {k} Location-A with Time Clock on.', f'Have a customer named "{k} Customer".',
  f'Have work order 1 for "{k} Customer" at {k} Location-A with one approved line, "{k} Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.',
  f'{k} Ana clocked into "{k} Line 1" for exactly 1.00 hour today {CLK}.', f'"{k} Line 1" is marked Complete today.'],
 [(R1, MENU), (R2, OPENS, f'The {k} Ana row shows.'), ('Click the Hours chip.', 'The Hours panel opens.'), ('Click "Tech time".', 'Hours reads Tech time.'),
  ('Click the Lines chip.', 'The Lines panel opens.'), ('Click "Clocked lines only".', 'Lines reads Clocked lines only.'),
  ('Click the Location chip.', 'The Location panel opens.'), ('Click "Select all".', 'Both locations are selected.'), (ESC, 'The panel closes.'),
  ('Click the Technician chip.', 'The Technician panel opens.'), ('Click "Select all" to untick every technician.', 'No technician is selected.'), (ESC, 'The panel closes. No technician row shows.'),
  ('Click the Labor Rate chip.', 'The Labor Rate panel opens.'), ('Click "Select all" to untick every labor rate.', 'No labor rate is selected.'), (ESC, 'The panel closes.'),
  ('Click the Date chip.', 'The Date panel opens.'), ('Click "Last month".', 'Date reads Last month.'),
  ('Open Work Orders from the top menu.', 'Work Orders opens.'), (R1, MENU),
  (R2, 'The chips read "Date: This month", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians" and "Labor Rate: All labor rates". The Location chip shows only the active location.', f'The {k} Ana row shows again.')],
 'A-16', 'After changing filters, only the date was shown to go back when the report is opened again; a filter left on would silently give wrong figures.')

k = 'TP-S3-20'
new('S3-20', 'S3', 'A work order reversed and invoiced again counts only the new invoice', 'SV-13756, S3-R11, S3-R12, S3-R6',
 [SIGN, WIN, STATE, tech([k+' Ana']), f'Have a customer named "{k} Customer".',
  f'Have work order 1 for "{k} Customer" at this location with one approved line, "{k} Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.',
  f'{k} Ana clocked into "{k} Line 1" for exactly 1.00 hour today {CLK}.', f'"{k} Line 1" was marked Complete and work order 1 was invoiced today.',
  "That invoice was then reversed (Reverse in the invoice's three-dot menu).",
  f'After the reversal, "{k} Line 1" was set back to Authorized, its labor was changed to $160.00, it was marked Complete again, and work order 1 was invoiced again, all today.'],
 [(R1, MENU), (R2, OPENS, f'{k} Ana reads Estimated Hrs 1.00 and Labor Earned $160.00.'),
  ('Click the Invoiced tab.', f'{k} Ana reads Estimated Hrs 1.00 and Labor Invoiced $160.00, not $100.00 (the reversed invoice) and not $260.00 (both).'),
  (f'Click the chevron on the {k} Ana row.', f'"{k} Line 1" is listed once, with Labor Invoiced $160.00.')],
 'A-05', 'Reversing an invoice, correcting it and invoicing again is everyday work, and no test showed that only the new invoice counts.')

k = 'TP-INV-12'
new('INV-12', 'INV', 'Labor Delta matches Sales By Customer for the same work', 'SV-12778, REL-SBC, COL-LD',
 [SIGN, WIN, STATE, 'Open both reports in one sitting, as this same user at this same location, with the same browser time zone and the same dates, and screenshot both.', tech([k+' Ana']), f'Have a customer named "{k} Customer", used for nothing else.',
  f'Have work order 1 for "{k} Customer" at this location with two approved lines: "{k} Line 1" (Estimated time 3.00 hours, labor $300.00, no parts) and "{k} Line 2" (Estimated time 1.00 hours, labor $100.00, no parts).',
  f'{k} Ana clocked into "{k} Line 1" for exactly 2.50 hours today {CLK}.', f'"{k} Line 2" is assigned to {k} Ana and nobody clocked it.', 'Both lines are marked Complete today, and work order 1 is invoiced today (status Invoiced).'],
 [(R1, MENU), (R2, OPENS), ('Click the Invoiced tab.', f"{k} Ana's Labor Delta reads +1.50 (Estimated Hrs 4.00 - Clocked Hrs 2.50)."),
  (R1, MENU), ('Click Sales By Customer.', 'Sales By Customer opens.'), ('Set its date to "This month".', f'The "{k} Customer" row reads Labor Delta +1.50, the same as {k} Ana on Technician Production.')],
 'A-07', 'Both reports must work out Labor Delta the same way, lines nobody clocked included; no test compared them.')

k = 'TP-D-105'
new('D-105', 'D', 'Design: The Location chip shows how many locations are ticked', 'SV-13758, S5-R1, S5-R19',
 [f'Sign in as a user whose role has \'Page Access → Reports\', at three locations, "{k} Location-A", "{k} Location-B" and "{k} Location-C". {k} Location-A is the active location.', WIN, STATE],
 [(R1, MENU), (R2, OPENS), ('Click the Location chip.', f'The Location panel opens with only {k} Location-A ticked.'),
  (f'Tick {k} Location-B.', f'{k} Location-A and {k} Location-B are ticked; {k} Location-C is not.'), (ESC, 'The chip reads "Location: 2 locations".')],
 'F-12', 'The design shows the number of locations in the chip when some but not all are ticked; no test looked at it.', [IMG+'c_loc.png'])

new('D-106', 'D', 'Design: Three blue dots show under a technician while the lines load', 'SV-13759, S6-R18',
 ["Sign in as a user whose role has 'Page Access → Reports', at a location with about a year of work last year (for example South Dallas Service Center), so the lines take a few seconds to load.", WIN, STATE, 'Be ready to take a screenshot.'],
 [(R1, MENU), (R2, OPENS), ('Click the Date chip.', 'The Date panel opens.'), ('Click "Last year".', 'The report shows last year.'), (ESC, 'The panel closes.'),
  ('Click the double chevron in the column header row.', 'Every technician opens.'),
  ('Take a screenshot at once, before any lines show.', 'Under each opened technician on screen, three blue dots show side by side in a row of their own, in the middle of the table.', 'The technician rows, the filter chips and the Totals row still show.'),
  ('Click the three dots at the top right of the report while blue dots still show.', 'The download menu opens: the report can still be used.'),
  ('Press Escape to close the menu.', 'The menu closes.'), ('Wait until the lines of the first technician show.', 'The blue dots under that technician are gone.')],
 'F-01', 'The design now shows what the loading sign looks like and that the report stays usable meanwhile; no test looked at either.', [IMG28+'e_lines_loading.jpg', IMG+'e_all.png'])

# ---------------------------------------------------------------- REJECTED
REJECTED += [
 dict(finding='A-23 (Shop Efficiency half, 10006424)', reason='Shop Efficiency shows one Totals row for the whole location, so one technician\'s clocked hours cannot be read there; other people clocking the same day would give false failures. Sales By Customer shows no estimated hours either: its Labor Delta is covered by the new INV-12.'),
 dict(finding='A-27 (reason and advisor made for the test)', reason='Advisor Analysis has one row per invoice (seen in our staging picture of 28 Dec), not one figure per advisor, so no special advisor is needed. Only the row, the date step and the wording are corrected.'),
 dict(finding='A-16 as a change of 10006354', reason='Drafted as a separate new test (S2-24): the finding allows it, S7-25 keeps its result and stays about what is remembered.'),
 dict(finding='F-02 / N-2 and F-03 / N-3 as new tests', reason='Decided by the lead: the look is added to 10008149, 10008160 and 10008150.'),
 dict(finding='F-11 in 10006440 (D-15)', reason='Same gap as A-25: checked once, on the technician row and on the line, in 10008061 (S2-20).'),
 dict(finding='F-12, taking c_loc.png off 10006455 (D-49)', reason='No text changes and I may not touch attached pictures. For the lead: that test expects "All locations" while its picture c_loc.png shows "2 locations".'),
 dict(finding='F-04, exact wording', reason='At 1,700 px the chips may stand at the right end of the tab row, so the chips before Hours may move instead of those after it. The drafted sentence holds either way.'),
]

# ---------------------------------------------------------------- CHECKS
if __name__ == '__main__':
    bad = []
    def chk(k, t):
        if len(t['steps']) != len(t['exp']): bad.append((k, 'steps/results'))
        if any(not e or any(not x.strip() for x in e) for e in t['exp']): bad.append((k, 'empty result'))
        if len(t['title']) > 80 or ';' in t['title']: bad.append((k, 'title', len(t['title'])))
        if t['key'].startswith('D-') and not t['title'].startswith('Design: '): bad.append((k, 'design title'))
        for x in t['pre']+t['steps']+[y for e in t['exp'] for y in e]:
            if 'Blocked' in x: bad.append((k, 'Blocked', x))
            if re.search(r'\bC\d{5,}|\b1000\d{4}\b|\bPRD\b', x): bad.append((k, 'number', x))
            for m in re.findall(r'TP-((?:S\d+|INV|D)-\d+)', x):
                if re.sub(r'-0+','-',m) != re.sub(r'-0+','-',t['key']): bad.append((k, 'other test name', x))
        for s in t['steps']:
            if re.search(r'\b(and|then) (click|press|tick|untick|open|type|select|scroll)\b', s) and 'stopwatch' not in s: bad.append((k, 'two actions', s))
            if re.search(r'leave only', s): bad.append((k, 'leave only', s))
        assert t['tail'][-1].startswith('AUTOMATION: ')
    for i, t in E.items():
        chk(i, t); o = load(i); assert i not in (10008171, 10008172, 10008173)
        assert t['pics'] == o['pics']
        if all(t[f] == o[f] for f in ('title', 'pre', 'steps', 'exp')): bad.append((i, 'no change'))
        if t['kind'] == 'wording' and t['tail'] != o['tail']: bad.append((i, 'tail'))
        if t['kind'] == 'content' and any('Last checked against' in x for x in t['tail']): bad.append((i, 'tail'))
        for p in t.get('pics_add', []): assert os.path.exists(ROOT+p), p
        dump(t)
    for t in N:
        chk(t['key'], t); assert t['key'] not in KEY.values(), t['key']
        for p in t['pics']: assert os.path.exists(ROOT+p), p
    titles = [t['title'] for t in N] + [E[i]['title'] if i in E else load(i)['title'] for i in LIVE]
    bad += [('dup title', x) for x in {x for x in titles if titles.count(x) > 1}]
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'drafts-W1.json')
    json.dump(dict(edits={str(k): v for k, v in E.items()}, new=N, rejected=REJECTED), open(out, 'w'), ensure_ascii=False, indent=1)
    from collections import Counter
    print(Counter(t['kind'] for t in E.values()), 'new', len(N), 'rejected', len(REJECTED)); print('problems:', bad)
