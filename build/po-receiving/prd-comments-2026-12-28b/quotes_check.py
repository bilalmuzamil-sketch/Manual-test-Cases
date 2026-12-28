"""Every quoted text of Ammar's comment of 28 Dec against the live tests and the eighth list."""
import re,json
t=open('prd-comments-2026-12-28b/COMMENT-1105920184-2026-12-28.md').read()
B=json.load(open('eighth-list-2026-12-28/BASE.json')); B.update({c['key']:c for c in json.load(open('eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']})
N=lambda s:s.replace('’',"'").replace('“','"').replace('”','"').lower()
T={k:N(' \n '.join([c['title']]+c['preconditions']+c['steps']+[r for e in c['expected'] for r in e['results']])) for k,c in B.items()}
for m in re.finditer(r'(?ms)^(\d+)\. (.*?)(?=^\d+\. |\Z|^[A-J]\. )',t):
    for q in dict.fromkeys(re.findall(r'["“]([^"”]{6,})["”]',m[2])):
        r='.{1,60}?'.join(re.escape(x) for x in re.split(r'\[[^\]]*\]',N(q).rstrip('.')))
        h=[k for k,x in T.items() if re.search(r,x)]
        print(m[1],'|',q[:110],'|',len(h),h[:3])
