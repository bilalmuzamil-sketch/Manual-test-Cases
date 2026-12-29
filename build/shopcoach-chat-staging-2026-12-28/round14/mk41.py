import json; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
C='https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/LineBuilderV2Assistant.php'
w,h=Image.open('/tmp/coach/n/declined-belt.png').size
body=f'''h3. Summary
When the customer declines a part, ShopCoach takes that job off the plan but puts the same part, ticked, on another job. The reply says it was removed. After Add, the declined part is on the work order, so the customer can be billed for it.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Replace the belt tensioner. Replace the drive belt." and wait for the plan. It has two drafts, and the belt is only on the drive belt draft.
# Send "Customer declined the drive belt." The reply says "The drive belt: removed from the plan."
# Look at the parts of the tensioner draft. It now has {{{{1 × Drive belt}}}}.
# Click {{{{Add 1 Line}}}}. The drive belt is saved on the work order.

It depends on ShopCoach planning the belt for both jobs, which it did in 4 of 5 tries with this message. If the belt doesn't come back, repeat it on another work order.

*Fastest way to see it:* open {L('82136')} and click {{{{ShopCoach Line Builder}}}}.

Unticking the drive belt draft does the same, without any message ({L('82122')}, {L('82141')}).

h3. Current behaviour
!declined-belt.png|width={w//2},height={h//2}!

It happened 13 of 13 times when ShopCoach had planned the declined part for another job too. Seven examples:

||Work order||Declined||Where the part came back, ticked||
|{L('77541')}|slack adjusters|Brake job on the rear: 2 × Slack adjuster|
|{L('77430')}|drag link|Rebuild front end: 1 × Drag link|
|{L('77945')}|spark plugs and wires|Tune up: 8 × Spark plug and the wire set|
|{L('78212')}|serpentine belt|Replace alternator: 1 × Serpentine belt|
|{L('76561')}|fan belt|Replace water pump: 1 × Fan belt|
|{L('82153')}|brake drum|Rebuild the left rear wheel end: 1 × Brake drum|
|{L('82149')}|drive belt|Replace belt tensioner: 1 × Drive belt|

When no other job lists the part, it stays off as it should (for example the brake pads on {L('82145')}).

h3. Expected behaviour
A part the customer declined stays off the plan. If ShopCoach thinks another job still needs it, it offers it unticked and says so. The ShopCoach requirements say about the replies: "They say only what is true now" (S4-R7).

Bringing a shared part back is right when the part isn't the job that was declined. With "Replace the water pump, 12 gallons of coolant. Replace the thermostat, 2 gallons of coolant", taking off the water pump puts the coolant back on the thermostat ({L('82121')}).

h3. Where it is in the code
Shared parts are listed once, with the note "re-offer it here if that line is removed": [LineBuilderV2Assistant.php, crossLinePass|{C}#L2665-L2685]. When the job that held the part is removed or unticked, the other job gets the part back ticked, even when the removed job was that part.

Seen on Staging Heavy Duty on 29 December 2026, version v26.52.5-15cfb97. The new chat isn't on Production.'''
json.dump({'kind':'functional','title':'a part the customer declined moves to another job, ticked, and is added to the work order','body':body,'image':'/tmp/coach/n/declined-belt.png','dup_words':['declined','comes back'],'relates':['SV-15281','SV-15247']},open('/tmp/coach/b41.json','w'),ensure_ascii=False); print(len(body))
