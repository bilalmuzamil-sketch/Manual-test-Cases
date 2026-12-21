import json,re,sys
D=json.load(open('/home/user/Manual-test-Cases/build/po-receiving/drafts/DRAFTS-W9-2026-12-21.json'))
bad=0
BAN=[r'\{',r'\}',r'For example:',r'Scenario:',r'\bBlocked\b',r'ask your QA lead',r'\bS\d{1,2}-[RNE]\d+',r'\bC\d{5,6}\b',r'\bW9-Q\d',r'\bproperly\b',r'\bcorrectly\b',r'looks? (good|fine|nice)',r'\bappropriate\b',r'as expected',r'\bTBD\b']
for c in D['cases']:
    k=c['key']; e=[]
    t=c['title']
    if not t.startswith('Design: '): e.append('prefix')
    if len(t)>80: e.append(f'title {len(t)}')
    if ';' in t: e.append('semicolon')
    if [x['step'] for x in c['expected']]!=list(range(1,len(c['steps'])+1)): e.append('step numbering')
    if any(not x['results'] for x in c['expected']): e.append('empty result')
    if not c['automation'].startswith('AUTOMATION: '): e.append('automation')
    tester=' '.join(c['preconditions']+c['steps']+[r for x in c['expected'] for r in x['results']])
    for b in BAN:
        if re.search(b,tester): e.append('banned '+b)
    for m in re.finditer(r'PR-D-(\d\d)',tester):
        if 'PR-D-'+m.group(1)!=k: e.append('foreign record '+m.group(0))
    for s in c['steps']:
        if re.search(r'\b(and then|, then| then )\b',s): e.append('two actions? '+s[:60])
    for p in c['pictures']:
        import os
        if not os.path.exists('/home/user/Manual-test-Cases/'+p): e.append('missing picture '+p)
    if c['held'] and 'waiting on the PO' not in c['automation']: e.append('held automation')
    if not c['refs']: e.append('refs')
    if e: bad+=1; print(k,e)
print('cases',len(D['cases']),'with problems',bad)
sys.exit(1 if bad else 0)
