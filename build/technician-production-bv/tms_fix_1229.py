"""The 12 corrections the QA lead approved on 29 Dec 2026 ("Yes to all three, go with your recommendations"). usage: python3 tms_fix_1229.py <before.json> <out.json> [write]
STAFF1 / STAFF2 = staging technician names from the environment (kept out of the repo). Every replacement must match exactly once."""
import sys,re,json,os
sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS, no_ending
t=TMS(); B=json.load(open(sys.argv[1])); q='&#34;'; a='&#039;'; OUT={}
def exp(steps): return ''.join(f'<p><strong>Step {i}:</strong></p><ul>'+''.join(f'<li>{x}</li>' for x in (s if isinstance(s,list) else [s]))+'</ul>' for i,s in enumerate(steps,1))
def parts(h): return [re.findall(r'<li>(.*?)</li>',x,re.S) for x in re.split(r'<p><strong>Step \d+:</strong></p>',no_ending(h))[1:]]
ol=lambda s:'<ol>'+''.join(f'<li>{x}</li>' for x in s)+'</ol>'; lis=lambda h:re.findall(r'<li>(.*?)</li>',h,re.S)
def one(h,x,y): assert h.count(x)==1,(h.count(x),x[:90]); return h.replace(x,y)
READY='<p></p><p>Last checked against build v26.52.3-6efa9de (QA site sv13755) on 12/29/2026.</p><p>AUTOMATION: READY</p>'
STAG='<p></p><p>AUTOMATION: Not available on Build to test Yet - Last checked 12/29/2026</p>'
def put(i,pre=None,steps=None,expd=None,end=READY):
    c=B[str(i)]; e=expd if expd is not None else no_ending(c['expected']); OUT[i]={'preconditions':pre or c['preconditions'],'steps':steps or c['steps'],'expected':e+end}
