"""Merge the four drafts, add the staging tests and the one line on tab/sort/columns. Writes MERGED.json. No outside action."""
import json,re,copy
from fx import *
D={n:json.load(open(f'{H}/drafts-W{n}.json')) for n in range(1,5)}
E={}; N=[]
for n in D:
    for i,x in D[n]['edits'].items():
        i=int(i)
        if i in E:
            if i==10006319: E[i]=x if n==3 else E[i]; continue
            if i==10006370: x=copy.deepcopy(x); x['exp'][1]=E[i]['exp'][1]; E[i]=x; continue
            raise SystemExit(('two drafts',i))
        E[i]=x
    N+=D[n]['new']
def ed(i,kind,why,finding):
    if i not in E: E[i]=dict(load(i),finding=finding,kind=kind,why=why)
    elif kind=='content': E[i]['kind']='content'
    return E[i]
def rep(L,old,new,cnt=None):
    n=sum(x.count(old) for x in L); assert n and (cnt is None or n==cnt),(old,n); return [x.replace(old,new) for x in L]
assert 'Save & Close' not in ' '.join(E[10006388]['steps'])
d=ed(10008169,'content','A CSV file holds plain numbers, so "$100.00" would have failed a correct file.','E-01'); d['exp']=[rep(r,'The TP-S5-50 Ana row has Labor Earned $100.00.','The TP-S5-50 Ana row has Labor Earned 100.00, or 100 in a spreadsheet app (a plain number, no "$").') if any('Labor Earned $100.00.' in x for x in r) and k==len(d['exp'])-1 else r for k,r in enumerate(d['exp'])]
# D-49: its picture c_loc.png shows "2 locations", the test expects "All locations"
d=ed(10006455,'wording','Its picture showed "2 locations" while the test is about "All locations".','F-12'); q=re.sub(r'<p>c_loc\.png</p><p><img[^>]*/></p>','',d['pics']); assert q!=d['pics']; d['pics']=q if '<img' in q else re.sub(r'<p><strong>Attached pictures?</strong></p>','',q)
d=ed(10006447,'wording','While you point at another header it also shows a small arrow, so "only" was not true.','F-20'); d['title']='Design: The sort arrow shows on the header the table is sorted by'
# --- staging before/after tests ---------------------------------------------------------------------------------------------
B='build/technician-production/staging-before-2026-12-28/'
SIGN="Sign in as a user whose role has 'Page Access → Reports', 'Work Orders → View mode → Full View', 'See Financial Data', 'Work Orders → View' and 'Customers → View', at Staging Heavy Duty - 9919, on staging, after this feature is deployed to staging."
WIN='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'; TZ="Set your computer's time zone to Mountain Time (America/Edmonton), the time zone of Staging Heavy Duty - 9919."
OTH='Other people also work on staging. If a figure differs, open its row and look for a record changed after 28 Dec 2026. A difference that comes only from such a record is not a fail.'
MK=['','AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026']
import glob,os
def pics(p): return [B+os.path.basename(x) for x in sorted(glob.glob(f'{P}/staging-before-2026-12-28/BEFORE-{p}-part*.png'))]
R=[('Sales','Sales','M','the first rows, the last rows and the totals'),('Advisor Analysis','Advisor-Analysis','M','the first rows, the last rows and the totals'),('Shop Efficiency','Shop-Efficiency','M','every row and the totals'),
('Work In Progress','Work-In-Progress','A','the cards, the rows and the totals'),('Internal Work Orders','Internal-Work-Orders-Dec','D','the cards, the first rows and the total'),('Sales By Tier','Sales-By-Tier','M','every row and the totals'),('Sales By Category','Sales-By-Category','M','every row and the totals'),
('Parts Velocity','Parts-Velocity','M','the first rows and the totals'),('Inventory Value','Inventory-Value','A','the first rows and the totals'),('Sales Tax Collected','Sales-Tax-Collected','M','the first rows'),
('A/R Aging Summary','AR-Aging-Summary','A','the first rows and the totals'),('A/R Aging Detail','AR-Aging-Detail','G','every row and the totals'),('A/R Aging Collection','AR-Aging-Collection','A','the first rows and the totals'),
('A/P Aging Summary','AP-Aging-Summary','A','the first rows and the totals'),('A/P Aging Detail','AP-Aging-Detail','G','every row and the totals'),('A/P Unpaid Invoices','AP-Unpaid-Invoices','A','the first rows and the totals')]
for j,(name,f,how,shows) in enumerate(R):
    p=pics(f)
    if f.endswith('Dec'): p=p[:1]
    if how=='M': dates='dates November 1, 2026 to November 30, 2026'; st='Set its date to November 1, 2026 to November 30, 2026.'; r=f'{name} shows November 1, 2026 to November 30, 2026.'
    elif how=='D': dates='dates December 1, 2026 to December 26, 2026'; st='Set its date to December 1, 2026 to December 26, 2026.'; r=f'{name} shows December 1, 2026 to December 26, 2026.'
    else: dates='"As of" 11/30/2026'; st='Set "As of" to November 30, 2026.'; r='The chip reads "As of: 11/30/2026".'
    steps=['Click Reports in the top menu.',f'Click {name}.',st,'Open the attached pictures side by side with the report.']; exp=[['The Reports menu opens.'],[f'{name} opens.'],[r],[f'What the pictures show ({shows}) is the same on the report: same columns, same order, same figures.']]
    title=f'{name} shows the same figures once the feature is on staging'
    if how=='G':
        p=[B+f'BEFORE-{f}-closed.png',B+f'BEFORE-{f}-opened.png',B+f'BEFORE-{f}-opened-scrolled.png']; title=f'{name} keeps its figures and pinned row once the feature is on staging'
        exp[3]=['The rows and totals are the same as in the first picture.']
        steps+=['Click the chevron at the left end of the column headers.','Scroll the rows down a little.']; 
        exp+=[['The groups open, with the same first rows as in the second picture.'],['"91 or more days past due" stays pinned under the column headers with its chevron, as in the third picture.']]
    steps.append('Take a screenshot of the report.'); exp.append(['The screenshot is saved for the record.'])
    N.append(dict(key=f'INV-{13+j}',folder='STAGING',title=title,refs='SV-12778, NO-OTHER',pre=[SIGN,WIN,TZ,f'The attached pictures show {name} on staging on 28 Dec 2026, before this feature was deployed there: location Staging Heavy Duty - 9919, {dates}, every other filter as the report opens. They show {shows}.',OTH],steps=steps,exp=exp,tail=MK,pics=p,finding='A-03, B-20, G-10',why=f'The feature changes code that {name} also uses, and the requirements say no other report changes.'))
