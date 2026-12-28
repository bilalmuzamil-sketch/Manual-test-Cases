import sys,subprocess,json
B='https://shopview.atlassian.net/rest/api/2'
def c(*a):
    o=subprocess.run(['curl','-s','--compressed','-m','60','-w','\n%{http_code}',*a],capture_output=True,text=True).stdout; b,_,s=o.rpartition('\n'); return s,(json.loads(b) if b.strip() else {})
k,bf=sys.argv[1:3]
for im in sys.argv[3:]: print('image',c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@'+im,f'{B}/issue/{k}/attachments')[0])
s,r=c('-X','POST','-H','Content-Type: application/json','-d',json.dumps({'body':open(bf).read()}),f'{B}/issue/{k}/comment'); print(s,r.get('id'),r.get('author',{}).get('displayName'))
print(c(f"{B}/issue/{k}/comment/{r['id']}")[1]['body'][:200])
