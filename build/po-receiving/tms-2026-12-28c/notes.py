#!/usr/bin/env python3
"""After the sixth-list write: entries of run 99 not on the newest version, live tests not in the run and why, then (--apply) the currency note and the run description."""
import sys,json,re,os
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../testing-tools')
from tms_client import TMS
t=TMS(log_path=H+'/ops-sixth.jsonl'); L=json.load(open(H+"/../sixth-list-2026-12-28/live-cases.json"))
it={i['case_id']:i for i in t.get_all('/runs/99/items')}
old=[c for c,i in it.items() if not i.get('is_latest_version')]
for c in old:
    g=t.case(c); g=g.get('data',g); print('older version in run:',c,'live v',g['version_no'],'by',g['updated_by'],g['updated_at'],'| earlier today v',L.get(str(c),{}).get('version_no'),'|',g['title'],{k:v for k,v in it[c].items() if 'version' in k})
F=json.load(open(H+'/../tms-2026-12-21/state.json'))['folders']; inv={v:k for k,v in F.items()}
allc=[c for s in F.values() for c in t.cases(1,section_id=s)] if '--count' in sys.argv else []
if allc:
    out=[c for c in allc if c['id'] not in it]; dev=[c for c in out if c['section_id']==F['Developer or automated checks']]
    print('live',len(allc),'in run',sum(c['id'] in it for c in allc),'out',len(out),'developer folder',len(dev),'other',[(c['id'],c['title'][:60]) for c in out if c not in dev])
    print('in run but in the developer folder',[c['id'] for c in allc if c['id'] in it and c['section_id']==F['Developer or automated checks']])
if '--apply' in sys.argv:
    print(t.update_section(10000234,description='<p>Test cases are current as of 12/28/2026. Before you start testing, check whether the PRD, design or any other source has changed since then; if it has, update the test cases first.</p>')[0])
    d=open(H+'/run-description.txt').read(); print(t.call('PATCH','/runs/99',{'description':d})[0]); r=t.call('GET','/runs/99')[1]; r=r.get('data',r); print(r['description'],r['name'])
