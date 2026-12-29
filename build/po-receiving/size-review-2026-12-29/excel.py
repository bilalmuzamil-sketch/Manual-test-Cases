import io,contextlib,json
with contextlib.redirect_stdout(io.StringIO()):
    from final import *
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
tree=json.load(open('/tmp/claude-0/s/009377708766/scratchpad/tree.json')); N={}
def w(l):
    for n in l: N[n['id']]=n['name']; w(n['children'])
w(tree)
U=lambda i:f'https://tms.shopview.com/cases/{i}'; T=lambda i:C[str(i)]['title']; S=lambda i:N[C[str(i)]['sec']]
W8=json.load(open('out/W11.json')); E8={c['key']:c for c in json.load(open('../eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']}
extra=[i for i in dict.fromkeys(un+[10007000,10007445,10007346,10007629,10007613,10007621,10008242,10008478,10008521,10008528,10007989,10007172,10007018,10006804,10008329,10007440]) if i in K and not(i in real)]
print('extra',extra)
wb=Workbook(); ws=wb.active; ws.title='Summary'
def sheet(t,h,rows,wd):
    s=wb.create_sheet(t); s.append(h)
    for r in rows: s.append(r)
    for c in s[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78')
    for x,v in zip('ABCDEFGHIJ',wd): s.column_dimensions[x].width=v
    for r in s.iter_rows(min_row=2):
        for c in r:
            c.alignment=Alignment(wrap_text=True,vertical='top')
            if isinstance(c.value,str) and c.value.startswith('https://tms'): c.hyperlink=c.value; c.font=Font(color='0563C1',underline='single')
    s.freeze_panes='A2'; s.auto_filter.ref=s.dimensions; return len(rows)
o=lambda i:(C[str(i)]['sec'],i)
sheet('Remove (198)',['#','Test to remove','Link','Folder','Its check stays in','Link of that test','Line to add there first','Why it is safe'],
 [[n,T(i),U(i),S(i),T(int(R[i]['target'])),U(int(R[i]['target'])),R[i].get('add') or 'Nothing: already there',R[i]['reason']] for n,i in enumerate(sorted(D,key=o),1)],[5,45,34,28,45,34,60,60])
sev={'wrong':'1 - Gives a wrong result','stuck':"2 - Can't be done or judged",'wording':'3 - Small wording'}
rows=[[sev[F[i]['severity']],T(i),U(i),S(i),F[i].get('text') or V[i]['fix'],F[i].get('source') or '',"Yes, in the drafts from Ammar's answers" if F[i].get('in_eighth') else 'To do'] for i in sorted(real,key=lambda i:(sev[F[i]['severity']],o(i)))]
rows+=[['4 - Found during the check, to confirm while correcting',T(i),U(i),S(i),V[i].get('fix') or 'Same fault as in a neighbouring test (see SIZE-REVIEW.md)','','To do'] for i in extra]
sheet('Correct',['How serious','Test','Link','Folder','What to change','Source','Already corrected?'],rows,[26,45,34,28,80,50,22])
st={'KEEP':'Add','FIX':'Add after a correction','MERGE':'Not as its own test: a line in another test'}
sheet('New drafts (123)',['Draft','What it checks','Folder','Proposal','Where / correction'],[[r['id'],E8[r['id']]['title'],E8[r['id']]['folder_path'].split(' > ')[-1],st[r['verdict']],(f"{r['target']}: {r.get('how')}" if r['verdict']=='MERGE' else r.get('fix') or '')] for r in W8 if E8[r['id']]['action']=='create'],[16,60,34,30,70])
tn={1:'1 - Must pass before release',2:'2 - Ordinary use',3:'3 - Rare, run last'}
sheet('Tests that stay (1,516)',['Run order','Test','Link','Folder'],[[tn[V[i]['tier']],T(i),U(i),S(i)] for i in sorted(K,key=lambda i:(V[i]['tier'],o(i)))],[28,70,34,40])
nd=collections.Counter(r['verdict'] for r in W8 if E8[r['id']]['action']=='create'); print(nd)
for r in [['PO and Receiving: is the number of tests right?','29 December 2026'],['Tests in TMS today',1714],['Repeat another test, or are one more look at the same screen: can go',198],['Tests that stay',1516],['   of these: must pass before release',sum(V[i]['tier']==1 for i in K)],['   of these: ordinary use',sum(V[i]['tier']==2 for i in K)],['   of these: rare, run last',sum(V[i]['tier']==3 for i in K)],["New tests from Ammar's answers of 28 December, worth adding",nd['KEEP']+nd['FIX']],['Total after trimming and adding',1516+nd['KEEP']+nd['FIX']],['Tests with a confirmed mistake',len(real)],['   already corrected in the drafts',len(real)-len(todo)],['   still to correct',len(todo)],['   more found during the check, to confirm',len(extra)],['Build verified',0]]: ws.append(r)
ws.column_dimensions['A'].width=75; ws.column_dimensions['B'].width=20; ws['A1'].font=Font(bold=True,size=13)
wb.save('PO-and-Receiving-test-review-2026-12-29.xlsx')