L1='https://app.staging.shopview.com/reports/technician-efficiency?range=last_month&internal_work_orders=hide'; L2='https://app.staging.shopview.com/reports/sales-by-customer?dateRange=last-month&productTypes=service'
N.append(dict(key='INV-29',folder='STAGING',title='Saved links of two other reports still open with the same filters',refs='SV-12778, NO-OTHER',pre=[SIGN,WIN,'The attached pictures show what each link opened on staging on 28 Dec 2026, before this feature was deployed there. Compare the filters only: "Last month" moves on, so the figures differ.'],
 steps=[f'Open this link: {L1}',f'Open this link: {L2}','Take a screenshot of the report.'],exp=[['Technician Efficiency opens. Date reads "Last month" and Internal work orders reads "Only Billable", as in the first picture.'],['Sales By Customer opens. Date reads "Last month", Sales Type reads "Service Sales" and Location reads "Staging Heavy Duty - 9919" (cut with three dots when it does not fit), as in the second picture.'],['The screenshot is saved for the record.']],
 tail=MK,pics=[B+'BEFORE-Link-Technician-Efficiency.png',B+'BEFORE-Link-Sales-By-Customer.png'],finding='G-10',why='The feature changes how filters are read from a link, which other reports share.'))
# --- readiness wording (Rule 141 gate) ---------------------------------------------------------------------------------------
A={**{v['key']:v for v in E.values()},**{d['key']:d for d in N}}
def sub(k,f,old,new):
    d=A.get(k) or A.setdefault(k,ed(next(i for i,q in KEY.items() if q==k),'wording','Plainer wording.','readiness')); v=d[f]
    if f=='title': assert old in v; d[f]=v.replace(old,new)
    elif f=='exp': assert any(old in x for r in v for x in r),(k,old); d[f]=[[x.replace(old,new) for x in r] for r in v]
    else: d[f]=rep(v,old,new)
