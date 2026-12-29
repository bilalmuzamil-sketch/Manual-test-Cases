import json; from concurrent.futures import ThreadPoolExecutor as T
s=open('/tmp/coach/q/asg.py').read(); exec(s[:s.index('from urllib')]); JOE='712020:aeca752b-ffe8-4165-80de-461d7eb74e83'; B='https://shopview.atlassian.net/rest/api/2/issue/'
D=[i for i in json.load(open('/tmp/coach/q/asg.json'))]; X=[i for i in D if i['fields']['status']['name']!='OBSOLETE' and (i['fields']['assignee'] or {}).get('accountId')!=JOE]
def one(i):
    g=lambda: c('GET',B+i['key']+'?fields=summary,status,assignee')[1]['fields']; a=g()
    if a['status']['name']=='OBSOLETE': return i['key'],'skipped, now obsolete',True
    p=c('PUT',B+i['key'],{'fields':{'assignee':{'accountId':JOE}}})[0]; b=g(); return i['key'],p,b['assignee']['accountId']==JOE and b['status']['name']==a['status']['name'] and b['summary']==a['summary']
with T(6) as x: R=list(x.map(one,X))
print(len(R),'moved, ok',sum(r[2] for r in R),[r for r in R if not r[2] or r[1]!=204])
