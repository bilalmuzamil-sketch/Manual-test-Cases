import sys; sys.path.insert(0,'/tmp/t78'); from t import *
d=json.load(open('/tmp/pt/jars/appB.json')); f=open('/tmp/t78/B.jar','w'); f.write('# Netscape HTTP Cookie File\n')
C=json.load(open('/tmp/cln/cookies-2026-12-28.json'))['sv_sso_session']; seen=set()
for c in d['cookies']:
    if 'shopview' in c['domain']: v=C if c['name']=='sv_sso_session' else c['value']; seen.add(c['name']); f.write(f"{'.'+c['domain'].lstrip('.')}\tTRUE\t/\tTRUE\t0\t{c['name']}\t{v}\n")
f.close(); print(seen); s=S('st',jar='/tmp/t78/B.jar'); r=s.api('GET','/api/staff/my-workplaces'); print(r[0],[x['name'] for x in r[1]['data']['collection']] if r[0]==200 else r[1])
T=s.taxes(); print([(x['name'],x['isDefault'],x['isDeletable']) for x in T])
