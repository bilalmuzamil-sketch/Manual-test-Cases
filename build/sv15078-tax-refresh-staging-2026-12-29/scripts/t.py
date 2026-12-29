import json,subprocess,sys,os,time,statistics as st
from concurrent.futures import ThreadPoolExecutor as TP
os.umask(0o077)
class S:
    def __init__(s,E,jar=None):
        s.E=E; s.A={'prod':'https://api.shopview.com','st':'https://api.staging.shopview.com','old':'https://sv13755api.qa.shopview.com'}[E]; s.O={'prod':'https://app.shopview.com','st':'https://app.staging.shopview.com','old':'https://sv13755.qa.shopview.com'}[E]; s.J=jar or f'/tmp/t78/{E}.jar'; s.f=f'/tmp/t78/{E}.json'
        s.R=json.load(open(s.f)) if os.path.exists(s.f) else {'co':{},'wo':{},'tax':{},'adr':{}}
    def save(s): json.dump(s.R,open(s.f,'w'),indent=1)
    def api(s,m,p,b=None,q=False):
        a=['curl','-s','-g','-m','170','-X',m,'-b',s.J,'-H','Accept: application/json','-H','Content-Type: application/json','-H','Origin: '+s.O,'-w','\n%{http_code} %{time_starttransfer}',s.A+p]
        if b is not None: a+=['-d',json.dumps(b)]
        o=subprocess.run(a,capture_output=True,text=True).stdout; t,_,c=o.rpartition('\n')
        try:t=json.loads(t)
        except Exception:pass
        c,s.t=(c.split()+['0','0'])[:2]; c=int(c); s.t=float(s.t)
        if c>=300 and not q: print('  !',s.E,m,p[:80],c,str(t)[:300],flush=True)
        return c,t
    def timed(s,m,p,b=None):  # own timing, safe in threads
        a=['curl','-s','-g','-m','170','-X',m,'-b',s.J,'-H','Accept: application/json','-H','Content-Type: application/json','-H','Origin: '+s.O,'-o','/dev/null','-w','%{http_code} %{time_starttransfer} %{time_connect} %{time_appconnect}',s.A+p]
        if b is not None: a+=['-d',json.dumps(b)]
        o=subprocess.run(a,capture_output=True,text=True).stdout.split(); return int(o[0]),float(o[1])-float(o[3])
    def login(s,key='admin'):
        if s.E in ('st','old'):
            C=json.load(open('/tmp/cln/cookies-2026-12-28.json'))['sv_sso_session']; open(s.J,'w').write(f'# Netscape HTTP Cookie File\n{'.staging' if s.E=='st' else '.qa'}.shopview.com\tTRUE\t/\tTRUE\t0\tsv_sso_session\t{C}\n'); p,b='/api/quick-login',{'key':key}
        else:
            open(s.J,'w').write('# Netscape HTTP Cookie File\n'); u,pw=open('/tmp/prod/creds').read().strip().split('\n')[:2]; p,b='/api/login',{'username':u,'password':pw}
        r=subprocess.run(['curl','-s','-m','40','-b',s.J,'-c',s.J,'-H','Content-Type: application/json','-H','Origin: '+s.O,'-d',json.dumps(b),'-w','\n%{http_code}',s.A+p],capture_output=True,text=True).stdout[-3:]
        W=s.api('GET','/api/staff/my-workplaces')[1]['data']['collection']; w=next((x for x in W if 'Heavy Duty' in x['name']),W[0]); s.api('POST','/api/iam/change-location',{'workplace_id':w['id'],'workplace_timezone':w['timezone']}); s.R['w']=w['id']; s.R['wn']=w['name']; s.W=W; s.save(); return r
    def taxes(s): return s.api('GET','/api/taxes?pagination[rowsPerPage]=5000')[1]['data']['collection']
    def mktax(s,n,pct=5): return s.api('POST','/api/taxes',{'name':n,'isEnabledLabor':True,'isEnabledParts':True,'isEnabledShopSupplies':True,'isDefault':False,'rates':[{'name':'R','percentage':pct}]})
    def shipto(s,wo,adr=None): return ('POST',f'/api/work-orders/{wo}/ship-to',{'mode':'saved','ship_to_address_id':adr} if adr else {'mode':'customer'})
    def wo(s,co,ct,veh):
        c,r=s.api('POST','/api/work-orders/create',{'company_id':co,'customer_id':ct,'vehicle_id':veh,'workplace_id':s.R['w'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True}); return r['data']['work_order_id']
    def view(s,i): return s.api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']
