"""Read one Slack thread with the QA lead's key from the environment (reads only). Usage: slack_thread.py <channel id> <thread ts>"""
import json,subprocess,urllib.parse,datetime,sys
def api(m,**p):
    return json.loads(subprocess.run(['curl','-s','-m','25','https://slack.com/api/'+m+'?'+urllib.parse.urlencode(p)],capture_output=True,text=True).stdout or '{}')
ch,ts=sys.argv[1:3]; d=api('conversations.replies',channel=ch,ts=ts,limit=200); print(d.get('ok'),d.get('error'),d.get('has_more')); U={}
for m in d.get('messages',[]):
    u=m.get('user') or m.get('bot_id'); U.setdefault(u,(api('users.info',user=u).get('user') or {}).get('real_name',u))
    print('\n###',U[u],datetime.datetime.utcfromtimestamp(float(m['ts'])).strftime('%d %b %H:%M UTC'),m['ts'],[(f.get('name'),f.get('id')) for f in m.get('files',[])],'edited' if m.get('edited') else ''); print(m.get('text'))
