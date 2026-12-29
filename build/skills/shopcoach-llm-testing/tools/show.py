import json,subprocess,sys,re
from concurrent.futures import ThreadPoolExecutor as T
def g(k):
    f=json.loads(subprocess.run(['curl','-s','-m','30',f'https://shopview.atlassian.net/rest/api/2/issue/{k}?fields=summary,status,description,comment,issuelinks,labels'],capture_output=True,text=True).stdout)['fields']
    d=re.sub(r'\|https?://[^\]]*\]',']',f['description'] or ''); d=re.sub(r'!.*?!','',d)
    d=re.sub(r'(?s)h3\. Steps to reproduce.*?(?=h3\.|\Z)|# .*?\n','',d); d=re.sub(r'\s*\n\s*','\n',d)
    c=[(x['author']['displayName'],re.sub(r'\s+',' ',re.sub(r'\|https?://[^\]]*\]',']',x['body']))[:500]) for x in f['comment']['comments']]
    return f"=== {k} [{f['status']['name']}] {f['summary']}\n{d[:1900]}\n"+'\n'.join('  C '+a+': '+b for a,b in c)
with T(8) as x: print('\n'.join(x.map(g,sys.argv[1:])))
