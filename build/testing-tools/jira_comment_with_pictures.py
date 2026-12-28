"""Post a Jira comment with pictures: jira_comment_with_pictures.py SV-123 body.txt pic1.png ... (key added by the network)"""
import sys,subprocess,json
B='https://shopview.atlassian.net/rest/api/2'
def c(*a):
    o=subprocess.run(['curl','-s','--compressed','-m','60','-w','\n%{http_code}',*a],capture_output=True,text=True).stdout; b,_,s=o.rpartition('\n'); return s,(json.loads(b) if b.strip() else {})
k,bf=sys.argv[1:3]
# every picture needs width AND height, or Jira stores it 183 px high (squashed)
import re
bad=[m for m in re.findall(r'!([^!\n]+\.(?:png|jpg|mp4)[^!\n]*)!',open(bf).read()) if 'height=' not in m or 'width=' not in m]
if bad: sys.exit('NOT POSTED, add width and height: '+str(bad))
for im in sys.argv[3:]: print('image',c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@'+im,f'{B}/issue/{k}/attachments')[0])
s,r=c('-X','POST','-H','Content-Type: application/json','-d',json.dumps({'body':open(bf).read()}),f'{B}/issue/{k}/comment'); print(s,r.get('id'),r.get('author',{}).get('displayName'))
print(c(f"{B}/issue/{k}/comment/{r['id']}")[1]['body'][:200])
