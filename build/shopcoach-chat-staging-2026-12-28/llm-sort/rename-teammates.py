import json,subprocess,sys; from concurrent.futures import ThreadPoolExecutor as TP
B='https://shopview.atlassian.net/rest/api/2/issue/'; LLM=set('15092 15098 15142 15143 15144 15146 15191 15194 15205 15206 15207 15221 15222 15223 15251 15252 15253 15273'.split())
def c(m,u,b=None):
    o=subprocess.run(['curl','-s','-m','40','-X',m,'-H','Content-Type: application/json','-w','\n%{http_code}',u]+(['-d',json.dumps(b)] if b else []),capture_output=True,text=True).stdout; t,_,s=o.rpartition('\n'); return int(s or 0),(json.loads(t) if t.strip().startswith('{') else t)
K=[i['key'] for i in json.load(open('/tmp/coach/llm/tm.json'))]; assert LLM<={k[3:] for k in K}
def one(k):
    f=c('GET',B+k+'?fields=summary,status,reporter,parent,assignee')[1]['fields']; old=f['summary']; assert f['reporter']['displayName'].split()[0] in('Mudassir','Ahtasham')
    new=old if old.startswith(('LLM: ','Functional: ')) else ('LLM: ' if k[3:] in LLM else 'Functional: ')+old
    r=dict(k=k,old=old,new=new,n=len(new))
    if '--go' in sys.argv and old!=new:
        r['put']=c('PUT',B+k,{'fields':{'summary':new}})[0]; g=c('GET',B+k+'?fields=summary,status,reporter,parent,assignee')[1]['fields']; r['ok']=g['summary']==new and all((g.get(x) or {}).get('id')==(f.get(x) or {}).get('id') for x in('status','parent')) and (g.get('assignee') or {}).get('accountId')==(f.get('assignee') or {}).get('accountId')
    return r
with TP(6) as x: R=list(x.map(one,K))
json.dump(R,open('/tmp/coach/llm/rtm-'+('go' if '--go' in sys.argv else 'dry')+'.json','w'),indent=1,ensure_ascii=False)
print(len(R),'LLM',sum(r['new'].startswith('LLM') for r in R),'Functional',sum(r['new'].startswith('Func') for r in R),'max',max(r['n'] for r in R),'put',{r.get('put') for r in R},'ok',sum(bool(r.get('ok')) for r in R),[r['k'] for r in R if not r.get('ok')][:5])
