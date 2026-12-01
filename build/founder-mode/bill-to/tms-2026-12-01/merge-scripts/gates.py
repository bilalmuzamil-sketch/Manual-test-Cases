import json,re,sys
from collections import defaultdict,Counter
F=json.load(open(sys.argv[1]))
res=defaultdict(list); verbs_flag=[]
VERB=r'(?:open|click|pick|type|change|set|save|reload|expand|hover|tick|close|select|enter|submit|confirm|switch|scroll|resize|take|search|clear|send|delete|remove|add|print|export|reverse|create|issue|record|apply|go|press|tap|log|sign|find|look|wait|note|write|mark|replace|cancel|drag|copy|paste|refresh)'
def tester(e): return [e['title']]+e['preconditions']+e['steps']+[r for x in e['expected'] for r in x['results']]
pref=defaultdict(set)
for e in F:
    k=e['key']; 
    if e['action']=='delete': continue
    t=e['title']
    if len(t)>80: res['title>80'].append(k)
    if ';' in t: res['title;'].append(k)
    T='\n'.join(tester(e))
    if re.search(r'[Bb]locked',T) and re.search(r'mark (the |this |only this )?(test|case|check)?\s*(as )?[Bb]locked|mark[^.]{0,30}Blocked',T): res['blocked-line'].append(k)
    ns=[x['step'] for x in e['expected']]
    if sorted(ns)!=list(range(1,len(e['steps'])+1)) or len(ns)!=len(set(ns)): res['step-result-mismatch'].append((k,len(e['steps']),ns))
    if any(not x['results'] for x in e['expected']): res['empty-result'].append(k)
    for i,s in enumerate(e['steps'],1):
        if re.search(r'\b'+VERB+r'\b[^.]*\band (then )?'+VERB+r'\b',s,re.I): verbs_flag.append((k,i,s))
    if re.search(r'\b[Cc]ustomers? [A-DPQ]\b(?! to Z)|\b[Ww]ork orders? \d+[a-z]?\b|\b[Pp]art sales? \d+\b|\b[Pp]ayers? [A-D]\b',T): res['generic-names'].append((k,re.findall(r'\b[Cc]ustomers? [A-DPQ]\b(?! to Z)|\b[Ww]ork orders? \d+[a-z]?\b|\b[Pp]art sales? \d+\b|\b[Pp]ayers? [A-D]\b',T)[:3]))
    if re.search(r'Sign in as an Admin|signed in as an Admin|logged in as an Admin|logged in as an administrator|with the Admin role',T) and not e.get('note'): res['admin-no-note'].append(k)
    if re.search(r'Sign in as an Admin|signed in as an Admin|logged in as an|with the Admin role|logged in as an administrator',T): res['INFO admin sign-in (with note)'].append(k)
    if re.search(r'\bC?1000\d{4}\b|\bC10\d{5}\b',T): res['case-id-in-text'].append((k,re.findall(r'\bC?1000\d{4}\b|\bC10\d{5}\b',T)[:2]))
    if '<' in T or '>' in T: res['angle-brackets'].append(k)
    if e['action'] in('create','update') and not (e.get('refs') or '').strip(): res['no-refs'].append(k)
    if not e['automation'].startswith('AUTOMATION: '): res['automation'].append(k)
    if e['section_id'] is None and 'Design — how it looks' not in e['folder_path']: res['no-section'].append(k)
    if e['source_batch']=='C' and not e['title'].startswith('Design: '): res['design-title-prefix'].append(k)
    for p in set(re.findall(r'BT-[A-Z0-9]+-\d+',T)): pref[p].add(k)
    if re.search(r'You are logged in',T): res['old-logged-in-form'].append(k)
    if not e['pictures'] and not e.get('picture_note'): res['no-pictures-no-reason'].append(k)
    if any('after-p4-' in p for p in e['pictures']): res['superseded-picture'].append(k)
shared={p:sorted(v) for p,v in pref.items() if len(v)>1}
if shared: res['name-prefix-shared']=list(shared.items())
print('ENTRIES',len(F),Counter(e['action'] for e in F))
for g in ['title>80','title;','blocked-line','step-result-mismatch','empty-result','generic-names','admin-no-note','case-id-in-text','angle-brackets','no-refs','automation','no-section','design-title-prefix','name-prefix-shared','old-logged-in-form','no-pictures-no-reason','superseded-picture']:
    v=res.get(g,[]); print('%-28s %s %s'%(g,'PASS' if not v else 'FAIL %d'%len(v),'' if not v else v[:20]))
print('INFO admin sign-ins kept (all with note):',res.get('INFO admin sign-in (with note)'))
print('ONE-ACTION FLAGS (two verbs joined by "and", for re-read):',len(verbs_flag))
for f in verbs_flag: print('  ',f[0],'step',f[1],'::',f[2])
