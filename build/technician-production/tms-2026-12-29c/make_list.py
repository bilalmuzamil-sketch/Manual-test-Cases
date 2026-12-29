"""Readiness for build verification, 29 Dec 2026: what can be run now, what needs a day before, what is not ready and why."""
import openpyxl, json
from openpyxl.styles import Font, PatternFill, Alignment
D='/home/user/Manual-test-Cases/build/technician-production/'; O=D+'tms-2026-12-29c/'; NAME='Technician-Production-readiness-2026-12-29.xlsx'; U='https://tms.shopview.com/cases/'
src=openpyxl.load_workbook(D+'tms-2026-12-29b/Technician-Production-tests-to-verify-2026-12-29b.xlsx')
R={ws.title[0]:[list(r)[1:] for r in ws.iter_rows(min_row=2,values_only=True) if r[1]] for ws in src}
WORD={'10008604':'Its set-up says to prepare it over a weekend. That is not needed: the date can be typed in Invoice Date. Ready once those lines are corrected.',
 '10006298':'Its set-up says to prepare it in the month before you run it. That is not needed: the date can be typed in Invoice Date. Ready once those lines are corrected.',
 '10006378':'It is in the folder "Run at the end - discuss with Bilal first". Its clicks changed after it passed, so it must be run again once Bilal says so.'}
cid=lambda r:r[1].split('/cases/')[1]
never=[r for r in R['1'] if cid(r) not in WORD]; again=[r for r in R['2'] if cid(r) not in WORD]; night=R['3']
for r in R['4']: r[2]=r[2].replace('After Chris says','After Nikola says')
stg=R['5']+[['The Part Sales list shows the same prices once the feature is on staging',U+'10008667',R['5'][0][2]]]
no=[[r[0],r[1],'Set-up wording' if cid(r)!='10006378' else "Bilal's word",WORD[cid(r)]] for r in R['1']+R['2'] if cid(r) in WORD]
no+=[[r[0],r[1],'Developer',r[2]] for r in R['4']]+[[r[0],r[1],'Staging',r[2]] for r in stg]
assert (len(never),len(again),len(night),len(no))==(48,64,9,54),(len(never),len(again),len(night),len(no))
wb=openpyxl.Workbook(); wb.remove(wb.active)
for name,rs,last in [('1 Run now, never run',never,['Note']),('2 Run now, run again',again,['What changed since it passed']),('3 Set up the day before',night,['Why it is on the list']),('4 Not ready and why',no,['Waiting for','Why it is not ready'])]:
    ws=wb.create_sheet('%s (%d)'%(name,len(rs))); ws.append(['No.','Test','Link']+last)
    for n,r in enumerate(rs,1): ws.append([n]+r); ws.cell(n+1,3).hyperlink=r[1]; ws.cell(n+1,3).font=Font(color='0563C1',underline='single')
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3864')
    for col,w in zip('ABCDE',(6,78,42,95) if len(last)==1 else (6,78,42,18,95)): ws.column_dimensions[col].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2'
wb.save(O+NAME)
g='https://github.com/bilalmuzamil-sketch/manual-test-cases/blob/claude/slack-session-setup-7v5itm/build/technician-production/tms-2026-12-29c/'+NAME
L=lambda rs:'\n'.join('%d. %s: %s'%(n,r[0],r[1]) for n,r in enumerate(rs,1))
open(O+'MESSAGE-FOR-BUILD-VERIFICATION.md','w').write(f'''Technician Production (Sales by Technician): tests to build verify, 29 December 2026. This list replaces every earlier one.

Test site: https://sv13755.qa.shopview.com
Test run: https://tms.shopview.com/runs/90 (444 tests)
The same list in Excel, with what changed in each test and why a test is not ready: {g}

A. Run now: {len(never)} tests that were never run
{L(never)}

B. Run again now: {len(again)} tests whose content changed after they passed
{L(again)}

C. Set up one day, run the next: {len(night)} tests, in the folder "Prepare the day before - needs a wait past midnight". Both days must be in the same month: set them up by December 30 and run them by December 31, or start again in January (not across the month change).
{L(night)}

D. Do not run yet: {len(no)} tests
- {len(R['4'])} tests in the folder "On hold - waiting for the developer".
- {len(stg)} tests in the folder "To be Run On Staging": only once Technician Production is on staging.
{chr(10).join('- %s: %s (%s)'%(r[0],r[1],r[3]) for r in no[:3])}

Two tests in list A still end with "Not available on Build to test Yet". Run them: what they needed is on the test site now ({U}10008406 and {U}10008407).
''')
for r in no: print(r[2],'|',r[1][-8:],r[0][:70],'|',r[3][:200])
