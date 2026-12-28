"""Rule 128: SV-15130, append a divider and the test links; nothing else in the ticket changes. QA lead, 28 Dec 2026: "Yes, add the links to the SV-15130 ticket"."""
import json,copy,requests,sys
U='https://shopview.atlassian.net/rest/api/3/issue/SV-15130'; A=('dummy','dummy'); before=json.load(open('SV-15130-description-before.json'))
get=lambda:requests.get(U,params={'fields':'description,summary,status,priority,parent,labels,attachment'},auth=A,timeout=30).json()['fields']
f0=get()
if f0['description']!=before: sys.exit('STOP: the description changed since the copy')
T=lambda s,h=None:{'type':'text','text':s,**({'marks':[{'type':'link','attrs':{'href':h}}]} if h else {})}
P=lambda *c:{'type':'paragraph','content':list(c)}; item=lambda *c:{'type':'listItem','content':[P(*c)]}
C='https://tms.shopview.com/cases/'; new=copy.deepcopy(before)
add=[{'type':'rule'},P({'type':'text','text':'Test cases for this issue:','marks':[{'type':'strong'}]}),
 {'type':'bulletList','content':[item(T('Case 1: '),T('C10008394: Editing an unfinished line does not put a deleted technician back on it',C+'10008394')),
  item(T('Case 2: '),T('C10008395: A new lead technician keeps the line after a deleted technician and an edit',C+'10008395'))]},
 P(T('Both are in the test run: '),T('Sales By Technician - Execution (run 90)','https://tms.shopview.com/runs/90'))]
new['content']+=add
r=requests.put(U,json={'fields':{'description':new}},auth=A,timeout=30); print('PUT',r.status_code,r.text[:300])
f1=get(); a=f1['description']; json.dump(a,open('SV-15130-description-after.json','w'),ensure_ascii=False,indent=1); n=len(before['content'])
print('old part unchanged',a['content'][:n]==before['content'],'| added',[x['type'] for x in a['content'][n:]],'| other fields same',all(f0[k]==f1[k] for k in f0 if k!='description'))
for x,y in zip(before['content'],a['content']):
    if x!=y: print('DIFF',json.dumps(x)[:300],'\n ->',json.dumps(y)[:300])
print(json.dumps(a['content'][n:])[:900])
