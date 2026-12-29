"""Refreshes the build verification list after the folder moves of 29 Dec: five tabs, same look as the first list."""
import openpyxl, json, copy
from openpyxl.styles import Font, PatternFill, Alignment
D = '/home/user/Manual-test-Cases/build/technician-production/'
src = openpyxl.load_workbook(D + 'tms-2026-12-29/Technician-Production-tests-to-verify-2026-12-29.xlsx')
snap = json.load(open(D + 'tms-2026-12-29b/snap-after.json'))['cases']
sec = lambda link: snap[link.split('/cases/')[1]]['section_id']
NIGHT, HOLD, STG = 10000266, 10000267, 10000232
rows = {ws.title[0]: [list(r)[1:] for r in ws.iter_rows(min_row=2, values_only=True) if r[1]] for ws in src}
never = [r for r in rows['1'] if sec(r[1]) != NIGHT]; again = [r for r in rows['2'] if sec(r[1]) != NIGHT]
night = [[r[0], r[1], 'Never run' if k == '1' else 'Run again: ' + r[2]] for k in '12' for r in rows[k] if sec(r[1]) == NIGHT]
hold = [r for r in rows['3'] if sec(r[1]) == HOLD]; stg = [r for r in rows['3'] if sec(r[1]) == STG]
hold += [[snap[i]['title'], 'https://tms.shopview.com/cases/' + i, 'Failed: after the fix of SV-15130 is on the test site'] for i in ('10008394', '10008395')]
assert len(rows['3']) == len(stg) + len(hold) - 2
tabs = [('1 Never run', never, 'Note'), ('2 Run again', again, 'What changed since it passed'), ('3 Set up the day before', night, 'Why it is on the list'), ('4 On hold', hold, 'When'), ('5 On staging', stg, 'When')]
wb = openpyxl.Workbook(); wb.remove(wb.active)
for name, rs, last in tabs:
    ws = wb.create_sheet('%s (%d)' % (name, len(rs))); ws.append(['No.', 'Test', 'Link', last])
    for n, r in enumerate(rs, 1): ws.append([n] + r); ws.cell(n + 1, 3).hyperlink = r[1]; ws.cell(n + 1, 3).font = Font(color='0563C1', underline='single')
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3864')
    for col, w in zip('ABCD', (6, 78, 42, 95)): ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'A2'
wb.save(D + 'tms-2026-12-29b/Technician-Production-tests-to-verify-2026-12-29b.xlsx')
g = 'https://github.com/bilalmuzamil-sketch/manual-test-cases/blob/claude/slack-session-setup-7v5itm/build/technician-production/tms-2026-12-29b/Technician-Production-tests-to-verify-2026-12-29b.xlsx'
L = lambda rs: '\n'.join('%d. %s: %s' % (n, r[0], r[1]) for n, r in enumerate(rs, 1))
open(D + 'tms-2026-12-29b/MESSAGE-FOR-BUILD-VERIFICATION.md', 'w').write(f'''Technician Production (Sales by Technician): tests to build verify, 29 December 2026. This list replaces every earlier one.

Test site: https://sv13755.qa.shopview.com
Test run: https://tms.shopview.com/runs/90 (443 tests)
The same list in Excel, with what changed in each test: {g}

A. Run now: {len(never)} tests that were never run
{L(never)}

B. Run again now: {len(again)} tests whose content changed after they passed
{L(again)}

C. Set up one day, run the next: {len(night)} tests, in the folder "Prepare the day before - needs a wait past midnight". Both days must be in the same month: set them up by December 30 and run them by December 31, or start again in January (not across the month change).
{L(night)}

D. Do not run yet
- {len(hold)} tests in the folder "On hold - waiting for the developer".
- {len(stg)} tests in the folder "To be Run On Staging": only once Technician Production is on staging.
''')
print([(t[0], len(t[1])) for t in tabs])
