import sys,subprocess; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
import urllib.parse as U
c,r=api('GET','/api/notifications/subscribe-token'); d=r.get('data',r); print(c,{a:(b if a!='token' and 'eyJ' not in str(b) else '<token>') for a,b in d.items()} if isinstance(d,dict) else str(d)[:80])
tok=next((b for b in d.values() if 'eyJ' in str(b)),None); tp=next((b for a,b in d.items() if 'opic' in a),None); hub='https://mercure.staging.shopview.com/.well-known/mercure'
if tp:
    p=subprocess.run(['curl','-sN','-m','6','-H','Last-Event-ID: earliest','-w','\n[%{http_code}]',f"{hub}?topic={U.quote(tp,safe='')}&authorization={tok}"],capture_output=True,text=True).stdout; print('notifications stored events',p.count('data:'),p.strip()[-6:])
