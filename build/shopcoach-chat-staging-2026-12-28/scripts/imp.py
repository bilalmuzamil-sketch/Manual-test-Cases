import json,subprocess,urllib.parse,re
c=json.load(open('/tmp/coach/tt.json')); H='; '.join(f'{k}={v}' for k,v in c.items()); out={}
for n,i in (('t001',4530280),('ab',1842885)):
    r=subprocess.run(['curl','-s','-m','25','-X','POST','-H','Cookie: '+H,'-H','Accept: application/json','-H','X-Requested-With: XMLHttpRequest','-H','X-XSRF-TOKEN: '+urllib.parse.unquote(c['XSRF-TOKEN']),'-A','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36','--form-string',f'resources={i}','https://staging.teamtools.shopview.com/nova-api/staff/action?action=impersonate-user'],capture_output=True,text=True).stdout
    m=re.search(r'impersonate-user[\\/]+([0-9a-f-]{36})',r); print(n,re.sub(r'\s+',' ',r)[:220]); 
    if m: out[n]=m.group(1)
json.dump(out,open('/tmp/coach/imp.json','w'))
