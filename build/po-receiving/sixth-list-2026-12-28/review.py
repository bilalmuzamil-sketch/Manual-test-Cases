import json,sys
D=json.load(open(f'out/DRAFTS-{sys.argv[1]}.json'))
seen=set()
for d in D:
    print('\n##',d['key'],d.get('action'),'|',d['title'],'|',d.get('refs'),'|',d.get('automation').replace('AUTOMATION: ','').replace('Not available on Build to test Yet - Last checked 12/28/2026','NOW'))
    for p in d['preconditions']:
        if p.startswith(('Work at one','Sign in as a user whose')) and p in seen: continue
        seen.add(p); print(' P',p)
    for i,s in enumerate(d['steps']):
        t=' / '.join(d['expected'][i]['results']); k=s+t
        if k in seen: print(' %d. ~'%(i+1)); continue
        seen.add(k); print(' %d. %s => %s'%(i+1,s,t))
