import sys,os,subprocess,json,time; sys.path.insert(0,'/tmp/sv12577/prod'); import pl
U='12306e81-4544-494f-a3f1-ab4d8f59d7e6'; em='<email>'; AJ='/tmp/coach/acc/prod-admin.jar'; ad=lambda m,p,b=None: pl.curl(m,pl.A+p,b,AJ)
def st(): return next(x['is_active'] for x in ad('GET','/api/staff?limit=300')[1]['data']['collection'] if x['id']==U)
if sys.argv[1]=='on':
    if not st(): print('switch',ad('POST','/api/iam/change-status',{'id':U})[0])
    print('active',st()); j='/tmp/pt/jars/prod-l.txt'; open(j,'w').write('')
    for f in ('/tmp/sv12577/prod/pw','/tmp/sv12577/pw'):
        r=pl.login(em,open(f).read().strip(),j); print('login',r[0]); 
        if r[0]==200: break
    t=pl.curl('POST',pl.A+'/api/token',{},j)[1]['data']['accessToken']; o='/tmp/pt/jars/po-prodl.txt'; open(o,'w').write(''); print(pl.curl('POST',pl.P+'/sso-login',{'returnJson':True,'portalType':'customer'},o,['Authorization: Bearer '+t]))
if sys.argv[1]=='off':
    if st(): print('switch',ad('POST','/api/iam/change-status',{'id':U})[0])
    print('active',st())
