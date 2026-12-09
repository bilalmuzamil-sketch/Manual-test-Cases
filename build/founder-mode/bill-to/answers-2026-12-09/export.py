import sys,json
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t=TMS(); want={}
def walk(nodes,path,inside):
    for n in nodes:
        p=path+[n['name']]; ins=inside or n['id']==10000025
        if ins: want[n['id']]=' > '.join(p)
        walk(n.get('children',[]),p,ins)
walk(t.tree(1),[],False)
out=[]
for sid,path in want.items():
    for c in t.get_all('/projects/1/cases',{'section_id':sid}):
        d=t.case(c['id']); d=d.get('data',d); d['folder_path']=path; out.append(d)
json.dump(out,open('tms-live-2026-12-09b.json','w'),indent=1,ensure_ascii=False)
json.dump(want,open('folders-2026-12-09b.json','w'),indent=1,ensure_ascii=False)
import collections
print(len(out),'cases', collections.Counter(c['created_by'] for c in out), len(want),'folders')
print(collections.Counter(c['folder_path'].split(' > ')[-1] for c in out).most_common(40))
