"""List for build verification (Excel + message) and the run 90 description. QA lead, 29 Dec 2026."""
import json,sys,re,html
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
t=TMS(log_path='ops-write.jsonl');U='https://tms.shopview.com/cases/%d'
R={r['id']:r for r in json.load(open('version-compare.json'))};m=json.load(open('../source-check-2026-12-28d/MERGED.json'))['edits']
again=sorted((r['id'],r['title'],m[str(r['id'])]['why']) for r in R.values() if r['status']==1 and m.get(str(r['id']),{}).get('kind')=='content')
un=[r for r in R.values() if r['status']==3];now=[r for r in un if r['marker'].startswith('AUTOMATION: READY') or r['id'] in (10008406,10008407)]
def when(r):
    if 'on staging' in r['pre'][:400]: return 'After the report is on staging'
    if 'question 39' in r['marker']: return 'After Chris says the long dash is on the test site'
    if 'version that has this change' in r['marker']: return 'After the change for reopened lines (S4-E5c) is on the test site'
    if r['id']==10008596: return 'Needs a record that cannot be made on the screens (a labor fee on a whole work order)'
    sys.exit('no reason %s'%r['id'])
later=sorted(((r['id'],r['title'],when(r)) for r in un if r not in now),key=lambda x:(x[2],x[0]));now=sorted((r['id'],r['title'],'No result yet') for r in now)
assert (len(again),len(now),len(later))==(70,54,48),(len(again),len(now),len(later))
wb=Workbook();wb.remove(wb.active)
for name,rows,last in ((f'1 Never run ({len(now)})',now,'Note'),(f'2 Run again ({len(again)})',again,'What changed since it passed'),(f'3 Not yet ({len(later)})',later,'When')):
    ws=wb.create_sheet(name);ws.append(['No.','Test','Link',last])
    for n,(i,ti,x) in enumerate(rows,1):
        ws.append([n,ti,U%i,x]);c=ws.cell(ws.max_row,3);c.hyperlink=U%i;c.font=Font(color='0563C1',underline='single')
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='1F4E78')
    for w,k in zip((6,78,40,95),'ABCD'): ws.column_dimensions[k].width=w
    for r in ws.iter_rows():
        for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
X='Technician-Production-tests-to-verify-2026-12-29.xlsx';wb.save(X)
L=lambda rows:'\n'.join(f'{n}. {ti}: {U%i}' for n,(i,ti,_) in enumerate(rows,1))
open('MESSAGE-FOR-BUILD-VERIFICATION.md','w').write(f'''Technician Production (Sales by Technician): tests to build verify, 29 December 2026. This list replaces the two lists of 28 December.

Test site: https://sv13755.qa.shopview.com
Test run: https://tms.shopview.com/runs/90 (443 tests)
The same list in Excel, with what changed in each test: https://github.com/bilalmuzamil-sketch/manual-test-cases/blob/claude/slack-session-setup-7v5itm/build/technician-production/tms-2026-12-29/{X}

Run now: {len(now)} tests that were never run
{L(now)}

Run again now: {len(again)} tests whose content changed after they passed
{L(again)}

Not yet: {len(later)} tests, see the third tab of the Excel file. 39 wait for the report to be on staging, 7 for the change for reopened lines, 1 for the long dash (https://tms.shopview.com/cases/10008651) and 1 for a record that cannot be made on the screens (https://tms.shopview.com/cases/10008596).

The two Failed tests stay Failed until SV-15130 is fixed.
''')
import collections;print(collections.Counter(x[2] for x in later))
if '--apply' in sys.argv:
    d='<p>Owner: Bilal Muzamil. Tests for the Technician Production report (Sales By Technician), current with the requirements version 44 of 28 Dec 2026, technical plan version 11 and the design, checked on 29 Dec 2026.</p><p>9 tests are on hold: 7 wait for the change for reopened lines (S4-E5c), 1 for the long dash of a fixed-price line, 1 for a record that cannot be made on the screens. 39 tests are run after the report is on staging; use the records and pictures each test names and do not change those records.</p><p>C10008394 and C10008395 fail until SV-15130 is fixed. The Skipped tests are retired.</p><p>C10006255, C10006269, C10006303 and C10006326 use records that are already on the test site (each test names them; do not change them).</p><p>4 tests of the suite are not in this run, because automated tests cover them (C10006237, C10006263, C10008058, C10008064).</p>'
    b=t.call('GET','/runs/90')[1];b=b.get('data',b);json.dump(b,open('run90-before.json','w'))
    print('run',t.call('PATCH','/runs/90',{'description':d})[0]);a=t.call('GET','/runs/90')[1];a=a.get('data',a)
    print('other fields changed',[k for k in b if k not in('description','updated_at') and b[k]!=a.get(k)]);print(re.sub('<[^>]+>',' ',a['description'])[:200])
    s=t.call('GET','/sections/10000216')[1];print(s.get('data',s)['description'][:60])
