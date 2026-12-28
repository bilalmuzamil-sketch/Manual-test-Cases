import json,sys,os,subprocess; import lib; from lib import *
lib.J='/tmp/sv12577s/jar_us.txt'; loc,prof=sys.argv[1],sys.argv[2]
open(lib.J,'w').write('# Netscape HTTP Cookie File\n'+f'.staging.shopview.com\tTRUE\t/\tTRUE\t0\tsv_sso_session\t{C["sv_sso_session"]}\n'); os.chmod(lib.J,0o600)
pw=open('pw').read().strip(); r=lib.api('POST','/api/login',{'username':'bilal.muzamil+sv12577us@shopview.com','password':pw},save=True); print('login',r[0], str(r[1])[:120] if r[0]!=200 else '')
L={'TX':('cf5a19fb-9d9a-4313-88f3-dcd23b88d0ca','America/Chicago'),'CA':('ac249550-af4c-4584-977d-f3c3085e7c18','America/Los_Angeles')}[loc]
print('loc',lib.api('POST','/api/iam/change-location',{'workplace_id':L[0],'workplace_timezone':L[1]},save=True)[0])
sys.argv=['x',prof]; src=open('sso_us.py').read().replace("lib.J='/tmp/sv12577s/jar_staff.txt' if who=='staff' else '/tmp/sv12577s/jar_us.txt' if who=='us' else '/tmp/sv12577s/jar.txt'",'pass'); exec(src)
