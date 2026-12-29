import json,subprocess
out=[];tok=None;n=0
while True:
    a=['curl','-s','-G','https://shopview.atlassian.net/rest/api/3/search/jql','--data-urlencode','jql=(parent = SV-13623 OR summary ~ "Shop Coach" OR summary ~ "ShopCoach" OR text ~ "ShopCoach" OR "Product Area" = "ShopCoach AI") AND created >= "2026-10-01" ORDER BY created DESC','--data-urlencode','fields=summary,status,reporter,created,description,comment','--data-urlencode','maxResults=100']
    if tok: a+=['--data-urlencode','nextPageToken='+tok]
    d=json.loads(subprocess.run(a,capture_output=True,text=True).stdout)
    if 'issues' not in d: print(d); break
    out+=d['issues']; tok=d.get('nextPageToken')
    if not tok or n>12: break
    n+=1
def tx(x):
    if isinstance(x,dict): return (x.get('text','')+' '.join(tx(v) for v in x.get('content',[]))+('\n' if x.get('type') in('paragraph','listItem','heading','tableRow') else ''))
    return ''
with open('all.txt','w') as f:
    for x in out:
        q=x['fields']; f.write(f"@@{x['key']} [{q['status']['name']}] {q['summary']}\n"+tx(q.get('description') or {})+'\n'+'\n'.join('C '+tx(c['body']) for c in q['comment']['comments'])+'\n')
print(len(out))
