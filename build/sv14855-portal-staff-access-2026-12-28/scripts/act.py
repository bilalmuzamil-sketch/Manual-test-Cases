import sys; from kit import *
S=json.load(open('/tmp/pt/ids.json')); a=SV('A')
def toggle(k): return a.api('POST','/api/iam/change-status',{'id':S[k]})[0]
def state(k): return next((x['is_active'] for x in a.api('GET','/api/staff?limit=100')[1]['data']['collection'] if x['id']==S[k]),None)
def setact(k,on):
    if state(k)!=on: toggle(k)
    return state(k)
if __name__=='__main__':
    c=sys.argv[1]
    if c=='off': print(setact(sys.argv[2],False))
    if c=='on': print(setact(sys.argv[2],True))
    if c=='sso': s=SV(sys.argv[2]); print(s.login(f'bilal.muzamil+sv12577{sys.argv[2]}@shopview.com',open('/tmp/pt/pw').read().strip()),s.portal())
    if c=='del':
        sid=next(x['staff_id'] for x in a.api('GET','/api/staff?limit=100')[1]['data']['collection'] if x['id']==S[sys.argv[2]]); r=a.api('DELETE','/api/staff/'+sid); print(r[0],'still listed:',state(sys.argv[2]) is not None)
