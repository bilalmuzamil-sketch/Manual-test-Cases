import json,subprocess,os
A='https://sv12577api.qa.shopview.com'; P='https://shopview-portal-feature-branch-xn74b9.laravel.cloud'
C=json.load(open('/tmp/cln/cookies.json')); J='/tmp/sv12577/jar.txt'
def seed():
    open(J,'w').write('# Netscape HTTP Cookie File\n'+''.join(f'.qa.shopview.com\tTRUE\t/\tTRUE\t0\t{k}\t{v}\n' for k,v in C.items() if k!='PHPSESSID')); os.chmod(J,0o600)
def api(m,path,body=None,t=40,save=False):
    a=['curl','-s','-g','-m',str(t),'-X',m,'-b',J,*(['-c',J] if save else []),'-H','Accept: application/json','-H','Content-Type: application/json','-H','Origin: https://sv12577.qa.shopview.com','-w','\n%{http_code}',A+path]
    if body is not None: a+=['-d',json.dumps(body)]
    o=subprocess.run(a,capture_output=True,text=True).stdout; b,_,c=o.rpartition('\n')
    try: b=json.loads(b)
    except Exception: pass
    return int(c or 0),b
def login():
    seed(); return api('POST','/api/quick-login',{'key':'admin'},save=True)