P=lambda i:B[str(i)]['preconditions']; S=lambda i:lis(B[str(i)]['steps']); E=lambda i:parts(B[str(i)]['expected'])
# the three "cannot load" tests: internet off right after the click; run on staging
SIGN=f'Sign in as a user whose role has {a}Page Access → Reports{a}.'; SD=f'Switch to the location {q}South Dallas Service Center{q}'; W='Turn off your internet connection.'
def staging(i): p=one(P(i),SIGN,f'Sign in as a user whose role has {a}Page Access → Reports{a}, on staging, after this feature is deployed to staging.'); return one(p,SD,f'Switch to the location {q}Staging Heavy Duty - 9919{q}')
KNOW='<li>Know how to turn off your computer&#039;s internet connection (for example the Wi-Fi switch).</li>'
p=staging(10008149); p=re.sub(r'<li>This location has two full years.*?</li>',f'<li>This location has finished work all through last year. Pick one technician who has work there last year (for example {os.environ["STAFF1"]}).</li>',p)
p=one(p,KNOW,'<li>Have the switch for your computer&#039;s internet connection ready (for example the Wi-Fi switch): the lines load in about 2 seconds. If the lines show before the connection is off, turn it on again, reload the page and start again from step 1.</li>')
s=S(10008149); e=E(10008149); assert s[5]==W and 'chevron' in s[6]
s[5:7]=['Click the chevron on the row of the technician you picked.','Right away, before the lines show, turn off your internet connection.']; e[5:7]=[['Three blue dots show under the technician: the lines are loading.'],['The connection is off.']+e[6]]; put(10008149,p,ol(s),exp(e),STAG)
p=staging(10008150); p=re.sub(r'<li>This location has two full years.*?</li>','<li>This location has finished work all through last year and this month. If this month has none yet, first mark one line there Complete.</li>',p)
p=one(p,KNOW,'<li>Have the switch for your computer&#039;s internet connection ready (for example the Wi-Fi switch): last year loads in about 6 seconds. If last year shows before the connection is off, turn it on again, reload the page and start again from step 1.</li>')
s=S(10008150); e=E(10008150); assert s[3]==W and 'Last year' in s[4]
s[3:5]=[s[4],'Right away, before last year shows, turn off your internet connection.']; e[3:5]=[[f'{q}Last year{q} is picked and the report starts to load last year.'],['The connection is off. The Date panel is still open.']]; put(10008150,p,ol(s),exp(e),STAG)
p=staging(10008160); p=re.sub(r'<li>Pick the technician.*?</li>',f'<li>Pick a technician with more than 500 lines there last year (for example {os.environ["STAFF1"]} or {os.environ["STAFF2"]}): the lines then load part by part while you scroll.</li>',p)
p=re.sub(r'<li>Be ready to turn off.*?</li>','<li>Have the switch for your computer&#039;s internet connection ready (for example the Wi-Fi switch): the next lines load in about 2 seconds. If they show before the connection is off, turn it on again and go on scrolling to the next blue dots.</li>',p); assert 'the next lines load' in p
s=S(10008160); e=E(10008160); assert s[6]==W and s[7].startswith('Scroll down')
s[6:8]=['Scroll down through the lines. As soon as three blue dots show under the last line, turn off your internet connection.','Scroll down to the last line that is there.']; put(10008160,p,ol(s),exp(e),STAG)
# C10006378: three named locations
p=one(P(10006378),SIGN,f'Sign in as a user whose role has {a}Page Access → Reports{a} and who can open the three locations named below.')
p=one(p,'with every location chosen (50,613 on 12/26/2026)',f'with the locations {q}Test-SV-13755 Location C{q}, {q}South Dallas Service Center{q} and {q}Fort Worth Fleet Center{q} ticked')
s=S(10006378); e=E(10006378); assert s[5]==f'Click {q}Select all{q}.' and len(s)==9
s[5:6]=[f'Tick {q}South Dallas Service Center{q}.',f'Tick {q}Fort Worth Fleet Center{q}.']; e[5:7]=[['Two locations are ticked: this one and Test-SV-13755 Location C.'],['Three locations are ticked.'],[f'The panel closes and the Location chip reads {q}Location: 3 locations{q}.']]; put(10006378,p,ol(s),exp(e))
# C10006391
put(10006391,one(P(10006391),f'whose role has {a}Page Access → Reports{a}, at the test location.',f'whose role has {a}Page Access → Reports{a} and who can open at least two locations, at the test location. With two or more locations the Location chip shows, and the chips stand on their own line under the tabs.'))
# C10008610: ready-made invoices
p=f'<ul><li>Sign in as a user whose role has {a}Page Access → Reports{a} and who can open the locations {q}South Dallas Service Center{q} and {q}Fort Worth Fleet Center{q}.</li><li>Work at the location {q}South Dallas Service Center{q}: click the name at the top right → the button under {q}Change Location:{q} → South Dallas Service Center.</li>'+''.join(f'<li>{x}</li>' for x in lis(P(10008610))[1:3])+f'<li>The invoices are already on the test site, all of Nov 3, 2026 and with no technician: S2-19021 of South Dallas Service Center, S3-19000 (two lines) and S3-19046 of Fort Worth Fleet Center. Do not change them.</li></ul>'
s=S(10008610); s=s[:3]+[f'Tick {q}Fort Worth Fleet Center{q}.','Press Escape to close the panel.','Click the Invoiced tab.','Click the Date chip.','With the arrows beside the month and the year, show November 2026 in the calendar.','In the calendar, click November 3, 2026.','In the calendar, click November 3, 2026 again.',f'Click {q}Apply{q}.',f'Click the chevron on the {q}Unassigned{q} row.','Click the Invoice column header.','Click the Invoice column header again.']
e=E(10008610); e=e[:3]+[['Both locations are ticked.']]+e[4:6]+['The Date panel opens.','The calendar shows November 2026.','The start date is set.','The end date is set.','The report shows November 3, 2026.','The lines of S3-19000, S2-19021 and S3-19046 show.','The numbers run up: S3-19000, S2-19021, S3-19046. S2-19021 stands between the two S3 numbers: the prefix does not change the order.','The numbers run down: S3-19046, S2-19021, S3-19000.']; assert len(s)==len(e)==14; put(10008610,p,ol(s),exp(e))
# C10008627, C10008629, C10008647, C10008648
x='The Totals row reads the same as on My Timesheets: WO Hours 2.25, Internal Hours 1.00 and Total Hours 3.25 (2.25 &#43; 1.00).'; put(10008627,expd=one(no_ending(B['10008627']['expected']),x,x+' This page may leave out a closing zero: 1 is the same as 1.00.'))
x='<li>Prepare this case over two days of the same month.</li>'; put(10008629,one(P(10008629),x,f'<li>Have a department at this location with {q}Enable time clock?{q} on (Settings → Departments). TP-S11-38 Ana belongs to it (Settings → Staff, the department link on that row → Select Department → Enroll).</li>'+x))
put(10008647,one(P(10008647),'so clear Tech Time before you save. Open the line again and check that Tech Time is empty or 0.','so type 0 in Tech Time before you save (it cannot be left empty). Open the line again and check that Tech Time is 0.'))
put(10008648,one(P(10008648),f'signed in as another user whose role has {a}Page Access → Reports{a}, with the same location active',f'signed in as another user whose role has {a}Page Access → Reports{a} and who can open at least two locations, with the same location active'))
# retired
for i,why in((10008151,'the report is now on for every shop, so a shop with it switched off cannot be made'),(10008152,'the report and the My Timesheets card are now on for every shop, so a shop with them switched off cannot be made')):
    c=B[str(i)]; k=re.search(r'<p>Last checked against.*?</p>',c['expected']); put(i,end='<p></p>'+(k.group(0) if k else '')+f'<p>AUTOMATION: HOLD - retired on 12/29/2026 (QA lead): {why}</p>')
json.dump({str(i):{**B[str(i)],**v} for i,v in OUT.items()},open(sys.argv[2],'w')); print(len(OUT),'prepared')
if 'write' in sys.argv:
    for i,v in OUT.items():
        c=t.case(i); assert all(c[f]==B[str(i)][f] for f in('title','preconditions','steps','expected')),f'{i} changed meanwhile'
        t.update_case(i,{f:x for f,x in v.items() if x!=c[f]}); d=t.case(i); print(i,'written',all(d[f]==v[f] for f in v))
