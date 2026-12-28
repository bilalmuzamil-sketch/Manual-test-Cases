import sys,subprocess; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
S0=json.load(open('/tmp/coach/orgset0.json'))
def cur():
    s=api('GET','/api/organizations/settings')[1]['data']; return s.get('settings',s)
try:
    r=api('POST','/api/organizations/settings/change',{**cur(),'autoApproveLines':True}); print('on',r[0],str(r[1])[:200],cur().get('autoApproveLines')); t=time.time()
    print(subprocess.run('DIRX=a2 timeout 32 node u10.mjs 207 </dev/null',shell=True,capture_output=True,text=True).stdout[:1200])
finally:
    r=api('POST','/api/organizations/settings/change',{**cur(),'autoApproveLines':S0['autoApproveLines']}); print('off',r[0]); time.sleep(1); print('restored equal',cur()==S0,'on for',int(time.time()-t),'s')
