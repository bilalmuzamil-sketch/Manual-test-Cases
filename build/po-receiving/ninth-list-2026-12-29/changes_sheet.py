"""Excel for the QA lead: what was removed, changed, added, moved (29 Dec 2026), with links."""
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
L=json.load(open('NINTH-LIST.json')); IDS=json.load(open('../TMS-ID-MAP.json')); B=json.load(open('../eighth-list-2026-12-28/BASE.json')); A={**B,**{c['key']:c for c in L['cases']}}; DR=json.load(open('DROP.json'))
wb=Workbook(); wb.remove(wb.active); H=PatternFill('solid',fgColor='1F3864')
def sheet(n,cols,rows,note):
    w=wb.create_sheet(n); w.append([note]); w['A1'].font=Font(bold=True,size=12); w.append([c for c,_ in cols])
    for i,(c,x) in enumerate(cols,1): z=w.cell(2,i); z.font=Font(bold=True,color='FFFFFF'); z.fill=H; w.column_dimensions[get_column_letter(i)].width=x
    for r in rows:
        w.append([v[0] if isinstance(v,tuple) else v for v in r])
        for i,v in enumerate(r,1):
            z=w.cell(w.max_row,i); z.alignment=Alignment(wrap_text=True,vertical='top')
            if isinstance(v,tuple): z.hyperlink=v[1]; z.font=Font(color='0563C1',underline='single')
    w.freeze_panes='A3'; w.auto_filter.ref=f'A2:{get_column_letter(len(cols))}{w.max_row}'
lk=lambda k:(A[k]['title'],'https://tms.shopview.com/cases/%d'%IDS[k]); cid=lambda k:'C%d'%IDS[k]
N=[c for c in L['cases'] if c['action']=='create']; U=[c for c in L['cases'] if c['action']=='update']; T=[c for c in U if set(c['changed_fields'])-{'refs'}]; M=[c for c in U if c['folder']!=c['from_folder']]
by=sorted
sheet('New tests',[('Test',70),('Number',13),('Folder',46),('Can it be run now?',34)],[[lk(c['key']),cid(c['key']),c['folder'],'Waits for SV-14295' if 'SV-14295' in c['automation'] else 'Developer or automated check' if c['folder'].startswith('Developer') else 'On staging, after deployment' if c['folder']=='To be Run On Staging' else 'Once there is a test site'] for c in by(N,key=lambda c:c['folder'])],f'{len(N)} new tests, 29 Dec 2026')
FN={'title':'title','preconditions':'preconditions','steps':'steps','expected':'expected results','automation':'last line','refs':'references'}
sheet('Corrected tests',[('Test',70),('Number',13),('Folder',46),('What was changed',30),('Why',80)],[[lk(c['key']),cid(c['key']),c['folder'],', '.join(FN[f] for f in c['changed_fields']),re.sub(r'\bPR-[A-Z0-9]+-[A-Z0-9-]+','another test',str(c['why'] or 'The test now also checks that the part still shows "Awaiting", taken over from a repeating test that is removed.'))] for c in by(T,key=lambda c:c['folder'])],f'{len(T)} tests with corrected text, 29 Dec 2026')
sheet('Moved tests',[('Test',70),('Number',13),('From folder',46),('To folder',46)],[[lk(c['key']),cid(c['key']),c['from_folder'],c['folder']] for c in by(M,key=lambda c:(c['folder'],c['from_folder']))],f'{len(M)} tests moved to their proper folder, 29 Dec 2026')
R=[]
for r in L['remove']:
    ks=[r['kept'] or DR[r['key']].get('kept_key')] if not r['covers'] else [k for k,_ in r['covers']]; k=[x for x in ks if x in IDS][0]
    R.append([r['title'],'C%d'%r['tms_id'],lk(k),cid(k),', '.join('C%d'%IDS[x] for x in dict.fromkeys(ks) if x!=k and x in IDS)])
sheet('Removed tests',[('Removed test',70),('Number',13),('Where it is tested now',70),('Number',13),('Also in',30)],R,f'{len(R)} removed tests and the test that now covers each, 29 Dec 2026. Removed tests can be restored in TMS.')
wb.save('PO-and-Receiving-test-changes-2026-12-29.xlsx'); print(len(N),len(T),len(M),len(R),[c['key'] for c in U if not set(c['changed_fields'])-{'refs'} and c['folder']==c['from_folder'] and c['changed_fields']].__len__())
