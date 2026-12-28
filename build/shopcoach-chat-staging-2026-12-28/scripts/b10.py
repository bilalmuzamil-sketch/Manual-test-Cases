import json
W=json.load(open('/tmp/coach/wo.json'))['wo']
from PIL import Image; w,h=Image.open('/tmp/coach/truck-changed.png').size
b=f"""h3. Summary
When the asset on a work order is changed after ShopCoach made a plan, the plan stays as it was for the old truck. Nothing warns the person, and *Add* puts the old truck's hours and parts on the work order.

h3. Steps to reproduce
You need a customer with two trucks of different ages. On Staging Heavy Duty, *ZZAUTOTEST ShopCoach Fleet* has them: most units are 2019, and SC-93 is a 1995.
# Create a work order for a 2019 unit of that customer (for example SC-108).
# At the top right, click {{{{ShopCoach Line Builder}}}}, type "Replace the starter" and press Enter. Wait for the plan.
# Go back to the work order. On the left, move the mouse over the *Unit #* card and click the two-arrows icon (*Change Asset*).
# Pick SC-93 and click {{{{Update Asset}}}}.
# Click {{{{ShopCoach Line Builder}}}} again. The old plan is there with no message about the new truck.
# Click {{{{Details}}}} under the draft. It still says "Older truck: +15%". The 1995 truck should get +30%.
# Go back to the plan and click {{{{Add 1 Line}}}}. The line is added without a question.

*Fastest way to see it:* open [S2-69698|https://app.staging.shopview.com/workorders/{W[111]['id']}/lines], click {{{{ShopCoach Line Builder}}}}, and compare *Details* on Draft 1 and Draft 2.

h3. Current behaviour
* *S2-69698:* on the same truck, Draft 1 (made before the change) says +15% and Draft 2 (asked after it) says +30%.
* *S2-69697:* followed the steps above with an A/C check. The line was added, no message.\n* *S2-69696:* a water pump plan made for a 2019 truck was added after the asset was changed to the 1995 truck. No warning, 6.5 h and 2 parts went on the order.

!truck-changed.png|width=1100,height={round(1100*h/w)}!

h3. Expected behaviour
Before the old plan can be added, the person is told that the truck changed and the plan needs another look.

The [ShopCoach product document|https://shopview.atlassian.net/wiki/spaces/PM/pages/978354179], S1-E1, says: _"If the customer, unit, or access changes while the conversation is open, the system does not add a plan against stale context … and requires review before another Add"_. It leaves the exact screen open (Q05), so how to show it is for [~accountid:712020:1f21c3b6-c183-4d46-9561-7b79f0e197ab] and [~accountid:712020:aa00b8d6-a71f-4259-8919-82a304227c20] to decide.

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030. Changing the customer instead of the truck was not tried."""
json.dump({"title":"a plan made for one truck is added without warning after the asset is changed","image":"/tmp/coach/truck-changed.png","dup_words":["change asset","asset is changed","unit change","stale context","different unit","different truck"],"relates":["SV-12805"],"body":b},open('/tmp/coach/b10.json','w'))
