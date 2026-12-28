import json,subprocess
def s(m,b): return json.loads(subprocess.run(['curl','-s','-m','30','-X','POST','https://slack.com/api/'+m,'-H','Content-Type: application/json; charset=utf-8','-d',json.dumps(b)],capture_output=True,text=True).stdout)
J='https://shopview.atlassian.net/browse/'
t=f"""<@U06PF4SRG5B> my results so far on staging, using your list:

1. *Describe a job, change it, Add:* works. Lines, hours and parts all reached the Lines tab. The parts take about 4 to 8 seconds to show after you close the chat.
2. *Role without the permission:* works. Only New Line shows, and an existing chat can be read but not written in.
3. *User who can't see prices:* no price showed anywhere, even when I typed one in words.
4. *Shop without the new chat:* New Line, the old line builder and AI Analyze work. I checked this in my own test shop, not an E2E one.
5. *AI Analyze and Story:* both work in Foothills. I haven't checked Test 001 and AB yet, as I don't have a login for them.

*New bug, assigned to you:*
• <{J}SV-15096|SV-15096> Answering "Diagnose first" adds the same diagnosis to the plan twice, so the customer is charged twice (4 out of 4 times)

I also added two more examples to <{J}SV-15092|SV-15092>. I checked the list above before filing."""
r=s('chat.postMessage',{'channel':'C09C14ESM6Z','thread_ts':'1798456546.825439','text':t,'unfurl_links':False,'unfurl_media':False}); print(r.get('ok'),r.get('error'),r.get('ts'),r.get('message',{}).get('user'),r.get('message',{}).get('thread_ts'),r.get('message',{}).get('bot_id'))
g=json.loads(subprocess.run(['curl','-s','-m','30',f"https://slack.com/api/chat.getPermalink?channel=C09C14ESM6Z&message_ts={r.get('ts')}"],capture_output=True,text=True).stdout); print(g.get('permalink'))
