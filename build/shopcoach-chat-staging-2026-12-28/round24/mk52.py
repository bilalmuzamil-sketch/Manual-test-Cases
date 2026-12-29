import json; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
u='https://shopview.atlassian.net/wiki/spaces/PM/pages/1098055683'
w,h=Image.open('/tmp/coach/n/no-plan-to-add.png').size
b=f'''When a plan is open but no draft is ticked, ShopCoach should say why nothing can be added and what to do. Instead it answers "There's no plan to add yet. Describe the jobs and I'll build the lines.", as if the plan wasn't there.

For example:
* The advisor removes the diagnosis and writes "Go ahead with the starter." The starter draft is in the plan and says "Waits for the starting diagnosis". The answer says there is no plan ({L('82788')}, picture). The advisor doesn't learn that ShopCoach only needs to hear the starter is confirmed bad.
* The advisor unticks the drafts and writes "Go ahead with the horn only." The answer is the same, and the horn stays unticked ({L('82802')}).

h2. Steps to Reproduce
# On Staging Heavy Duty, open a work order with no lines and click *ShopCoach Line Builder* at the top right.
# Send: "Truck won't start. Diagnose it, and replace the starter if it is bad."
# Wait until the plan is ready. Click the *X* on the right of Draft 1, the diagnosis.
#* Draft 2, the starter, stays in the plan with the label "Waits for the ... diagnosis".
# Send: "Go ahead with the starter."
#* ShopCoach answers "There's no plan to add yet. Describe the jobs and I'll build the lines."

*Actual Result:* ShopCoach says there is no plan. Seen in 10 chats:
* After the diagnosis was removed: "Go ahead with the starter." ({L('82780')}, {L('82788')}, {L('82789')}), "Tick the starter." ({L('82790')}), "Add the starter." ({L('82791')}), "OK, do the starter then." ({L('82792')}).
* After the drafts were unticked: "Go ahead." ({L('82800')}), "Add it to the work order." ({L('82801')}), "Go ahead with the horn only." ({L('82802')}), "Tick the horn." ({L('82803')}).

*Expected Result:* The answer names what is in the plan and what to do next. For the starter: it waits for the diagnosis, and the advisor can write that the starter is bad. For unticked drafts: tick a draft first.

h2. Screenshots
!no-plan-to-add.png|width={w//2},height={h//2}!

h2. Environment
Staging: https://app.staging.shopview.com (version v26.52.5-15cfb97), Staging Heavy Duty - 9919, 29 December 2026.
The new chat isn't on Production.

h2. Sources
[ShopCoach V1 requirements|{u}]: _"A repair marked Waits for … depends on a diagnostic result and cannot simply be checked. Supply the confirmed result in chat before Add or propose the repair in a new plan once the diagnosis has been added."_ The answer in the chat doesn't tell the advisor this.'''
json.dump({'kind':'functional','title':'"Go ahead" is answered with "There\'s no plan to add yet" when the plan is there but nothing is ticked','body':b,'image':'/tmp/coach/n/no-plan-to-add.png','dup_words':['no plan to add'],'relates':['SV-15154']},open('/tmp/coach/b52.json','w'))
