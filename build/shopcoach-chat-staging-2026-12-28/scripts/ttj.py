import json,subprocess,sys,re
c=json.load(open('/tmp/coach/tt.json')); H='; '.join(f'{k}={v}' for k,v in c.items())
def get(u,j=True):
    r=subprocess.run(['curl','-s','-m','25','-w','\n%{http_code}','-H','Cookie: '+H,'-H','Accept: '+('application/json' if j else 'text/html'),'-H','X-Requested-With: XMLHttpRequest','-A','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36','https://staging.teamtools.shopview.com'+u],capture_output=True,text=True).stdout
    b,_,s=r.rpartition('\n'); return s,b
