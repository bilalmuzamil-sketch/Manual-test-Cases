"""The list for the QA lead as an Excel file, from LIST.json."""
import json,collections
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as gl
from fx import *
M=json.load(open(H+'/LIST.json')); S=json.load(open(H+'/run90-status.json')); W=Workbook(); url='https://tms.shopview.com/cases/%d'; ST={1:'Passed',3:'Not run yet',5:'Failed',6:'Skipped'}
FOLD={'S0':'Story 0 (new folder)','S4':'Story 4','S8':'Story 8','S9':'Story 9','STAGING':'To be Run On Staging'}
def tab(ws,head,rows,widths,link=None):
    ws.append(head)
    for r in rows: ws.append(r)
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78')
    for i,w in enumerate(widths,1): ws.column_dimensions[gl(i)].width=w
    for row in ws.iter_rows(min_row=1):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
        if link is not None and row[0].row>1 and row[link].value: row[link].hyperlink=row[link].value; row[link].font=Font(color='0563C1',underline='single')
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
num=lambda L:'\n'.join(f'{i}. {x}' for i,x in enumerate(L,1)); bul=lambda L:'\n'.join('- '+x for x in L); res=lambda E:'\n'.join(f'Step {i}: '+' '.join(r) for i,r in enumerate(E,1))
ed=list(M['edits'].values()); g=collections.Counter(v['group'] for v in ed); ar=collections.Counter(d['area'] for d in M['new'])
s=W.active; s.title='Summary'
rows=[['REMOVED: rules that no longer exist',len(M['remove']),'Tab "Removed"']]+[['CHANGED: '+k,n,'Tab "Changed"'] for k,n in g.items()]+[['NEW: '+k,n,'Tab "New"'] for k,n in ar.items()]
tab(s,['Technician Production: what would change for the three decisions of 29 Dec 2026','Number','Where'],rows,[80,12,20])
s.append([]); s.append(['Compared with version 45 of the requirements, version 12 of the technical plan and Chris Ward\'s changed answers. Nothing has been written to the test tool yet.'])
WHY={10006271:'The rule for reopened lines it tests (S4-E6) is no longer in the requirements.',10008153:'The rule for reopened lines it tests (S4-E6) is no longer in the requirements.',10008402:'Out of use since 28 Dec, and the rule it tests (S4-E5c) is no longer in the requirements.'}
tab(W.create_sheet('Removed'),['Test','Link','Result today','Why'],[[load(int(i))['title'],url%int(i),ST[S[i]['status']],WHY.get(int(i),'Chris Ward, 29 Dec: the rules for deleted technicians on reopened lines are gone (S4-E5c, S4-E6), so this test can be dropped.')] for i in M['remove']],[60,34,16,70],1)
F=lambda q:[q['title']]+q['pre']+[f'{a} => '+' '.join(b) for a,b in zip(q['steps'],q['exp'])]+['References: '+q['refs']]+[x for x in q['tail'] if x]
def on(v): a,b=F(load(v['id'])),F(v); return '\n'.join(x for x in a if x not in b),'\n'.join(x for x in b if x not in a)
tab(W.create_sheet('Changed'),['Test','Link','Kind of change','Result today','Why','Old words','New words'],[[v['title'],url%v['id'],v['group'],ST[S[str(v['id'])]['status']],v['why'],*on(v)] for v in ed],[42,34,26,14,48,70,70],1)
tab(W.create_sheet('New'),['Test','About','Folder','Why','Preconditions','Steps','Expected result'],[[d['title'],d['area'],FOLD[d['folder']],d['why'],bul(d['pre']),num(d['steps']),res(d['exp'])] for d in M['new']],[42,24,20,40,70,50,70])
W.save(H+'/Technician-Production-change-list-2026-12-29.xlsx'); print({s.title:s.max_row-1 for s in W}); print(rows)
