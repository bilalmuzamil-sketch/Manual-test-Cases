import json; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
w,h=Image.open('/tmp/coach/n/hours-after-jobs.png').size
b=f'''Hours the advisor types for a job should be the hours on its line. When a message names two or more jobs first and then gives the hours for each job, ShopCoach doesn't use those hours as typed. On an older truck it adds the age time on top, so the customer is quoted more. The reply doesn't say so.

For example, on a truck from 2014:
* "Replace the starter and the alternator. 3 hours for the starter, 2 hours for the alternator." The plan has 3.75 h and 2.5 h ({L('82745')}, picture).
* "Replace the water pump and the thermostat. Charge 6 hours for the water pump, 2 hours for the thermostat." The plan has 7.5 h and 1.5 h ({L('82749')}).

It works when the hours are right behind each job: "Replace the starter: 3.5 hrs labor. Replace the alternator: 2.5 hrs labor." gives 3.5 h and 2.5 h ({L('82737')}, also a 2014 truck).

h2. Steps to Reproduce
# On Staging Heavy Duty, open a work order with no lines, for a truck from 2014. At the top right, click *ShopCoach Line Builder*.
# Send: "Replace the starter and the alternator. 3 hours for the starter, 2 hours for the alternator."
# Wait until the plan is ready. Look at *Estimated* on both drafts.
#* Draft 1 says 3.75 h and Draft 2 says 2.5 h.

*Actual Result:* The typed hours are changed, 8 of 8 times:
||Work order||Message||Typed||Estimated||
|{L('82745')}, {L('82738')}|Replace the starter and the alternator. 3 hours for the starter, 2 hours for the alternator.|3 h, 2 h|3.75 h, 2.5 h|
|{L('82742')}|Replace the starter and the alternator. Starter 3 hours, alternator 2 hours.|3 h, 2 h|3.75 h, 2.5 h|
|{L('82743')}|Replace the starter and the alternator. The starter is 3 hours and the alternator is 2 hours.|3 h, 2 h|3.75 h, 2.5 h|
|{L('82747')}|Replace the starter and the alternator. Bill 3 hours for the starter and 2 hours for the alternator.|3 h, 2 h|3.75 h, 2.5 h|
|{L('82748')}|Replace the starter and the alternator, 3 hours for the starter and 2 hours for the alternator.|3 h, 2 h|3 h, 2.5 h|
|{L('82749')}|Replace the water pump and the thermostat. Charge 6 hours for the water pump, 2 hours for the thermostat.|6 h, 2 h|7.5 h, 1.5 h|
|{L('82744')}|Replace the starter, the horn and the alternator. 2 hours for the horn.|2 h (horn)|2.5 h (horn)|

*Expected Result:* 3 h for the starter and 2 h for the alternator, as typed.

h2. Screenshots
!hours-after-jobs.png|width={w//2},height={h//2}!

h2. Environment
Staging: https://app.staging.shopview.com (version v26.52.5-15cfb97), Staging Heavy Duty - 9919, 29 December 2026.
The new chat isn't on Production.

h2. Sources
[SV-13804|https://shopview.atlassian.net/browse/SV-13804], test plan: _"Give hours that aren't a whole quarter hour, e.g. "Replace water pump, 3.12 hours". The line has 3.25 h (hours typed in a message round up to the quarter hour), and no time is added for the unit's age."_

Not the same as [SV-15197|https://shopview.atlassian.net/browse/SV-15197], where a word like "total" or "not" makes ShopCoach drop the hours. None of those words are used here.'''
json.dump({'kind':'functional','title':'hours typed after the list of jobs are not used ("3 hours for the starter, 2 hours for the alternator" gives 3.75 h and 2.5 h)','body':b,'image':'/tmp/coach/n/hours-after-jobs.png','dup_words':['hours for the starter','after the list'],'relates':['SV-15197']},open('/tmp/coach/b51.json','w'))
