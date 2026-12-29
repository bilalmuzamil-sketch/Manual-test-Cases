"""Readiness list after the 13 changes of 29 Dec 2026 (starts from the 29c list). Every test of run 90 with a status that still needs work is on it exactly once."""
import openpyxl, json
from openpyxl.styles import Font, PatternFill, Alignment
D='/home/user/Manual-test-Cases/build/technician-production/'; O=D+'tms-2026-12-29d/'; NAME='Technician-Production-readiness-2026-12-29-updated.xlsx'; U='https://tms.shopview.com/cases/'
src=openpyxl.load_workbook(D+'tms-2026-12-29c/Technician-Production-readiness-2026-12-29.xlsx'); R=[[list(r)[1:] for r in ws.iter_rows(min_row=2,values_only=True) if r[1]] for ws in src]
never,again,night,no=R; cid=lambda r:int(r[1].split('/cases/')[1]); by={cid(r):r for r in no}
NEVER={10008596:'No result yet. New today: its record is on the test site now, work order S13755-20874 at TP S4',10008149:'No result yet. New today: runs on the test site at South Dallas Service Center',10008150:'No result yet. New today: runs on the test site at South Dallas Service Center',10008160:'No result yet. New today: runs on the test site at South Dallas Service Center',10008396:'No result yet. New today: runs on the test site at South Dallas Service Center',10008587:'No result yet. New today: runs on the test site at Fort Worth Fleet Center, work order S3-11305',10008604:'No result yet. New today: its set-up no longer waits for a weekend'}
AGAIN={10006298:'Its content changed after it passed, and its set-up no longer waits for another month',10006378:'Its clicks changed after it passed. Bilal said on 29 December that it may be run now, so its first set-up line (discuss with Bilal first) is settled. Uses Test-SV-13755 Location C: do not add or delete anything there'}
never+=[by[i][:2]+[n] for i,n in NEVER.items()]; again+=[by[i][:2]+[n] for i,n in AGAIN.items()]
G=[((10008099,10008100),'Needs a clock entry of more than a day from before ShopView kept the "Forgotten" mark. It exists only on staging.'),((10008158,10008164),'The requirements say these 10-second limits are measured on staging, not on the test site.'),
 ((10008165,10008166,10008167,10008168,10008403),'Needs a technician deleted before this report arrived. Those records are ready on staging; the test site already has the report, so they cannot be made there.')]
W={i:t for g,t in G for i in g}; BA='Compares the same screen before and after the report arrives. The "before" pictures are taken; the "after" exists only once the report is on staging.'
left=[r for r in no if cid(r) not in NEVER and cid(r) not in AGAIN]
for r in left:
    if r[2]=='Staging': r[3]=W.get(cid(r),BA)
dev=[r for r in left if r[2]=='Developer']; stg=[r for r in left if r[2]=='Staging']; assert len(dev)+len(stg)==len(left)
s=json.load(open(O+'snap-after.json')); sec={int(k):v['section_id'] for k,v in s['cases'].items()}
assert {cid(r) for r in stg}=={i for i,x in sec.items() if x==10000232} and {cid(r) for r in dev}=={i for i,x in sec.items() if x==10000267}
allid=[cid(r) for r in never+again+night+left]; assert len(allid)==len(set(allid))
unt={v['case'] for v in s['items'].values() if not v['latest']}; print('no result but not on the list:',unt-set(allid)); print(len(never),len(again),len(night),len(dev),len(stg))
wb=openpyxl.Workbook(); wb.remove(wb.active)
for name,rs,last in [('1 Run now, never run',never,['Note']),('2 Run now, run again',again,['What changed since it passed']),('3 Set up the day before',night,['Why it is on the list']),('4 Not ready and why',left,['Waiting for','Why it is not ready'])]:
    ws=wb.create_sheet('%s (%d)'%(name,len(rs))); ws.append(['No.','Test','Link']+last)
    for n,r in enumerate(rs,1): ws.append([n]+r); ws.cell(n+1,3).hyperlink=r[1]; ws.cell(n+1,3).font=Font(color='0563C1',underline='single')
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3864')
    for col,w in zip('ABCDE',(6,78,42,95) if len(last)==1 else (6,78,42,18,95)): ws.column_dimensions[col].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2'
wb.save(O+NAME)
g='https://github.com/bilalmuzamil-sketch/manual-test-cases/blob/claude/slack-session-setup-7v5itm/build/technician-production/tms-2026-12-29d/'+NAME
L=lambda rs:'\n'.join('%d. %s: %s'%(n,r[0],r[1]) for n,r in enumerate(rs,1)); new=[r for r in never+again if cid(r) in NEVER or cid(r) in AGAIN]
open(O+'MESSAGE-FOR-BUILD-VERIFICATION.md','w').write(f'''Technician Production (Sales by Technician): tests to build verify, 29 December 2026. This list replaces every earlier one.

Test site: https://sv13755.qa.shopview.com
Test run: https://tms.shopview.com/runs/90 (444 tests)
The same list in Excel, with what changed in each test and why a test is not ready: {g}

If you already started from the earlier list of today: only these {len(new)} are new.
{L(new)}

A. Run now: {len(never)} tests that were never run
{L(never)}

B. Run again now: {len(again)} tests whose content changed after they passed
{L(again)}

C. Set up one day, run the next: {len(night)} tests, in the folder "Prepare the day before - needs a wait past midnight". Both days must be in the same month: set them up by December 30 and run them by December 31, or start again in January (not across the month change).
{L(night)}

D. Do not run yet: {len(left)} tests
- {len(dev)} tests in the folder "On hold - waiting for the developer".
- {len(stg)} tests in the folder "To be Run On Staging": only once Technician Production is on staging.

Do not change or add to: work order S13755-20874 (TP S4), work order S3-11305 (Fort Worth Fleet Center), and anything at Test-SV-13755 Location C.
''')
