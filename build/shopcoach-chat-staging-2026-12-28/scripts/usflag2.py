import sys,os,json,subprocess; sys.path.insert(0,'/tmp/sv12577s'); os.chdir('/tmp/sv12577s'); import lib
O='2ef32cb7-62f3-409e-8e80-7f3147cf094d'; U='/tmp/sv12577s/jar_c4.txt'; lib.J=U; cur=[f['name'] for f in lib.api('GET','/api/organization/feature-flags?organization_id='+O)[1]['data']['features']]
print('was',cur); cur=[x for x in cur if x not in sys.argv[1:]]
lib.J='/tmp/sv12577s/jar.txt'; print('admin',lib.login()[0]); tok=lib.api('POST','/api/token',{})[1]['data']['accessToken']; ids={f['name']:f['id'] for f in lib.api('GET','/api/feature-flags')[1]['data']['featureFlags']}
W=cur+sys.argv[1:]; r=subprocess.run(['curl','-s','-m','30','-X','POST','https://api.staging.shopview.com/api/organization/feature-flags','-H','Authorization: Bearer '+tok,'-b',lib.J,'-H','Accept: application/json','-H','Content-Type: application/json','-H','Origin: https://app.staging.shopview.com','-w','\n%{http_code}','-d',json.dumps({'organization_id':O,'feature_flag_ids':[ids[x] for x in W]})],capture_output=True,text=True).stdout; print(r[-120:])
lib.J=U; print('now',[f['name'] for f in lib.api('GET','/api/organization/feature-flags?organization_id='+O)[1]['data']['features']])
