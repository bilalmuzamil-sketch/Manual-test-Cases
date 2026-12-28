import sys; sys.path.insert(0,'/tmp/sv12577s'); import os; os.chdir('/tmp/sv12577s'); import lib,json
O='2ef32cb7-62f3-409e-8e80-7f3147cf094d'; lib.J='/tmp/sv12577s/jar_us.txt'; r=lib.api('GET','/api/organization/feature-flags?organization_id='+O); print('us',r[0]); mine=[f['name'] for f in r[1]['data']['features']] if r[0]==200 else None; print(mine)
