"""Excel list for the build verification of the 28 Dec 2026 full source check."""
import json,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
H=os.path.dirname(os.path.abspath(__file__)); M=json.load(open(H+'/../source-check-2026-12-28d/MERGED.json')); W=json.load(open(H+'/result.json'))
it={i['case_id']:i for i in json.load(open(H+'/run90-just-before.json'))}; S=lambda d:any('on staging' in p for p in d['pre'][:3])
U='https://tms.shopview.com/cases/%d'; again=[(int(k),v) for k,v in M['edits'].items() if v['kind']=='content' and it.get(int(k),{}).get('current_status')==1]
N=[(W['created'][d['key']],d) for d in M['new']]; new=[(i,d) for i,d in N if d['tail'][-1]=='AUTOMATION: READY']; later=[(i,d) for i,d in N if d['tail'][-1]!='AUTOMATION: READY']
print(len(again),len(new),len(later),'staging among them:',[i for i,d in again+new if S(d)])
two=[(int(k),v) for k,v in M['edits'].items() if k in('10006205','10008406')]
wait=[(int(k),v) for k,v in M['edits'].items() if it.get(int(k),{}).get('current_status')==3 and int(k) not in(10006205,10008406)]
def why(d):
    s=d['tail'][-1].replace('AUTOMATION: ','')
    if S(d): return 'After the report is on staging'
    if 'PO (question' in s: return 'Waits for Chris: '+s.split('(')[1].strip(')')+' on "Sales by Technician questions"'
    if 'version' in s: return 'After the change for reopened lines (S4-E5c) is on the test site'
    return 'Needs a record that cannot be made on the screens yet (a fee on the labor of a whole work order)'
wb=Workbook(); wb.remove(wb.active)
def sheet(name,rows,last):
    ws=wb.create_sheet(name); ws.append(['No.','Test','Link',last])
    for n,(i,d,x) in enumerate(rows,1):
        ws.append([n,d['title'],U%i,x]); c=ws.cell(ws.max_row,3); c.hyperlink=U%i; c.font=Font(color='0563C1',underline='single')
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78')
    for w,k in zip((6,78,40,95),'ABCD'): ws.column_dimensions[k].width=w
    for r in ws.iter_rows(min_row=1):
        for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
sheet(f'1 Run again ({len(again)})',[(i,d,d['why']) for i,d in sorted(again,key=lambda x:x[0])],'What changed')
fresh=[(i,d,'New test') for i,d in new]+[(i,d,'Existing test, no result yet') for i,d in two]+[(10008407,{'title':'A new shop sees the My Timesheets summary card with no setting to turn on'},'Existing test, no result yet')]
sheet(f'2 Never run ({len(fresh)})',fresh,'Note'); lt=[(i,d,why(d)) for i,d in later+wait]+[(10008164,{'title':it[10008164]['title']},'After the report is on staging')]
sheet(f'3 Not yet ({len(lt)})',lt,'When'); wb.save(H+'/Sales-by-Technician-tests-to-verify-2026-12-28.xlsx')
import collections; print(len(again),len(fresh),len(lt),collections.Counter(x for *_,x in lt)); print([ (i,d['why'][:160]) for i,d in again][:6]); print([i for i,d in again if len(d['why'])<15])
