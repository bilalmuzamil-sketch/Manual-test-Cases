import requests,json,os,pickle
class Api:
    def __init__(s,env):
        s.env=env; s.S=requests.Session(); s.S.trust_env=True
        if env=='qa': s.app,s.b='https://sv8736.qa.shopview.com','https://sv8736api.qa.shopview.com'
        else: s.app,s.b='https://app.shopview.com','https://api.shopview.com'
        s.S.headers.update({'Origin':s.app,'Referer':s.app+'/','User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36'})
        pk=f'/tmp/sv8736/{env}.pk'
        if os.path.exists(pk): s.S.cookies.update(pickle.load(open(pk,'rb')))
        if env=='qa' and not os.path.exists(pk):
            d=json.load(open('/tmp/cln/cookies-2026-12-29.json')); s.S.cookies.set('sv_sso_session',d['sv_sso_session'],domain='.qa.shopview.com')
        st,_=s.g('/api/auth/me/fe-permissions')
        if st!=200:
            if env=='qa': r=s.p('/api/quick-login',{'key':'admin'})
            else:
                u,p=open('/tmp/prod/creds').read().split('\n')[:2]; r=s.p('/api/login',{'username':u.strip(),'password':p.strip()})
            print(env,'login',r[0]); os.umask(0o077); pickle.dump(s.S.cookies,open(pk,'wb'))
    def _o(s,r):
        try: return r.status_code,r.json()
        except Exception: return r.status_code,r.text[:300]
    def g(s,p,**q): return s._o(s.S.get(s.b+p,params=q or None,timeout=50))
    def p(s,p,d): return s._o(s.S.post(s.b+p,json=d,timeout=50))
def j(x,n=600): return json.dumps(x)[:n]
