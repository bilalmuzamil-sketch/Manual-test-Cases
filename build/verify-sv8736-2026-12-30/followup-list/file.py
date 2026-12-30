import json,subprocess
U='https://shopview.atlassian.net/rest/api/'
def c(*a):
    o=subprocess.run(['curl','-s','-m','60','-H','X-Atlassian-Token: no-check',*a],capture_output=True,text=True).stdout
    return json.loads(o) if o.strip() else {}
J=('-H','Content-Type: application/json','-d'); b=open('description.txt').read()
r=c('-X','POST',*J,json.dumps({'fields':{'project':{'key':'SV'},'issuetype':{'id':'10008'},'summary':'Purchase Orders list: total is 1 cent too low when a part lands on half a cent','priority':{'name':'Medium'},'customfield_10153':{'id':'10121'},'customfield_10385':[{'accountId':'712020:84ecb06c-438d-4faa-b4c4-b1cba819f6a8'}],'description':b}}),U+'2/issue'); print(r); k=r['key']
for f in ('01-list-1-cent-too-low-hd.png','02-work-order-window-right-amount-hd.png'): print([a['filename'] for a in c('-X','POST','-F','file=@'+f,U+f'3/issue/{k}/attachments')])
print('desc',c('-X','PUT',*J,json.dumps({'fields':{'description':b}}),U+f'2/issue/{k}'))
print('link',c('-X','POST',*J,json.dumps({'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':'SV-8736'}}),U+'2/issueLink'))
print('link2',c('-X','POST',*J,json.dumps({'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':'SV-8747'}}),U+'2/issueLink'))
f=c(U+f'3/issue/{k}')['fields']; print(k,f['issuetype']['name'],f['status']['name'],f['priority']['name'],f['customfield_10153']['value'],[x['displayName'] for x in f['customfield_10385']],f.get('assignee'),[(l['type']['name'],(l.get('outwardIssue') or l.get('inwardIssue'))['key']) for l in f['issuelinks']],len(f['attachment']))
for n in f['description']['content']:
    t=json.dumps(n); m=[(x) for x in ('"type": "media"',) if x in t]; print(n['type'],n.get('attrs',''),len(n.get('content',[])),'MEDIA '+str(t.count('"type": "media"')) if m else '', ''.join(x.get('text','') for x in n.get('content',[]) if x.get('type')=='text')[:90])