sub('S3-05','exp','The report shows May 15, 2026.','The report shows that one day.')
sub('S7-22','exp','The Date chip reads "Date: Sep 15 – 19, 2025".','The report shows September 15 to 19, 2025.')
sub('S7-33','pre','are marked Complete today, a few minutes apart,',"are marked Complete today at about midday (12:00), the location's local time, a few minutes apart,")
sub('S7-34','pre','at about midday (12:00) test location time',"at about midday (12:00), the location's local time")
sub('S9-06','pre','All three lines are marked Complete today.',"All three lines are marked Complete today at about midday (12:00), the location's local time.")
sub('S11-21','exp',"Only today's part of the clock-in is listed","Only the part of the clock-in after midnight is listed")
sub('S11-34','title',"counts only today's hours for Today",'counts only the hours after midnight')
sub('D-104','exp','On the forgotten row, an orange box','On each row of the forgotten clock-in (one row for each day), an orange box')
sub('D-104','exp','Internal Hours on that row are','Internal Hours on each of those rows are')
sub('INV-09','exp','Technician Production showed $400.00: labor plus parts','Technician Production reads $400.00 for it: labor plus parts')
[d for d in N if d['key']=='S8-41'][0]['tail'][-1]='AUTOMATION: HOLD - waiting on the PO (question 42)'
# --- the one line on tab, sort and columns -----------------------------------------------------------------------------------
FULL='Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).'
SHORT='Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z.'
DEF='Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on).'
OWN=re.compile(r'never opened|private window|incognito|first time|last left|has not opened|never used|new browser|remember',re.I); line=[]; skip=[]
for i in sorted(LIVE):
    if i in(10008171,10008172,10008173) or not KEY.get(i): continue
    x=E.get(i) or load(i); s=' '.join(x['steps'])
    if 'Technician Production in the Performance group' not in s: continue
    pre=' '.join(x['pre'])
    if OWN.search(pre): skip.append((x['key'],i,[p for p in x['pre'] if OWN.search(p)][0][:110])); continue
    y=E.get(i) or ed(i,'line','','A-01')
    if DEF in y['pre']: y['pre'][y['pre'].index(DEF)]=FULL
    else:
        own=any('Column Selection' in p and p.startswith('Make sure') for p in y['pre']); at=next((k+1 for k,p in enumerate(y['pre']) if p.startswith('Use a desktop browser')),1); y['pre'].insert(at,SHORT if own else FULL)
    line.append(i)
import fixes; fixes.apply({**{v['key']:v for v in E.values()},**{d['key']:d for d in N}})
json.dump(dict(edits={str(k):v for k,v in sorted(E.items())},new=N,line=line,move=[10006237,10006263]),open(H+'/MERGED.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    import collections
    print(collections.Counter(v['kind'] for v in E.values()),len(N),'new',len(line),'get the line'); print('own line kept:',*skip,sep='\n  ')
    nn=[(d['key'],[p for p in d['pre'] if 'last left' in p]!=[]) for d in N if any('Performance group' in s for s in d['steps'])]; print('new without line',[k for k,v in nn if not v])
