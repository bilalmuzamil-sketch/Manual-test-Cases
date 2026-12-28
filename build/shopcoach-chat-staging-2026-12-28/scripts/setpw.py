import json,subprocess,secrets,os,urllib.parse
ck=json.load(open('/tmp/cln/cookies-2026-12-28.json')); C='; '.join(f'{k}={v}' for k,v in ck.items() if k!='PHPSESSID')
pw='Zz'+secrets.token_urlsafe(12)+'9!'; e=json.load(open('me.json'))['email']
def c(p,b,cookie=C):
    r=subprocess.run(['curl','-s','-m','30','-X','POST','https://api.staging.shopview.com'+p,'-H','Origin: https://app.staging.shopview.com','-H','Content-Type: application/json','-H','Accept: application/json','-H','User-Agent: Mozilla/5.0','-H','Cookie: '+cookie,'-d',json.dumps(b),'-w','\n%{http_code}'],capture_output=True,text=True).stdout; return r[-4:].strip(),r[:200]
import sys; tok=sys.argv[1]
print('reset',c('/api/reset-password?username='+urllib.parse.quote(e)+'&token='+tok,{'new_password':pw,'confirmed_password':pw})); f='/tmp/coach/pw.txt'; open(f,'w').write(pw); os.chmod(f,0o600)
print('login',c('/api/login',{'username':e,'password':pw})[0])
