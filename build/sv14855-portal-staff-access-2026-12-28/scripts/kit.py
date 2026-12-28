import json,subprocess,os,re,html,time,urllib.parse as U
API='https://api.staging.shopview.com'; PORT='https://staging.portal.shopview.com'; D='/tmp/pt/jars/'; os.makedirs(D,exist_ok=True)
C=json.load(open('/tmp/cln/cookies-2026-12-28.json'))
def _r(a,t):
    o=subprocess.run(['curl','-s','-g','-m',str(t),'-w','\n%{http_code}\t%{redirect_url}\t%{url_effective}',*a],capture_output=True,text=True,errors='replace').stdout; b,_,c=o.rpartition('\n'); c=c.split('\t'); return int(c[0] or 0),b,c[1],c[2]
class SV:
    def __init__(s,n): s.j=D+'sv-'+n+'.txt'; s.n=n
    def fresh(s): open(s.j,'w').write('# Netscape HTTP Cookie File\n'+f'.staging.shopview.com\tTRUE\t/\tTRUE\t0\tsv_sso_session\t{C["sv_sso_session"]}\n')
    def api(s,m,p,b=None,t=40):
        a=['-X',m,'-b',s.j,'-c',s.j,'-H','Accept: application/json','-H','Content-Type: application/json','-H','Origin: https://app.staging.shopview.com']
        if b is not None: a+=['-d',json.dumps(b)]
        c,x,_,_=_r(a+[API+p],t)
        try: x=json.loads(x)
        except Exception: pass
        if c>=400: print('  !',s.n,m,p[:70],c,str(x)[:220])
        return c,x
    def login(s,u,p): s.fresh(); return s.api('POST','/api/login',{'username':u,'password':p})[0]
    def quick(s): s.fresh(); return s.api('POST','/api/quick-login',{'key':'admin'})[0]
    def portal(s,p=None):
        c,x=s.api('POST','/api/token',{}); p=p or PO(s.n); p.clear()
        if c!=200: return c,None
        r=_r(['-b',p.j,'-c',p.j,'-X','POST','-H','Authorization: Bearer '+x['data']['accessToken'],'-H','Content-Type: application/json','-H','Accept: application/json','-d','{"returnJson":true,"portalType":"customer"}',PORT+'/sso-login'],40); return r[0],(r[1][:300])
class PO:
    ver=None
    def __init__(s,n): s.j=D+'po-'+n+'.txt'; s.n=n
    def clear(s): open(s.j,'w').write('')
    def x(s):
        for l in open(s.j):
            f=l.rstrip('\n').split('\t')
            if len(f)==7 and f[5]=='XSRF-TOKEN': return U.unquote(f[6])
        return ''
    def get(s,p,follow=True):
        c,b,r,u=_r((['-L'] if follow else [])+['-b',s.j,'-c',s.j,PORT+p if p.startswith('/') else p],40); m=re.search(r'<script[^>]*data-page[^>]*>(.*?)</script>',b,re.S)
        d={}
        if m:
            try: d=json.loads(m.group(1))
            except Exception: 
                try: d=json.loads(m.group(1))
                except Exception: pass
        if d.get('version'): PO.ver=d['version']
        return dict(code=c,comp=d.get('component'),props=d.get('props',{}),url=u.replace(PORT,''),redir=r.replace(PORT,''),raw=b)
    def send(s,m,p,b=None,files=None,inertia=True):
        a=['-X',m,'-b',s.j,'-c',s.j,'-H','X-XSRF-TOKEN: '+s.x(),'-H','X-Requested-With: XMLHttpRequest','-H','Accept: text/html, application/xhtml+xml' if inertia else 'Accept: application/json']
        if inertia: a+=['-H','X-Inertia: true','-H','X-Inertia-Version: '+(PO.ver or '')]
        if files: 
            for k,v in (b or {}).items(): a+=['-F',f'{k}={v}']
            for k,v in files: a+=['-F',f'{k}=@{v}']
        elif b is not None: a+=['-H','Content-Type: application/json','-d',json.dumps(b)]
        c,x,r,u=_r(a+[PORT+p],40)
        try: x=json.loads(x)
        except Exception: pass
        return c,x,r.replace(PORT,'')
