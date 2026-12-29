import json,subprocess; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
w,h=Image.open('/tmp/coach/n/typed-hours-2.png').size; c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout; U='https://shopview.atlassian.net/rest/api/2/issue/SV-15197'
A=f'''This now happens with more everyday words. Staging has the ShopCoach update of 29 December, and there the typed hours are also lost when the message has a word like "not", "was", "without", "never", "took", "yesterday" or "last month" before the hours, even when the word is about something else.

On a truck from 2014, ShopCoach then adds 25% to the hours the advisor typed, so the customer is quoted more. Wrong 7 of 7 times:

||Work order||Message||Typed||Estimated||
|{L('82708')}|Replace the water pump, *not* the belt, 5 hours.|5 h|6.25 h|
|{L('82704')}|Replace the hose that *was* rubbing, 2 hours.|2 h|2.5 h|
|{L('82705')}|Replace the starter that failed *yesterday*, 3 hours.|3 h|3.75 h|
|{L('82706')}|Replace the alternator we replaced *last month*, 3 hours.|3 h|3.75 h|
|{L('82707')}|Replace the mud flap that *took* a hit, 1 hour.|1 h|1.25 h|
|{L('82709')}|Replace the starter *without* the relay, 3 hours.|3 h|2.5 h|
|{L('82711')}|Replace the starter that *never* worked right, 3 hours.|3 h|3.75 h|

The same truck without such a word is right: "Replace the starter, 3 hours." gives 3 h ({L('82710')}).

!typed-hours-2.png|width={w//2},height={h//2}!

*Steps*
# On Staging Heavy Duty, open a work order with no lines, for a truck from 2014. At the top right, click *ShopCoach Line Builder*.
# Send: "Replace the water pump, not the belt, 5 hours."
# When the plan is ready, look at *Estimated*: 6.25 h.

On a newer truck there is no 25%, so the hours often look right there.

The first example is also still wrong on this version: "Replace the starter, 5 hours. Engine hours 8400" gives 3 h ({L('82641')}).

Staging Heavy Duty, 29 December 2026, version v26.52.5-15cfb97.'''
print(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/typed-hours-2.png',U+'/attachments')[:80])
d=json.loads(c('-X','POST','-H','Content-Type: application/json',U+'/comment','--data-binary',json.dumps({'body':A}))); print(d.get('id') or d)
r=json.loads(c(U+f"/comment/{d['id']}?expand=renderedBody"))['renderedBody']; print(r.count('<img'),r.count('workorders/'))
print(c('-X','PUT','-H','Content-Type: application/json',U,'--data-binary',json.dumps({'fields':{'summary':'Functional: Shop Coach: hours typed for a job are dropped when the message has a word like "total", "cap", "not" or "was"'}})) or 'title ok')
