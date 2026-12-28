import json
from PIL import Image
W=json.load(open('/tmp/coach/wo.json'))['wo']; U=lambda k:f"[{W[k]['n']}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
w,h=Image.open('/tmp/coach/typed-amount.png').size
b=f"""h3. Summary
When the message says how much fluid to use, ShopCoach often still puts the fluid under Optional parts instead of on the line. After Add, the fluid isn't on the work order, so it can be missed on the estimate and the invoice.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Oil change, 40 quarts" and wait for the plan.
# Look at the draft's parts: only the oil filter is there.
# Click {{{{Optional parts (1)}}}} under the parts. The oil is there: 40 quarts, "Confirm unit and quantity", "Quantity specified in advisor text".
# Click {{{{Add 1 Line}}}}. The new line on the work order has the filter but no oil.

*Fastest way to see it:* open {U(118)}. Line 2 is called "Change transmission fluid with 28 quarts of synthetic", but there is no fluid in its parts.

h3. Current behaviour
!typed-amount.png|width={w//2},height={h//2}!

||Work order||What was asked||Is the fluid on the line?||
|{U(133)}|Oil change, 40 quarts|(x) No, optional|
|{U(130)}|Also do an oil change, 40 quarts|(x) No, optional|
|{U(118)}|Change the transmission fluid with 28 quarts of synthetic|(x) No, optional|
|{U(136)}|A/C recharge, 2.5 pounds of R134a|(x) No, optional|
|{U(117)}|Recharge the A/C with 3 pounds of R134a|(x) No, optional|
|{U(131)}|Change the engine oil with 44 quarts of 15W-40|(/) Yes|
|{U(134)}|Change the coolant, 12 gallons|(/) Yes|
|{U(135)}|Rear differential fluid change, 18 quarts of 75W-90|(/) Yes|

h3. Expected behaviour
A fluid with a typed amount is on the line. The test plan in [SV-13804|https://shopview.atlassian.net/browse/SV-13804?focusedCommentId=83976] says: _"Engine oil and other measured fluids start unticked unless the amount was typed."_

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030. The new chat isn't on Production."""
json.dump({"title":"a fluid is left off the line even when the message gives the amount","image":"/tmp/coach/typed-amount.png","dup_words":["quarts","refrigerant","optional parts","unit and quantity","amount was typed"],"relates":["SV-13804"],"body":b},open('/tmp/coach/b14.json','w'))
