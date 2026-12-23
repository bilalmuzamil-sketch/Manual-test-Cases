"""Ship To status workbook for the QA lead: one tab per answer (run now / on hold / retest / not checked / retired / C293-C299). Reads groups.json (live TMS read)."""
import json,sys
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
g,N=json.load(open(sys.argv[1])); W=Workbook(); W.remove(W.active); L='https://tms.shopview.com/cases/%s'
NEW={10006539,10005698,10007830,10007850,10007885,10007807,10007815,10007829,10007847,10007848,10007881,10007882,10007883,10007884,10005594,10005674,10005675,10005699,10007899,10007900,10007901,10007902,10007904}
FAILS={10005890:'Do not run yet: step 3 expects a merge the app does not make when a work order is completed. Needs a decision by Chris'}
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
n['run']=tab('Run now',['Test','Title','Folder','Note'],[(x[0],x[4],N[str(x[3])],FAILS.get(x[0]) or ('New: can be run since 12/23/2026' if x[0] in NEW else '')) for x in R],[13,75,48,22])
def why(i,m):
    if 'run for the tester' in m: return ('Nothing: done','A tester can\'t do it by hand. Claude ran it on 12/23/2026: Passed','Nobody')
    if i==10007897: return ('On hold','The message "Invoice not created. The Ship To change could not be saved." from Create Invoice. When it is on the site, Claude runs this test: a tester can\'t make a save fail','Dipesh')
    return ('On hold','Ship To must reach staging; the "before" values are already saved','The release to staging')
n['hold']=tab('On hold',['Test','Title','State','Waiting for what','By whom'],[(x[0],x[4],*why(x[0],x[2])) for x in sorted(g['hold'])],[13,75,16,60,24])
M='The message "Invoice not created. The Ship To change is waiting for a connection." from Create Invoice'; A='Two suites in one building counted as two addresses (Address 2 compared too)'; H='The gray "Used before in" line for an address at the same street'
RT={10007827:(M,'Dipesh'),10007898:(M+' on a part sale','Dipesh'),**{c:(A,'Dipesh') for c in (10007889,10007890,10007891,10007892,10007893)},10007894:(H+', in Edit Address','Dipesh'),10007895:(H+', once another tax is picked','Dipesh'),10007896:(H+', when a tax is picked first','Dipesh'),10007903:('Completing a work order with another asset\'s VIN moves the work order only, it does not merge the assets. Should it?','Chris (question not on his page yet)')}
n['retest']=tab('Not on the build',['Test','Title','Waiting for what','By whom'],[(x[0],x[4],*RT[x[0]]) for x in sorted(g['na'])],[13,75,60,14])
n['retired']=tab('Retired',['Test','Title','Why'],[(x[0],x[4],'Retired, marked Skipped') for x in sorted(g['retired'])],[13,75,30])
X='Steps can be followed on the Ship To test site (12/23/2026). Not yet right on staging: the X there still asks a question.'
TT={293:'Apply minimum',294:'Apply maximum',295:'Apply actual (Automated)',296:'Apply no value',297:'Apply 0',298:'Apply negative value',299:'Apply value greater than 100'}
n['seven']=tab('C293-C299',['Test','Title','State','To correct in the wording'],[(i,t,X,'After Save the customer\'s page stays open, not the list of customers; no "Creation/change was successful" message shows') for i,t in TT.items()],[13,40,60,70])
print(n); W.save(sys.argv[2])
