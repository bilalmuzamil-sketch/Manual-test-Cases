"""Sales by Technician: the 6 new tests and 3 corrections the QA lead approved on 27 Dec 2026, brought from PRD v38 to v40 (Chris's update of answer 29)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
CL=json.load(open(P+'/source-check-2026-12-26b/CHANGE-LIST.json')); C={d['key']:d for d in CL['create']}
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/27/2026'
for d in C.values(): d['automation']=AUTO; d['held']=False
STG="Sign in as a user whose role has 'Page Access → Reports', on staging, after this feature is deployed to staging and switched on for that shop."
a=C['S6-43']; a['preconditions'][0]=STG
a['preconditions'][2]='Pick a location and a range of dates of not more than one year with 8,000 to 10,000 lines in all. To check: "Download Expanded View (CSV)" for that range and count the line rows. If there are more than 10,000, pick an earlier end date.'
a['basis']+=['S6-R18c']; a['refs']+=', S6-R18c'
b=C['S6-44']; b['title']='Expand all above 10,000 lines loads the technicians on screen first'
b['preconditions']=[b['preconditions'][0],b['preconditions'][1],b['preconditions'][2],'How long the lines take is not part of this test: that is checked on staging, not on the QA site.']
i=next(n for n,s in enumerate(b['steps']) if 'double chevron' in s); b['steps'][i]='Click the double chevron in the column header row.'
b['expected'][i]['results']=['Every technician opens.','The technicians on screen right after the click have a loading indicator, then show their lines, without scrolling.','No message says that there are too many lines.']
b['basis']=['S6-R2b','S6-R18']; b['refs']='SV-13759, S6-R2b, S6-R18'
CL['staging_folder']=['S6-43','S6-45']
json.dump(CL,open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1)
for d in (a,b): print(d['title'],d['preconditions'],*zip(d['steps'],[e['results'] for e in d['expected']]),sep='\n  ')
