import json,subprocess; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
w,h=Image.open('/tmp/coach/n/bill-and-tech.png').size; c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout; U='https://shopview.atlassian.net/rest/api/2/issue/SV-15221'
A=f'''Still happens on Staging with the ShopCoach update of 29 December, when the tech's hours are in their own sentence and name the job. One time it also added the same job again.

||Work order||Message||Expected (Estimated / Tech)||Actual (Estimated / Tech)||
|{L('82697')}|Replace the starter, 3 hours. Tech gets 2 hours on the starter.|3 / 2|2 / 2|
|{L('82694')}|Replace the water pump, 6 hours, and the thermostat, 1 hour. Tech gets 5 hours on the water pump.|water pump 6 / 5|5 / 5|
|{L('82675')}|Same message|water pump 6 / 5|6 / 6|
|{L('82695')}|Replace the starter, 3 hours, and the horn, 1 hour. Tech gets 2 hours on the starter.|starter 3 / 2|3 / 3|
|{L('82696')}|Replace the starter, 3 hours. Replace the horn, 1 hour. Tech time is 2 hours for the starter.|starter 3 / 2|3 / 3, and a third draft "Starter" with 2 h and a second starter, ticked|

Right with the tech's hours directly behind the job: "Replace the starter, 3 hours, tech time 2 hours." ({L('82701')}), "Replace the starter, bill 4 hours, pay the tech 3." ({L('82670')}).

!bill-and-tech.png|width={w//2},height={h//2}!

Staging Heavy Duty, 29 December 2026, version v26.52.5-15cfb97.'''
print(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/bill-and-tech.png',U+'/attachments')[:80])
d=json.loads(c('-X','POST','-H','Content-Type: application/json',U+'/comment','--data-binary',json.dumps({'body':A}))); print(d.get('id') or d)
r=json.loads(c(U+f"/comment/{d['id']}?expand=renderedBody"))['renderedBody']; print(r.count('<img'),r.count('workorders/'))
