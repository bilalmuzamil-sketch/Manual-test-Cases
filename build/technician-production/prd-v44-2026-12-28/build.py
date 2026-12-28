"""Sales by Technician: 1 changed, 2 new tests from requirements version 44 (28 Dec 2026, 20:39 UTC). Reads the live text first (Rule 161). Writes LIST.json only, never TMS.   TMS_API_KEY=dummy python3 build.py"""
import json,os,sys,re,html,subprocess,collections
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path[:0]=[P+'/../testing-tools',P+'/source-check-2026-12-28d',P+'/authoring']
from tms_client import TMS
import fx, tp_lib as L
L.load_design_text(); t=TMS(); live={}
for i in(10008651,10008652): g=t.case(i); live[i]=g.get('data',g)
json.dump(live,open(H+'/live-before.json','w'),ensure_ascii=False); fx.LIVE.update(live)
NOW="AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026"
d=fx.load(10008651); d['key']='S6-47'; d['title']='A fixed-price line shows a long dash in Billed Labor Rate, sorted last'
i=next(k for k,x in enumerate(d['pre']) if x.startswith('Have three work orders'))
d['pre'][i]='Have four work orders for "TP-S6-47 Customer" at this location, each with one approved line with Estimated time 1.00 hours and no parts. In Edit Line, Labor Rate is: TP-S6-47 Rate-A on "TP-S6-47 Line A" (labor $100.00), TP-S6-47 Rate-Free on "TP-S6-47 Line Free" (labor $0.00), "Fixed Labor Total" on "TP-S6-47 Line Fixed Labor" with $80.00 in Fixed Labor, and "Fixed Line Total" on "TP-S6-47 Line Fixed Total" with $90.00 in Fixed Line Total.'
d['pre'][i+1]=d['pre'][i+1].replace('all three are','all four are'); assert 'all four' in d['pre'][i+1]
two='"TP-S6-47 Line Fixed Labor" and "TP-S6-47 Line Fixed Total"'
d['exp'][2]=['Under Billed Labor Rate, '+two+' each show a long dash (—).','"TP-S6-47 Line Free" shows $0.00 and "TP-S6-47 Line A" shows $100.00.']
d['exp'][3]=['The first two lines are "TP-S6-47 Line A" ($100.00) and then "TP-S6-47 Line Free" ($0.00).','The two lines with the dash come last.']
d['exp'][4]=['The first two lines are "TP-S6-47 Line Free" ($0.00) and then "TP-S6-47 Line A" ($100.00).','The two lines with the dash still come last.']
d['exp'][7]=[two+' have the long dash under Billed Labor Rate.','"TP-S6-47 Line Free" has 0 (0 or 0.00), not a dash.']
d['exp'][10]=[two+' have the long dash under Billed Labor Rate.','"TP-S6-47 Line Free" has $0.00.']
d['why']='Requirements version 44 now name the lines with a dash: "a fixed-price line, or a line with neither a labor rate nor a rate amount". ShopView has two fixed prices, and the live test had only one. The second kind of line cannot be made on the screens (ShopView refuses a line without a labor rate or a fixed price).'
W='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'; Z="Set your computer's time zone to Mountain Time (America/Edmonton), the time zone of Staging Heavy Duty - 9919."; LOC='Switch to the location "Staging Heavy Duty - 9919".'
C='Compare under the same conditions as the picture%s: the same location, the same user (Admin Shopview), and in the same sitting, with each screen and its picture side by side. Keep a screenshot of both with the test result.'
B='build/technician-production/staging-records-2026-12-28b/'
N=[dict(key='INV-31',folder='STAGING',title='A deleted technician reads the same in Edit Line and in print as before',refs='SV-12778, S4-E5c, NO-OTHER',tail=['',NOW],pics=[B+'before-S2-55003-edit-line.png',B+'before-S2-55003-printed-work-order.png'],
 pre=["Sign in as a user whose role has 'Work orders → View', 'Work orders → View mode → Full View' and 'Work order lines → Create & Edit', on staging, after this feature is deployed to staging.",LOC,W,
  'Work order S2-55003 is already on staging. Its line "TP-S4-42 Line 1" is Complete and was never reopened. It was assigned to TP-S4-42 Ana and TP-S4-42 Dan, and Dan was deleted on 12/27/2026, before staging had this feature. Do not save any change, and do not reopen or invoice it.',
  'The two attached pictures show Edit Line of that line and the printed work order on staging on 12/28/2026, before this feature was deployed there.',Z,C%'s'],
 steps=['Click Work Orders in the top menu.','In Work Orders, open work order S2-55003.','Click the line name "TP-S4-42 Line 1".','Open the attached picture of Edit Line beside it.','Take a screenshot of the Edit Line window.','Click the X at the top right of the Edit Line window.','Click the three dots to the left of "New Line".','Click "Print Work Order".','Open the attached picture of the printed work order beside it.','Take a screenshot of the print preview.','Cancel the print.'],
 exp=[['The Work Orders list opens.'],['The work order page opens with "TP-S4-42 Line 1".'],['The Edit Line window opens.','Under Technicians it shows "TP-S4-42 Ana" and "Deleted user", each with an X.','It does not say "Deleted technician".'],['The names under Technicians are the same as in the picture.'],['The screenshot is saved for the record.'],['The window closes and nothing is saved.'],['The menu opens.'],['The browser\'s print preview opens.','Next to Labor, "TP-S4-42 Line 1" shows only "TP-S4-42 Ana".'],['The Labor row is the same as in the picture: no "Deleted user" and no "Deleted technician". The "Printed" date and time may differ.'],['The screenshot is saved for the record.'],['The print preview closes.']],
 why='Requirements version 44, S4-E5c: "Edit Line on every other line, the work order page, Schedule, prints and other reports stay as they are today." The live test 10008652 looks only at the work order page.'),
dict(key='INV-32',folder='STAGING',title="A deleted technician's shift reads the same on the Schedule as before",refs='SV-12778, S4-E5c, NO-OTHER',tail=['',NOW],pics=[B+'before-S2-69830-schedule-dec-28.png'],
 pre=["Sign in as a user whose role has 'Schedule → View', on staging, after this feature is deployed to staging.",LOC,W,
  'Work order S2-69830 is already on staging, with a shift on the Schedule on 12/28/2026 from 2:00 PM to 4:00 PM. The shift was for technician TP-S4-46 Dan, who was deleted on 12/28/2026, before staging had this feature. Do not move, change or delete the shift, and do not edit, reopen or invoice the work order.',
  'The attached picture shows the Schedule of 12/28/2026 on staging, after the technician was deleted and before this feature was deployed there.',Z,C%''],
 steps=['Click Schedule in the top menu.','Click "Day" at the top right.','In the small calendar at the left, show December 2026 with the arrows beside the month.','In the small calendar, click 28.','Scroll the list of people down to the last row, "UNASSIGNED".','Open the attached picture beside it.','Take a screenshot of the Schedule.'],
 exp=[['The Schedule opens.'],['The Schedule shows one day.'],['The calendar shows December 2026.'],['The date at the top reads "Mon, Dec 28".'],['The shift of "TP-S4-46 Customer" with "TP-S4-46 Line 1" is in the "UNASSIGNED" row, from 2 PM to 4 PM.','No row is named TP-S4-46 Dan, "Deleted user" or "Deleted technician".'],['The shift is in the same row, at the same time and with the same text as in the picture. The people above it may differ.'],['The screenshot is saved for the record.']],
 why='Requirements version 44, S4-E5c: Schedule stays as it is today. No live test looks at a deleted technician on the Schedule itself.')]
