import json,subprocess,urllib.parse as u
def q(jql,f):
    o=[];t=None
    while True:
        a=['curl','-s','-m','25','-G','https://shopview.atlassian.net/rest/api/3/search/jql','--data-urlencode','jql='+jql,'--data-urlencode','fields='+f,'--data-urlencode','maxResults=100']
        if t: a+=['--data-urlencode','nextPageToken='+t]
        d=json.loads(subprocess.run(a,capture_output=True,text=True).stdout); o+=d.get('issues',[]); t=d.get('nextPageToken')
        if not t: return o
I=q('project=SV AND reporter=712020:6d590212-5c9b-4135-ae11-277f3826110e AND created > -150d AND statusCategory != Done ORDER BY updated DESC','summary,status,assignee,labels,updated,comment')
from collections import Counter
print(len(I),Counter(i['fields']['status']['name'] for i in I))
def tx(n):
    if isinstance(n,dict): return n.get('text','')+(n.get('attrs',{}).get('text','') if n.get('type')=='mention' else '')+' '.join(tx(c) for c in n.get('content',[]))
    return ''
ME='712020:6d590212-5c9b-4135-ae11-277f3826110e'
for i in I:
    f=i['fields']; cs=f['comment']['comments']; oth=[c for c in cs if c['author'].get('accountId')!=ME]; st=f['status']['name']
    if st in('Open','Board Backlog') and not oth: continue
    print('\n'+i['key'],'|',st,'|',(f['assignee'] or {}).get('displayName'),'|',f['summary'][:110],'| upd',f['updated'][:16],'|',','.join(f['labels']))
    for c in cs[-2:]: print('    ',c['created'][:16],c['author']['displayName'],':',tx(c['body'])[:230].replace('\n',' '))
