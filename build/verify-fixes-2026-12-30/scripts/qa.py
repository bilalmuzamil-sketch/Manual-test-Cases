# qa.py: C(site) -> api(method,path,body); site 'sv12410' | 'sv13755' | 'st'
import json,subprocess,os,time
CK=json.load(open('/tmp/cln/cookies-2026-12-29.json'))
def jar():
    c=CK if isinstance(CK,dict) else {x['name']:x['value'] for x in CK}; c=c.get('cookies',c); c=c if isinstance(c,dict) else {x['name']:x['value'] for x in c}; return c
class C:
    def __init__(s,site,key='admin'):
        s.site=site; s.api_='https://api.staging.shopview.com' if site=='st' else f'https://{site}api.qa.shopview.com'; s.app='https://app.staging.shopview.com' if site=='st' else f'https://{site}.qa.shopview.com'
        s.jar=f'/tmp/coach/acc/{site}_{key}.jar'; os.makedirs('/tmp/coach/acc',exist_ok=True); c=jar(); s.ck='sv_sso_session='+c['sv_sso_session']; s.tok=None
        r=s('POST','/api/quick-login',{'key':key}); s.login=r
        d=r[1].get('data',r[1]) if isinstance(r[1],dict) else {}; s.tok=d.get('token') if isinstance(d,dict) else None
    def __call__(s,m,p,b=None,t=60):
        a=['curl','-s','-m',str(t),'-b',s.jar,'-c',s.jar,'-H','Cookie: '+s.ck,'-H','Content-Type: application/json','-H','Accept: application/json','-H','Origin: '+s.app,'-w','\n%{http_code}','-X',m,s.api_+p]
        if s.tok: a+=['-H','Authorization: Bearer '+s.tok]
        if b is not None: a+=['-d',json.dumps(b)]
        o=subprocess.run(a,capture_output=True,text=True).stdout; x,_,c=o.rpartition('\n')
        try: x=json.loads(x)
        except Exception: x=x[:300]
        return int(c or 0),x
