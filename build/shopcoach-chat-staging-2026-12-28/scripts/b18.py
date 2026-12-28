import json
W=json.load(open('/tmp/coach/wo.json'))['wo']; N={w['n']:w for w in W}; U=lambda n:f"[{n}|https://app.staging.shopview.com/workorders/{N[n]['id']}/lines]"
b=f'''h3. Summary
When you change a draft by message, ShopCoach rewrites its description and often puts its own assumption in it, such as "Estimate assumes the horn can be reached with routine access; asset configuration and horn location are not recorded." That text is saved on the line and printed on the customer's estimate. The plan doesn't show it. You only see it before adding if you open {{{{Details}}}}.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Replace the horn" and wait for the plan.
# Send "Also replace the horn relay on that line" and wait for the plan to change.
# Click {{{{Add 1 Line}}}}.
# Open the {{{{Finance}}}} tab and look at line 01 under Work Summary.
The wording differs each time. If there is no "assumes" in it, try again on another work order.

*Fastest way to see it:* open {U('S2-73042')} and click the {{{{Finance}}}} tab.

h3. Current behaviour
!assume-estimate.png|width=740,height=HH!

||Work order||Change asked for||Text in the customer's description||
|{U('S2-73042')}|Also replace the horn relay on that line|Estimate assumes the horn can be reached with routine access; asset configuration and horn location are not recorded.|
|{U('S2-73043')}|Also replace the starter relay on that line|Estimate assumes normal access to the starter after battery disconnection.|
|{U('S2-73045')}|Also replace the drive belt on that line|Assumes a conventional belt-driven alternator with no additional component removal for access.|
|{U('S2-67716')}|Also replace the horn relay on that line|Estimate assumes normal, direct access without additional teardown.|

h3. Expected behaviour
The description says only what work will be done. ShopCoach's assumptions stay in the chat and in Details. [ShopCoach requirements|https://shopview.atlassian.net/wiki/spaces/PM/pages/978354179], S8-R3: _"The plan distinguishes internal assumptions/steps from customer-facing line content."_ S10-R6: _"Internal planning remains distinct from customer descriptions and completed work. It is not automatically printed, sent to a portal, or inserted as the technician's story."_

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030. The new chat isn't on production yet.'''
from PIL import Image
w,h=Image.open('/tmp/coach/assume-estimate.png').size; b=b.replace('HH',str(round(740*h/w)))
json.dump({"title":"its own assumptions are printed on the customer's estimate after a draft is changed","image":"/tmp/coach/assume-estimate.png","dup_words":["assumes","assumption","customer description","printed on"],"relates":["SV-12808"],"body":b},open('b18.json','w'))
