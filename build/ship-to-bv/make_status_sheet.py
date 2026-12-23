"""Ship To status workbook for the QA lead: one tab per answer (run now / on hold / retest / not checked / retired / C293-C299). Reads groups.json (live TMS read)."""
import json,sys
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
g,N=json.load(open(sys.argv[1])); W=Workbook(); W.remove(W.active); L='https://tms.shopview.com/cases/%s'
# Tests whose own wording is wrong (found 23 Dec): waiting for the QA lead's yes.
FIX={**{i:'The set-up says "a line was added"; only setting the work order to Complete makes an earlier version a tester can open' for i in (10005623,10007885)},
 **{i:'Same set-up fault, and the test expects "Bill To" in history, which shows there only when somebody else pays' for i in (10005624,10007803,10007830)},
 **{i:'The test expects the street in the Ship To list; the list shows only city, province and tax' for i in (10005929,10005930,10005931,10005932,10007850)},
 10005827:'The test lists the work order first; the app lists the documents in no set order and the requirements promise none',
 10005698:'Step 1 says the work order opens as Paid; it reads Complete',
 10006539:'The tax can only be deleted while the work order is Paid, so the order in the test cannot work; the prepared work order S13430-21557 also needs a developer to set it to Complete'}
NEW={10007807,10007815,10007829,10007847,10007848,10007881,10007882,10007883,10007884,10005594}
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
n['run']=tab('Run now',['Test','Title','Folder','Note'],[(x[0],x[4],N[str(x[3])],'New: can be run since 12/23/2026' if x[0] in NEW else '') for x in R if x[0] not in FIX],[13,75,48,22])
def why(i,m):
    if 'run for the tester' in m: return ('Nothing: done','A tester can\'t do it by hand. Claude ran it on 12/23/2026: Passed','Nobody')
    if i in (10007838,10007839): return ('On hold','Reading the address QuickBooks keeps on the credit; paused','Bilal')
    if i==10007827: return ('On hold','The answer to question 40 on the Ship To question page','Chris')
    return ('On hold','Ship To must reach staging; the "before" values are already saved','The release to staging')
n['hold']=tab('On hold',['Test','Title','State','Waiting for what','By whom'],[(x[0],x[4],*why(x[0],x[2])) for x in sorted(g['hold'])],[13,75,16,60,24])
T={x[0]:x[4] for k in g for x in g[k]}; n['fix']=tab('Wording to correct',['Test','Title','What is wrong in the test','Waiting for'],[(i,T[i],FIX[i],'Bilal\'s yes'+(', then Dipesh' if i==10006539 else '')) for i in sorted(FIX)],[13,75,75,24])
RT={10005674:('The answer to question 45','Chris'),10005675:('The answer to question 45','Chris'),10005699:('The answer to question 44','Chris')}
n['retest']=tab('Not on the build',['Test','Title','Waiting for what','By whom'],[(x[0],x[4],*RT[x[0]]) for x in sorted(g['na']) if x[0] not in FIX],[13,75,60,14])
n['retired']=tab('Retired',['Test','Title','Why'],[(x[0],x[4],'Retired, marked Skipped') for x in sorted(g['retired'])],[13,75,30])
X='Steps can be followed on the Ship To test site (12/23/2026). Not yet right on staging: the X there still asks a question.'
TT={293:'Apply minimum',294:'Apply maximum',295:'Apply actual (Automated)',296:'Apply no value',297:'Apply 0',298:'Apply negative value',299:'Apply value greater than 100'}
n['seven']=tab('C293-C299',['Test','Title','State','To correct in the wording'],[(i,t,X,'After Save the customer\'s page stays open, not the list of customers; no "Creation/change was successful" message shows') for i,t in TT.items()],[13,40,60,70])
print(n); W.save(sys.argv[2])
