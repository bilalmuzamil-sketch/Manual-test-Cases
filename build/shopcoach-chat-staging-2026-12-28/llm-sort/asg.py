import json,subprocess,sys
def c(m,u,b=None):
    o=subprocess.run(['curl','-s','-m','40','-X',m,'-H','Content-Type: application/json','-w','\n%{http_code}',u]+(['-d',json.dumps(b)] if b else []),capture_output=True,text=True).stdout; t,_,s=o.rpartition('\n'); return int(s or 0),(json.loads(t) if t.strip()[:1] in ('{','[') else t)
from urllib.parse import quote
j='project=SV AND reporter="712020:6d590212-5c9b-4135-ae11-277f3826110e" AND created>=-60d AND (parent=SV-13623 OR summary~"ShopCoach" OR summary~"\\"Shop Coach\\"") ORDER BY key'
R=[];tok=''
while 1:
    r=c('GET','https://shopview.atlassian.net/rest/api/2/search/jql?maxResults=100&fields=summary,status,assignee,resolution&jql='+quote(j)+(f'&nextPageToken={tok}' if tok else ''))[1]; R+=r['issues']; tok=r.get('nextPageToken')
    if not tok: break
print(len(R)); json.dump(R,open('/tmp/coach/q/asg.json','w'))
for i in R: f=i['fields']; print(i['key'],'|',f['status']['name'],'|',(f['assignee'] or {}).get('displayName'),'|',f['summary'][:80])
print([(u['displayName'],u['accountId'],u['active']) for u in c('GET','https://shopview.atlassian.net/rest/api/2/user/search?query=Joe%20Lynch')[1]])
