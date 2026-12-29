import json,re,subprocess,sys; from concurrent.futures import ThreadPoolExecutor as TP
B='https://shopview.atlassian.net/rest/api/2/issue/'
LLM='15149 15150 15159 15190 15193 15195 15198 15215 15216 15218 15232 15262 15269 15276 15219 15249 15231 15274 15268 15151 15201'.split()
FUN='15096 15104 15105 15106 15107 15108 15124 15133 15137 15139 15148 15197 15199 15203 15204 15208 15210 15211 15213 15225 15226 15238 15247 15267 15270 15272 15200 15237 15156'.split()
def c(m,u,b=None):
    a=['curl','-s','-m','40','-X',m,'-H','Content-Type: application/json','-w','\n%{http_code}',u]+(['-d',json.dumps(b)] if b else []); o=subprocess.run(a,capture_output=True,text=True).stdout; t,_,s=o.rpartition('\n'); return int(s or 0),(json.loads(t) if t.strip().startswith('{') else t)
def one(x):
    n,p=x; k='SV-'+n; s,j=c('GET',B+k+'?fields=summary,status,reporter,updated'); old=j['fields']['summary']; core=re.sub(r'^(LLM|Functional):\s*','',old); core=re.sub(r'^Shop ?Coach\s*(\[LLM\])?\s*:?\s*','',core); new=f'{p}: Shop Coach: {core}'
    r=dict(k=k,old=old,new=new,rep=j['fields']['reporter']['displayName'],st=j['fields']['status']['name'],len=len(new))
    if '--go' in sys.argv and old!=new:
        r['put']=c('PUT',B+k,{'fields':{'summary':new}})[0]; s,j2=c('GET',B+k+'?fields=summary,status'); r['ok']=j2['fields']['summary']==new and j2['fields']['status']['name']==r['st']
    return r
with TP(6) as x: R=list(x.map(one,[(n,'LLM') for n in LLM]+[(n,'Functional') for n in FUN]))
json.dump(R,open('/tmp/coach/llm/ren-'+('go' if '--go' in sys.argv else 'dry')+'.json','w'),indent=1)
for r in R: print(r['k'],r['st'],r['rep'],r['len'],r.get('put',''),r.get('ok',''),r['new'][:110])
print(len(R),'reporters',{r['rep'] for r in R},'too long',[r['k'] for r in R if r['len']>250])
