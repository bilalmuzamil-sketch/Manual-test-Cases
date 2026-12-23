"""Ship To status workbook for the QA lead: one tab per answer (run now / on hold / retest / not checked / retired / C293-C299). Reads groups.json (live TMS read)."""
import json,sys
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
g,N=json.load(open(sys.argv[1])); W=Workbook(); W.remove(W.active); L='https://tms.shopview.com/cases/%s'
AFTER={10005538,10005539,*range(10005714,10005720),10005723,10005724,10005726,10007816,10007849,10007851,10005827,10005828,10005600,10005601,10005880,10005817,10005623,10005624,10007803,10007813,10005604,10005700,10006538,10007805,10007806,10007819,10007821}
def tab(name,head,rows,w):
    s=W.create_sheet(name); s.append(head)
    for c in s[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78')
    for r in rows:
        s.append(['C%s'%r[0],*r[1:]]); c=s.cell(s.max_row,1); c.hyperlink=L%r[0]; c.font=Font(color='0563C1',underline='single')
    for i,x in enumerate(w): s.column_dimensions['ABCDEFG'[i]].width=x
    for row in s.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    s.freeze_panes='A2'; s.auto_filter.ref=s.dimensions; return len(rows)
R=sorted(g['ready'],key=lambda x:(x[3],x[0])); n={}
n['run']=tab('Run now',['Test','Title','Folder','Look at it again after the next update?'],[(x[0],x[4],N[str(x[3])],'Yes' if x[0] in AFTER else '') for x in R],[13,75,48,22])
def why(i,m):
    if 'run for the tester' in m: return ('Nothing: done','A tester can\'t do it by hand. Claude ran it on 12/23/2026: Passed','Nobody')
    if i in (10007838,10007839): return ('On hold','Reading the address QuickBooks keeps on the credit; needs a new QuickBooks sign-in','Bilal')
    if i==10005594: return ('On hold','An old address with Canada and Texas on the test site','Dipesh')
    if i==10007827: return ('On hold','The answer to question 40 on the Ship To question page','Chris')
    return ('On hold','Ship To must reach staging; the "before" values are already saved','The release to staging')
n['hold']=tab('On hold',['Test','Title','State','Waiting for what','By whom'],[(x[0],x[4],*why(x[0],x[2])) for x in sorted(g['hold'])],[13,75,16,60,24])
RT={10005674:('The answer to question 45','Chris'),10005675:('The answer to question 45','Chris'),10005699:('The answer to question 44','Chris'),10005698:('A paid work order set back to Complete (S13430-20918)','Dipesh'),10006539:('A paid work order set back to Complete (S13430-20950)','Dipesh')}
na=sorted(g['na']); n['retest']=tab('Retest',['Test','Title','Waiting for what','By whom'],[(x[0],x[4],*RT.get(x[0],("The newest Ship To changes on the test site",'Dipesh'))) for x in na if x[1]==4],[13,75,60,14])
n['new']=tab('New, not checked',['Test','Title','What is needed'],[(x[0],x[4],"The newest Ship To changes on the test site, then Claude checks them") for x in na if x[1]!=4],[13,75,65])
n['retired']=tab('Retired',['Test','Title','Why'],[(x[0],x[4],'Retired, marked Skipped') for x in sorted(g['retired'])],[13,75,30])
X='Steps can be followed on the Ship To test site (12/23/2026). Step 4 does not match staging yet: by staging's code the X still asks a question there.'
T={293:'Apply minimum',294:'Apply maximum',295:'Apply actual (Automated)',296:'Apply no value',297:'Apply 0',298:'Apply negative value',299:'Apply value greater than 100'}
n['seven']=tab('C293-C299',['Test','Title','State','To correct in the wording'],[(i,t,X,'After Save the customer\'s page stays open, not the list of customers; no "Creation/change was successful" message shows') for i,t in T.items()],[13,40,60,70])
print(n, len(AFTER), [a for a in AFTER if a not in {x[0] for x in R}]); W.save(sys.argv[2])
