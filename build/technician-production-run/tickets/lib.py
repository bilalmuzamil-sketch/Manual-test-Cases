"""lib.py — files a defect of the Technician Production round through the QA lead's own Jira key: gate, issue with assignee, picture in the text, link to the story, read back; then the LINK ONLY into his Slack thread (final/defects.json). Used by <folder>/file.py; `--go` files, without it only prints."""
import json, os, subprocess, sys
_H=os.path.dirname(os.path.abspath(__file__)); TT=os.path.abspath(_H+'/../../testing-tools'); sys.path.insert(0,TT); import jira_comment_as_him as J
CFG=_H+'/../final/defects.json'
B=lambda s:{'type':'text','text':s,'marks':[{'type':'strong'}]}; I=lambda s:{'type':'text','text':s,'marks':[{'type':'em'}]}; C=lambda s:{'type':'text','text':s,'marks':[{'type':'code'}]}; A=lambda s,u:{'type':'text','text':s,'marks':[{'type':'link','attrs':{'href':u}}]}
T=lambda x:{'type':'text','text':x} if isinstance(x,str) else x; P=lambda *x:{'type':'paragraph','content':[T(y) for y in x]}; HD=lambda s:{'type':'heading','attrs':{'level':2},'content':[T(s)]}
FYI=lambda:{'type':'paragraph','content':[T('FYI '),{'type':'mention','attrs':{'id':'712020:aa00b8d6-a71f-4259-8919-82a304227c20','text':'@Chris Ward'}}]}   # his order 29 Dec 2026: the last line of every defect
LI=lambda *x:{'type':'listItem','content':list(x)}; UL=lambda *x:{'type':'bulletList','content':list(x)}; OL=lambda *x:{'type':'orderedList','attrs':{'order':1},'content':list(x)}
def file(folder,doc0,pic,kind,parent=None,area=None,relates=()):
    doc=lambda fig:(lambda d:{**d,'content':d['content']+[FYI()]})(doc0(fig))
    title=json.load(open(folder+'/GENUINE.json'))['title']; g=subprocess.run([sys.executable,TT+'/genuine_gate.py','--check',folder],capture_output=True,text=True); print(g.stdout.strip()); assert g.returncode==0
    if '--go' not in sys.argv: print(title); return
    f=folder+'/filed.json'
    if os.path.exists(f): sys.exit('already filed: '+open(f).read())
    c=json.load(open(CFG)); F={'project':{'key':'SV'},'issuetype':{'name':kind},'priority':{'name':'Medium'},'summary':title,'assignee':{'accountId':c['assignee']},'description':doc(None)}
    if parent: F['parent']={'key':parent}
    if area: F['customfield_10153']={'value':area}
    s,j=J.call('POST','/issue',{'fields':F}); assert s==201,(s,j); k=j['key']; json.dump({'key':k},open(f,'w')); print(k)
    mid=J.attach(k,folder+'/'+pic); print('picture',J.call('PUT',f'/issue/{k}',{'fields':{'description':doc(J.figure(mid,folder+'/'+pic))}})[0])
    for r in relates: print('link',r,J.call('POST','/issueLink',{'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':r}})[0])
    s,j=J.call('GET',f'/issue/{k}?expand=renderedFields'); x=j['fields']; print(x['summary'],'|',x['issuetype']['name'],(x.get('parent') or {}).get('key'),x['priority']['name'],x['status']['name'],'assignee ok' if x['assignee']['accountId']==c['assignee'] else 'WRONG ASSIGNEE',[(l.get('inwardIssue') or l.get('outwardIssue'))['key'] for l in x['issuelinks']],'pictures in text',j['renderedFields']['description'].count('<img'))
    m=folder+'/link.txt'; open(m,'w').write(f'https://shopview.atlassian.net/browse/{k}\n'); r=subprocess.run([sys.executable,TT+'/slack_as_him.py','send',c['slack_channel'],'--file',m,'--thread',c['slack_thread']],capture_output=True,text=True); print('slack',r.returncode,(r.stdout+r.stderr).strip()[-200:]); c['filed'][k]=title; json.dump(c,open(CFG,'w'),indent=1)
