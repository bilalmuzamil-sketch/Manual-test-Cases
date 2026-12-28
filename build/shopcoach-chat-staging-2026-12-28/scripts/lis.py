import sys,subprocess; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
import urllib.parse as U
W=json.load(open('/tmp/coach/wo.json'))['wo']; out=[]
for k in (235,237):
    c,r=api('GET',f"/api/shopcoach/work-orders/{W[k]['id']}/live"); d=r.get('data',r); print(k,c,{a:(b if a!='token' else 'len '+str(len(b))) for a,b in d.items()})
    out.append((k,f"{d['hubUrl']}?topic={U.quote(d['topic'],safe='')}&authorization={d['token']}"))
n=subprocess.run(['grep','-rnohE',"'/api/notifications[a-z/-]*(mercure|live|token|hub|subscri)[a-z/-]*'",'/home/user/sv-staging/api/src'],capture_output=True,text=True).stdout.split(); print('ctl routes',n)
for k,u in out:
    p=subprocess.run(['curl','-sN','-m','6','-H','Last-Event-ID: earliest','-w','\n[%{http_code}]',u],capture_output=True,text=True).stdout; print(k,'stored:',p.count('data:'),re.sub(r'\s+',' ',p)[:300])
json.dump(out[1][1],open('/tmp/coach/lis.url','w'))
