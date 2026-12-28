"""The list for the QA lead as an Excel file, from MERGED.json."""
import json
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as gl
from fx import *
M=json.load(open(H+'/MERGED.json')); Q=json.load(open(P+'/questions-2026-12-28/seed/QUESTIONS-35-44.json')); W=Workbook(); url='https://tms.shopview.com/cases/%d'
FOLD={'S1':'Story 1','S2':'Story 2','S3':'Story 3','S4':'Story 4','S5':'Story 5','S6':'Story 6','S7':'Story 7','S8':'Story 8','S9':'Story 9','S10':'Story 10','S11':'Story 11','INV':'What must not change','D':'Design','STAGING':'To be Run On Staging'}
def tab(ws,head,rows,widths,link=None):
    ws.append(head)
    for r in rows: ws.append(r)
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78')
    for i,w in enumerate(widths,1): ws.column_dimensions[gl(i)].width=w
    for row in ws.iter_rows(min_row=1):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
        if link is not None and row[0].row>1 and row[link].value: row[link].hyperlink=row[link].value; row[link].font=Font(color='0563C1',underline='single')
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
num=lambda L:'\n'.join(f'{i}. {x}' for i,x in enumerate(L,1)); bul=lambda L:'\n'.join('- '+x for x in L)
res=lambda E:'\n'.join(f'Step {i}: '+' '.join(r) for i,r in enumerate(E,1))
ed=list(M['edits'].values()); c=[v for v in ed if v['kind']=='content']; w=[v for v in ed if v['kind']=='wording']; l=[v for v in ed if v['kind']=='line']
s=W.active; s.title='Summary'
rows=[['Changed so much that the test must be run again',len(c),'Tab "Run again"'],['Clearer words only, an earlier Passed still stands',len(w),'Tab "Clearer words"'],['Only one line added to the preconditions',len(l),'Tab "One line added"'],['New tests',len(M['new']),'Tab "New tests"'],['Moved out of the staging folder (text unchanged)',len(M['move']),'Tab "Moved"'],['Removed',0,''],['Questions for Chris Ward',len(Q),'Tab "Questions for Chris"']]
tab(s,['Sales by Technician (Technician Production): what would change','Number','Where'],rows,[62,12,30])
s.append([]); s.append(['Checked on 28 Dec 2026 against PRD v43, technical plan v11, the design, Chris Ward\'s answers and the 13 tickets. Nothing has been written to the test tool yet.'])
oldnew=lambda v:(lambda o:('\n'.join(x for x in ([o['title']] if o['title']!=v['title'] else [])+[p for p in o['pre'] if p not in v['pre']]+[f'{a} => '+' '.join(b) for a,b in zip(o['steps'],o['exp']) if a not in v['steps'] or b not in v['exp']]),'\n'.join(x for x in ([v['title']] if o['title']!=v['title'] else [])+[p for p in v['pre'] if p not in o['pre']]+[f'{a} => '+' '.join(b) for a,b in zip(v['steps'],v['exp']) if a not in o['steps'] or b not in o['exp']])))(load(v['id']))
for t,L in (('Run again',c),('Clearer words',w)): tab(W.create_sheet(t),['Test','Link','Why','Old words','New words'],[[v['title'],url%v['id'],v['why'],*oldnew(v)] for v in L],[42,34,48,70,70],1)
tab(W.create_sheet('One line added'),['Test','Link','Line added'],[[v['title'],url%v['id'],[p for p in v['pre'] if 'last left' in p][0]] for v in l],[60,34,80],1)
tab(W.create_sheet('New tests'),['Test','Folder','Why','Preconditions','Steps','Expected result','Can it be run now?'],[[d['title'],FOLD[d['folder']],d['why'],bul(d['pre']),num(d['steps']),res(d['exp']),'Yes' if 'READY' in d['tail'][-1] else d['tail'][-1].replace('AUTOMATION: ','')] for d in M['new']],[42,18,40,70,50,70,26])
tab(W.create_sheet('Moved'),['Test','Link','From','To','Why'],[[load(i)['title'],url%i,'To be Run On Staging',FOLD[KEY[i].split('-')[0]],'It is covered by automated tests only; nobody can make its record on staging.'] for i in M['move']],[50,34,24,18,60],1)
tab(W.create_sheet('Questions for Chris'),['Number','Question','In full','My recommendation','Why','What the sources say'],[[q['n'],q['title'],q['stem'],q['options'][0][1],q['options'][0][3],q['context']] for q in Q],[9,40,70,45,45,60])
W.save(H+'/Sales-by-Technician-change-list-2026-12-28.xlsx'); print({s.title:s.max_row-1 for s in W})
