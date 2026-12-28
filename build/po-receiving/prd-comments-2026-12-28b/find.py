import json,re,sys
B=json.load(open('/home/user/Manual-test-Cases/build/po-receiving/eighth-list-2026-12-28/BASE.json')); B.update({c['key']:c for c in json.load(open('/home/user/Manual-test-Cases/build/po-receiving/eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']})
T={k:' \n '.join([c['title']]+c['preconditions']+c['steps']+[r for e in c['expected'] for r in e['results']]).replace('’',"'") for k,c in B.items()}
def f(lab,*rs,n=7):
    h=[k for k,x in T.items() if all(re.search(r,x,re.I|re.S) for r in rs)]; print(f'## {lab}: {len(h)}'); [print('   ',k,'|',B[k]['title']) for k in h[:n]]
