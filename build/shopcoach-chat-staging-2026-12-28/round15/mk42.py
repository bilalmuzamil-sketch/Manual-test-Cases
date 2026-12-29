import json; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
C='https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/CoachEngine/LineBuilder/Application/Service/'
w,h=Image.open('/tmp/coach/n/batteries-twice.png').size
body=f'''h3. Summary
The customer was going to bring his own batteries, then the shop decides to supply them. ShopCoach puts the batteries on the job twice, so 8 are billed instead of 4. The same happens with switches.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Replace the batteries." and wait for the plan. The draft has 4 batteries.
# Send "Customer brings his own batteries." The batteries are taken off the parts. This is right.
# Send "Actually we'll supply the batteries."
# Look at the parts of the draft. The batteries are listed twice: the first part is back, and a second part called {{{{Batteries}}}} is added.
# Click {{{{Add 1 Line}}}}. Both parts are saved on the work order.

*Fastest way to see it:* open {L('82210')} and click {{{{ShopCoach Line Builder}}}}.

h3. Current behaviour
!batteries-twice.png|width={w//2},height={h//2}!

It went wrong 6 of 7 times with parts whose plural isn't just an added "s":

||Work order||Part||Parts on the job after "we'll supply"||
|{L('82210')}|batteries|4 × 12-volt heavy-duty starting battery *and* 4 × Batteries|
|{L('82224')}|batteries|4 × Battery *and* 4 × Batteries|
|{L('82205')}|batteries|4 × Battery *and* 4 × Batteries|
|{L('82229')}|batteries|4 × Heavy-duty starting battery *and* 1 × Batteries|
|{L('82226')}|switches|1 × Driver-side switch, 1 × Passenger-side switch *and* 1 × Power window switches|
|{L('82223')}|batteries|1 × Batteries instead of 4|
|{L('82225')}|latches|2 × Latches, the right number|

With ordinary plurals it was right 4 of 4 times: shocks {L('82212')}, brake shoes {L('82214')}, tires {L('82215')} and one alternator {L('82211')}.

h3. Expected behaviour
The part the shop now supplies is on the job once, with the number it had before, as with shocks and tires.

h3. Where it is in the code
The rule that decides whether two names are the same part only drops a final "s": [PlanComposer.php, partWords|{C}PlanComposer.php#L777-L780]. "Batteries" becomes "batterie", which doesn't match "battery", so the old part comes back and the new one stays. I ran that rule on its own: battery/batteries, clutch/clutches and assembly/assemblies don't match, while shock/shocks and tire/tires do. Another rule already treats "battery" and "batteries" as one word: [LinePlanService.php, isNamedIn|{C}LinePlanService.php#L2253-L2260].

Seen on Staging Heavy Duty on 29 December 2026, version v26.52.5-15cfb97. The new chat isn't on Production.'''
json.dump({'kind':'functional','title':'"we\'ll supply the batteries" puts the batteries on the job twice (8 instead of 4)','body':body,'image':'/tmp/coach/n/batteries-twice.png','dup_words':['batteries twice',"we'll supply",'listed twice'],'relates':['SV-15201','SV-15142']},open('/tmp/coach/b42.json','w'),ensure_ascii=False); print(len(body))
