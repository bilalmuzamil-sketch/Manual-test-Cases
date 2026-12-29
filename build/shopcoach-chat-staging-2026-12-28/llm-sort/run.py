import json,subprocess,sys
sys.path.insert(0,'.'); from plan import *
go='--go' in sys.argv
B='https://shopview.atlassian.net/rest/api/2/issue/'
def c(m,u,b=None):
    a=['curl','-s','-m','40','-X',m,'-w','\n%{http_code}','-H','Content-Type: application/json',u]
    if b is not None: a+=['-d',json.dumps(b)]
    t,_,s=subprocess.run(a,capture_output=True,text=True).stdout.rpartition('\n'); return int(s),(json.loads(t) if t.strip().startswith(('{','[')) else {})
cur={}
allk=set(KEEP)|set(TAG)|set(FUN)|set(OBS)|set(MOVE)
for k in sorted(allk):
    f=c('GET',B+k+'?fields=summary,status,reporter,comment')[1]['fields']; cur[k]=f
    assert f['reporter']['displayName']=='Bilal Muzamil',k
    assert f['status']['name']=='Open',(k,f['status']['name'])
json.dump(cur,open('before.json','w'))
T={}
for k in TAG: T[k]=cur[k]['summary'].replace('Shop Coach: ','Shop Coach [LLM]: ',1)
for k in OBS:
    if k not in FUNOBS: T[k]=cur[k]['summary'].replace('Shop Coach: ','Shop Coach [LLM]: ',1)
T.update(KEEP); T.update(FUN)
for k,v in sorted(T.items()): print(k,len(v),v)
if not go: sys.exit()
log=[]
def w(*a):
    r=c(*a); log.append((a[0],a[1],r[0])); assert r[0] in(200,201,204),(a,r); return r[1]
for k,v in T.items(): w('PUT',B+k,{'fields':{'summary':v}})
for k,v in MOVE.items(): print(k,'comment',w('POST',B+k+'/comment',{'body':v})['id'])
for k,(to,v) in OBS.items():
    print(k,'comment',w('POST',B+k+'/comment',{'body':v})['id'])
    if to: w('POST',B[:-6]+'issueLink',{'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':to}})
    ts=c('GET',B+k+'/transitions')[1]['transitions']; t=[x for x in ts if x['to']['name'].upper()=='OBSOLETE'][0]
    w('POST',B+k+'/transitions',{'transition':{'id':t['id']}})
json.dump(log,open('log.json','w'))
for k in sorted(allk):
    f=c('GET',B+k+'?fields=summary,status,resolution,comment')[1]['fields']
    print(k,f['status']['name'],(f['resolution'] or {}).get('name'),'|',f['summary'],'|',len(f['comment']['comments'])-len(cur[k]['comment']['comments']),'new comment', f['summary']==T.get(k,cur[k]['summary']))
