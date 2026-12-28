import sys; from kit import *
S=json.load(open('ids.json')); a=SV('A'); d=json.load(open('role_admin.json')); on=sys.argv[1]=='on'; f=[x['id'] for x in d['fe_permissions'] if on or x['code']!='customerPortalPageAccess']
c,r=a.api('GET','/api/roles/'+S['rid']); x=r['data']; r=a.api('PUT','/api/roles/'+S['rid'],{'id':S['rid'],'name':x['name'],'fePermissions':f,'organization':'2ef32cb7-62f3-409e-8e80-7f3147cf094d','viewMode':x['view_mode'],'crossToggles':x['cross_toggles'],'description':x['description'],'templateId':None,'version':x['version']})
n=a.api('GET','/api/roles/'+S['rid'])[1]['data']['fe_permissions']; print(r[0],'permission on:',any(y['code']=='customerPortalPageAccess' for y in n),len(n))
