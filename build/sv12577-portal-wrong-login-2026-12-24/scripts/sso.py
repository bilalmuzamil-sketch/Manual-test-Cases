# staff sign-in to the portal, saved as a browser session. usage: sso.py [who]   (who: staff | admin)
import sys,time; import lib; from lib import *
who=sys.argv[1] if len(sys.argv)>1 else 'staff'; lib.J='/tmp/sv12577/jar_staff.txt' if who=='staff' else '/tmp/sv12577/jar.txt'
t=lib.api('POST','/api/token',{})[1]['data']['accessToken']; j=f'/tmp/sv12577/pj_{who}.txt'
if os.path.exists(j): os.remove(j)
r=subprocess.run(['curl','-s','-m','40','-c',j,'-b',j,'-X','POST',P+'/sso-login','-H','Authorization: Bearer '+t,'-H','Content-Type: application/json','-H','Accept: application/json','-d','{"returnJson":true,"portalType":"customer"}','-w','\n%{http_code}'],capture_output=True,text=True).stdout; print(who,r[:200])
ck=[]
for l in open(j):
    l=l.rstrip('\n'); h=l.startswith('#HttpOnly_'); l=l.replace('#HttpOnly_','')
    f=l.split('\t')
    if len(f)==7: ck.append(dict(name=f[5],value=f[6],domain=f[0],path=f[2],expires=float(f[4]) or -1,httpOnly=h,secure=f[3]=='TRUE',sameSite='Lax'))
json.dump({'cookies':ck,'origins':[]},open(f'/tmp/sv12577/prof/{who}.json','w')); os.chmod(f'/tmp/sv12577/prof/{who}.json',0o600); os.chmod(j,0o600)
