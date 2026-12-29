"""Technician Production, 29 Dec 2026: 13 tests changed (7 approved wording fixes + 6 made ready for the test site). Writes LIST.json only, never TMS.  TMS_API_KEY=dummy python3 build.py"""
import json,os,sys,re,subprocess,collections
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path[:0]=[P+'/../testing-tools',P+'/source-check-2026-12-28d',P+'/authoring']
import fx, tp_lib as L; from tms_client import TMS
L.load_design_text(); IDS=[10008604,10006298,10008648,10008404,10008405,10008406,10008407,10008596,10008149,10008150,10008160,10008396,10008587]
t=TMS(log_path=H+'/ops-read.jsonl'); live={}
for i in IDS: x=t.case(i); live[i]=x.get('data',x)
json.dump(live,open(H+'/live-before.json','w'),ensure_ascii=False); fx.LIVE.update(live)
E={}; R='AUTOMATION: READY'
def rep(L_,a,b):
    n=sum(a in x for x in L_); assert n==1,(a,n); return [x.replace(a,b) for x in L_]
def d(i): E[i]=E.get(i) or fx.load(i); return E[i]
def ready(i): x=d(i); assert x['tail'][-1].startswith('AUTOMATION: '); x['tail'][-1]=R
SITE=", on staging, after this feature is deployed to staging."
SD='Switch to the location "South Dallas Service Center" (your name at the top right → the button under "Change Location:").'
x=d(10008604); x['pre']=rep(x['pre'],'Prepare this test over a weekend and run it from Monday to Friday, in one sitting.','Run this test from Monday to Friday, in one sitting.'); x['pre']=rep(x['pre'],'invoiced last Saturday and one invoiced last Sunday','invoiced with last Saturday as the Invoice Date and one with last Sunday as the Invoice Date')
x=d(10006298); n=len(x['pre']); x['pre']=[re.sub(r'Prepare this case in the month before you run it[^.]*\.\s*','',y).strip() for y in x['pre']]; x['pre']=[y for y in x['pre'] if y]; x['pre']=rep(x['pre'],'Both lines are marked Complete and their work orders are invoiced, all last month.','The clock records are typed in with a date in last month (Reports → Timesheet Activities → New). Both lines are marked Complete and their work orders are invoiced, with a date in last month as the Invoice Date.')
x=d(10008648); j=next(k for k,y in enumerate(x['pre']) if 'TP-S5-62' in y and 'ork order' in y); x['pre'].insert(j,'Have a customer named "TP-S5-62 Customer".')
for i in (10008404,10008405,10008406,10008407): ready(i)
x=d(10008596); ready(10008596); x['pre'][0]=x['pre'][0].replace(', at the test location.','.'); x['pre'].insert(1,'Work at the location "TP S4": click the name at the top right → the button under "Change Location:" → TP S4.')
x['pre']=rep(x['pre'],'The records below cannot be made on the screens (a labor fee on the whole work order). They are put on the test site for this test. Do not make or change them yourself.','The records below are already on the test site, at TP S4. Do not make them again and do not change them: a labor fee on the whole work order cannot be made on the screens.')
x['pre']=rep(x['pre'],'One work order for "TP-S5-53 Customer", invoiced this month,','Work order S13755-20874 for "TP-S5-53 Customer", invoiced on Dec 29, 2026,')
x['steps'][3:3]=['Click the Date chip.','With the arrows beside the month and the year, show December 2026 in the calendar.','In the calendar, click December 29, 2026.','In the calendar, click December 29, 2026 again.','Click "Apply".']
x['exp'][2:3]=[['The Invoiced tab shows.'],['The Date panel opens.'],['The calendar shows December 2026.'],['The start date is set.'],['The end date is set.'],['The report shows December 29, 2026. '+x['exp'][2][0].replace('The Invoiced tab shows. ','')]]
for i in (10008149,10008150,10008160,10008396): x=d(i); ready(i); x['pre']=rep(x['pre'],SITE,'.'); x['pre'].insert(1,SD)
x=d(10008149); x['pre']=rep(x['pre'],'Use a location with finished work last year, and pick one technician who has work there last year.','This location has two full years of finished work. Pick one technician who has work there last year (for example Carolyn Avery).')
x=d(10008150); x['pre']=rep(x['pre'],'Use a location with finished work this month and last year (for example Staging Heavy Duty - 9919).','This location has two full years of finished work, up to December 7, 2026. If you run the test in a later month, first mark one line there Complete, so that this month is not empty.')
x=d(10008160); x['pre']=rep(x['pre'],'Pick a location and a technician with more than 500 lines last year (turn on Jobs in Column Selection and pick a technician whose Jobs is above 500).','Pick the technician Carolyn Avery: Carolyn Avery has more than 1,000 lines there last year.')
x=d(10008396); x['pre']=rep(x['pre'],'Use a location with a year of finished work, so a download takes several seconds (for example Staging Heavy Duty - 9919).','This location and "Fort Worth Fleet Center" have two full years of finished work, so a download of both takes about 8 seconds.')
x['pre']=rep(x['pre'],'Have a customer named "TP-S11-29 Customer" and a work order for it','Have a customer named "TP-S11-29 Customer" and a work order for it at South Dallas Service Center')
x['pre']=rep(x['pre'],'in step 10, that is fine','in step 13, that is fine'); x['pre']=rep(x['pre'],'Steps 9 to 11 use that time, so do them quickly. If Completed Hours already shows figures in step 10, start','Steps 12 to 14 use that time, so do them quickly. If Completed Hours already shows figures in step 13, start')
assert x['steps'][4]=='Press Escape to close the panel.'; x['steps'][5:5]=['Click the Location chip.','Tick Fort Worth Fleet Center.','Press Escape to close the panel.']; x['exp'][5:5]=[['The Location panel opens.'],['Both locations are ticked.'],['The panel closes. The table shows last year for both locations.']]
x=d(10008587); ready(10008587); x['pre']=rep(x['pre'],SITE,'.'); x['pre']=rep(x['pre'],'"Staging Lethbridge - 4310"','"Fort Worth Fleet Center"'); x['pre']=rep(x['pre'],'is already on staging.','is already on the test site.')
MOVE=[10008596,10008149,10008150,10008160,10008396,10008587]
json.dump(dict(edits=E,new=[],move=MOVE),open(H+'/LIST.json','w'),ensure_ascii=False,indent=1); bad=[]; props={}
import difflib
for i,x in E.items():
    k=x['key']; cs=re.findall(r'S\d+-[RNE]\d+[a-z]?|MSG-\d+',x['refs'])
    bad+=[(i,y) for y in L.check(collections.defaultdict(str,dict(key=k,title=x['title'],design=x['title'].startswith('Design'),steps=x['steps'],res=x['exp'],pre=x['pre'],codes=cs or ['SV-1'],marker=x['tail'][-1],pics=[],held=False,sec='',notes=[])))]
    if any('staging' in y.lower() for y in x['pre']+x['steps']+sum(x['exp'],[])): bad.append((i,'still says staging'))
    h=fx.dump(x); props[k]={'fields':dict(title=h['title'],custom_preconds=h['preconditions'],custom_steps=h['steps'],custom_expected=h['expected'],refs=h['refs'])}
    o=fx.load(i); F=lambda q:q['pre']+q['steps']+sum(q['exp'],[])+q['tail']; print('==',i,x['title']); print('\n'.join(z[:330] for z in difflib.unified_diff(F(o),F(x),lineterm='',n=0) if z[0] in '+-' and z[:3] not in('+++','---')))
json.dump(props,open(H+'/gate/authoring/proposals.json','w'),ensure_ascii=False,indent=1); print('problems',bad)
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',H+'/gate','--sample','0'],capture_output=True,text=True); print('readiness exit',r.returncode,r.stdout[-1500:],r.stderr[-300:])