json.dump(dict(edits={'10008651':d},new=N,move=[]),open(H+'/LIST.json','w'),ensure_ascii=False,indent=1); bad=[]; props={}
for d in [d]+N:
    k=d['key']; cs=re.findall(r'S\d+-[RNE]\d+[a-z]?|MSG-\d+',d['refs']); bad+=[f'{k}: unknown code {c}' for c in cs if c not in L.CODE and c not in L.MSGS]
    if len(d['steps'])!=len(d['exp']): bad.append(f"{k}: {len(d['steps'])} steps {len(d['exp'])} results")
    if len(d['title'])>80 or ';' in d['title']: bad.append(k+' title')
    bad+=[x for x in L.check(collections.defaultdict(str,dict(key=k,title=d['title'],design=False,steps=d['steps'],res=d['exp'],pre=d['pre'],codes=cs,marker=d['tail'][-1],pics=[],held=False,sec='',notes=[])))]
    h=fx.dump(dict(d,pics='' if isinstance(d['pics'],list) else d['pics'])); props[k]={'fields':dict(title=h['title'],custom_preconds=h['preconditions'],custom_steps=h['steps'],custom_expected=h['expected'],refs=h['refs'])}
st=json.load(open(P+'/tms-2026-12-14/state.json')); bad+=[d['key']+' key used' for d in N if d['key'] in st['cases']]; bad+=[p+' missing' for d in N for p in d['pics'] if not os.path.exists(P+'/../../'+p)]
json.dump(props,open(H+'/gate/authoring/proposals.json','w'),ensure_ascii=False,indent=1); print('problems',bad)
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',H+'/gate','--sample','0'],capture_output=True,text=True); print('readiness exit',r.returncode,r.stdout[-1800:],r.stderr[-300:])
