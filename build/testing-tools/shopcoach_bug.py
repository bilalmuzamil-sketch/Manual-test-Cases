#!/usr/bin/env python3
"""File one ShopCoach bug the way the QA lead asked (28 Dec 2026), then post ONLY its link in Stefan's Slack thread.
usage: shopcoach_bug.py bug.json   {"title": "...", "body": wiki text, "image": path, "dup_words": ["..",".."], "relates": ["SV-.."]}
Prints ShopCoach tickets of the last 45 days containing any dup word and STOPS unless --go is given. Title gets "LLM: Shop Coach: " or "Functional: Shop Coach: " by kind (QA lead, 29 Dec 2026)."""
import json,subprocess,sys,re
B='https://shopview.atlassian.net/rest/api/2'; ST='712020:aeca752b-ffe8-4165-80de-461d7eb74e83'  # Joe Lynch (QA lead, 29 Dec 2026; was Stefan)
CH,TS='C09C14ESM6Z','1798456546.825439'
def c(*a):
    o=subprocess.run(['curl','-s','--compressed','-m','90','-w','\n%{http_code}',*a],capture_output=True,text=True).stdout; b,_,s=o.rpartition('\n'); return s,(json.loads(b) if b.strip() else {})
J=lambda m,u,b: c('-X',m,'-H','Content-Type: application/json; charset=utf-8','-d',json.dumps(b),u)
d=json.load(open(sys.argv[1])); kind=d.get('kind')  # "functional" (wrong in the same way every time, or a screen/save/permission/calculation fault) or "llm" (how a message is read or worded)
if kind not in ('functional','llm'): sys.exit('add "kind": "functional" or "llm"')
if kind=='llm' and '--new-llm' not in sys.argv: sys.exit('LLM finding: add it as a comment to an open "LLM: Shop Coach" ticket. New ticket only for a new kind of problem that puts wrong work or money on the order: add --new-llm')
b=d['body']  # layout asked for by the QA lead, 29 Dec 2026 (build/skills/shopcoach-llm-testing/RULES-AND-LESSONS.md): no "Description" heading, no code part
bad=[w for w in ('h2. Description','h3. ','in the code','.php','.vue','/blob/') if w in b]+['missing: '+w for w in ('h2. Steps to Reproduce','*Actual Result:*','*Expected Result:*','h2. Screenshots','h2. Environment','h2. Sources') if w not in b]
if bad or b.lstrip().startswith('h'): sys.exit('ticket layout: '+str(bad or 'starts with a heading'))
t=('LLM: ' if kind=='llm' else 'Functional: ')+'Shop Coach: '+re.sub(r'^((llm|functional): *)?(shop ?coach( \[LLM\])?:? *)?','',d['title'],flags=re.I)
r=c('-G',B+'/search/jql','--data-urlencode','jql=project=SV AND created >= -45d AND (summary ~ "ShopCoach" OR summary ~ "\\"Shop Coach\\"" OR parent=SV-13623 OR text ~ "ShopCoach") ORDER BY created DESC','--data-urlencode','fields=summary,description,status,created','--data-urlencode','maxResults=100')[1]
for i in r.get('issues',[]):
    f=i['fields']; x=(f['summary']+' '+(f['description'] or '')).lower(); h=[w for w in d['dup_words'] if w.lower() in x]
    if h or f['created'][:10]>=subprocess.run(['date','-u','+%F'],capture_output=True,text=True).stdout.strip(): print(i['key'],f['status']['name'],'|',f['summary'][:130],'|',h)
if '--go' not in sys.argv: print('\nNOT FILED: check the list, then add --go'); sys.exit()
s,k=J('POST',B+'/issue',{'fields':{'project':{'key':'SV'},'issuetype':{'name':'Bug'},'priority':{'name':'Medium'},'parent':{'key':'SV-13623'},'assignee':{'accountId':ST},'summary':t,'description':d['body'].rstrip()+('\n\nFYI [~accountid:557058:17189c93-b223-4b4c-8efe-c508356d0492]' if kind=='functional' else ''),'customfield_10153':{'id':'10141'}}}); print(s,k); k=k['key']
if d.get('image'): print('image',c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@'+d['image'],f'{B}/issue/{k}/attachments')[0])
for o in d.get('relates',[]): print(o,J('POST',B+'/issueLink',{'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':o}})[0])
f=c(f'{B}/issue/{k}')[1]['fields']; print(f['summary'],'|',f['assignee']['displayName'],f['priority']['name'],f['issuetype']['name'],[a['filename'] for a in f['attachment']])
m=J('POST','https://slack.com/api/chat.postMessage',{'channel':CH,'thread_ts':TS,'text':f'https://shopview.atlassian.net/browse/{k}','unfurl_links':False})[1]; print('slack',m.get('ok'),m.get('error'),m.get('ts'))
