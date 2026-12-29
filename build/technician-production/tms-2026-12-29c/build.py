"""Technician Production: one new staging test, INV-33 (Part Sales list prices). QA lead, 29 Dec 2026: "Your yes or no on one new staging test for the Part Sales list gap ... YES". Writes LIST.json only, never TMS.   python3 build.py"""
import json,os,sys,re,html,subprocess,collections
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path[:0]=[P+'/../testing-tools',P+'/source-check-2026-12-28d',P+'/authoring']
import fx, tp_lib as L
L.load_design_text()
B='build/technician-production/staging-before-2026-12-29/'
N=[dict(key='INV-33',folder='STAGING',title='The Part Sales list shows the same prices once the feature is on staging',refs='SV-12778, SV-13755, NO-OTHER',tail=['','AUTOMATION: Not available on Build to test Yet - Last checked 12/29/2026'],
 pics=[B+'BEFORE-Part-Sales-%s-oldest-first.png'%x for x in('all','Approved','Completed')],
 pre=["Sign in as a user whose role has 'Part Sales → View' and 'See Financial Data', on staging, after this feature is deployed to staging.",
  'Switch to the location "Staging Heavy Duty - 9919".','Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.',
  "Set your computer's time zone to Mountain Time (America/Edmonton), the time zone of Staging Heavy Duty - 9919.",
  'Make sure the Part Sales list was last left with no Status picked and with the highest number first (an arrow pointing down beside Number). The list remembers both.',
  'The three attached pictures show the list on staging on 29 Dec 2026, before this feature was deployed there, with the lowest number first: every part sale, then only Approved, then only Completed. The feature changes how ShopView works out the prices of part sales, so Total Price must stay the same.',
  'Compare under the same conditions as the pictures: the same location, the same user (Admin Shopview), and in the same sitting, with the list and its picture side by side. Keep a screenshot of both with the test result.',
  'Other people also work on staging. If a row is missing or a price differs, open that part sale and look for a change made after 29 Dec 2026. A difference that comes only from such a change is not a fail.'],
 steps=['Click Parts in the top menu.','Click Part Sales in the menu on the left.','Click the Number column header.','Open the attached picture BEFORE-Part-Sales-all-oldest-first.png beside the list.','Take a screenshot of the list.','Click the Status chip.','Click "Approved".','Press Escape to close the panel.','Open the attached picture BEFORE-Part-Sales-Approved-oldest-first.png beside the list.','Take a screenshot of the list.','Click the Status chip.','Click "Approved" again to untick it.','Click "Completed".','Press Escape to close the panel.','Open the attached picture BEFORE-Part-Sales-Completed-oldest-first.png beside the list.','Take a screenshot of the list.'],
 exp=[['The Parts pages open.'],['The Part Sales list opens.'],['The first row is P2-7.'],['Every row of the picture is in the list, in the same order, with the same Status and the same Total Price (for example P2-7 $1,213.55 and P2-16 $1,707.68).'],['The screenshot is saved for the record.'],
  ['The Status panel opens.'],['Approved is ticked.'],['The chip reads "Status: Approved" and the first row is P2-34.'],['Every row of the picture is in the list, in the same order, with the same Total Price (for example P2-34 $454.85 and P2-162 $938.14).'],['The screenshot is saved for the record.'],
  ['The Status panel opens.'],['Approved is not ticked.'],['Completed is ticked.'],['The chip reads "Status: Completed" and the first row is P2-209.'],['Every row of the picture is in the list, in the same order, with the same Total Price (for example P2-209 $160.84 and P2-243 $659.75).'],['The screenshot is saved for the record.']],
 why="The feature's code changes the shared part that works out the prices of the Part Sales list, and no test looked at that list. Requirements: nothing else changes.")]
json.dump(dict(edits={},new=N,move=[]),open(H+'/LIST.json','w'),ensure_ascii=False,indent=1); json.dump({},open(H+'/live-before.json','w')); bad=[]; props={}
for d in N:
    k=d['key']; cs=re.findall(r'S\d+-[RNE]\d+[a-z]?|MSG-\d+',d['refs']); bad+=[f'{k}: unknown code {c}' for c in cs if c not in L.CODE and c not in L.MSGS]
    if len(d['steps'])!=len(d['exp']): bad.append(f"{k}: {len(d['steps'])} steps {len(d['exp'])} results")
    if len(d['title'])>80 or ';' in d['title']: bad.append(k+' title')
    bad+=[x for x in L.check(collections.defaultdict(str,dict(key=k,title=d['title'],design=False,steps=d['steps'],res=d['exp'],pre=d['pre'],codes=cs,marker=d['tail'][-1],pics=[],held=False,sec='',notes=[])))]
    h=fx.dump(dict(d,pics='' if isinstance(d['pics'],list) else d['pics'])); props[k]={'fields':dict(title=h['title'],custom_preconds=h['preconditions'],custom_steps=h['steps'],custom_expected=h['expected'],refs=h['refs'])}
st=json.load(open(P+'/tms-2026-12-14/state.json')); bad+=[d['key']+' key used' for d in N if d['key'] in st['cases']]; bad+=[p+' missing' for d in N for p in d['pics'] if not os.path.exists(P+'/../../'+p)]
json.dump(props,open(H+'/gate/authoring/proposals.json','w'),ensure_ascii=False,indent=1); print('problems',bad)
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',H+'/gate','--sample','0'],capture_output=True,text=True); print('readiness exit',r.returncode,r.stdout[-1800:],r.stderr[-300:])
