import json,subprocess,sys
U='https://shopview.atlassian.net/rest/api/2/issue/'; key,*path=sys.argv[1:]
def cu(*a): return subprocess.run(['curl','-s','-m','30','-H','Content-Type: application/json',*a],capture_output=True,text=True).stdout
f=json.loads(cu(U+key+'?fields=customfield_10385,labels'))['fields']; b={'update':{'labels':[{'add':'QAcomplete'}]}}
if not f['customfield_10385']: b['fields']={'customfield_10385':[{'accountId':'712020:6d590212-5c9b-4135-ae11-277f3826110e'}]}
print(cu('-X','PUT','-d',json.dumps(b),'-w','%{http_code}',U+key))
for n in path:
    ts=json.loads(cu(U+key+'/transitions'))['transitions']; t=[x for x in ts if x['to']['name'].lower()==n.lower()]
    if not t: print('no transition to',n,[x['to']['name'] for x in ts]); break
    print(n,cu('-X','POST','-d',json.dumps({'transition':{'id':t[0]['id']}}),'-w','%{http_code}',U+key+'/transitions')[:200])
f=json.loads(cu(U+key+'?fields=status,labels,customfield_10385,resolution'))['fields']; print(key,f['status']['name'],f['labels'],[x['displayName'] for x in f['customfield_10385'] or []],(f['resolution'] or {}).get('name'))
