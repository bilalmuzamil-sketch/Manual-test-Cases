import json
from PIL import Image
W=json.load(open('/tmp/coach/wo.json'))['wo']; U=lambda k:f"[{W[k]['n']}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
w,h=Image.open('/tmp/coach/stale-name.png').size
b=f"""h3. Summary
When you change the refrigerant amount by message, the part changes but the line name keeps the old amount. The wrong amount is then saved on the work order, where the customer can read it.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Recharge the A/C with 3 pounds of R134a" and wait for the plan.
# Send "Make it 2 pounds". The part becomes 2 × R134a refrigerant (pound).
# Look at the draft's name. It still says "Recharge the A/C with 3 pounds of R134a".
# Click {{{{Add 1 Line}}}}. The line on the work order has the old amount in its name too.

*Fastest way to see it:* open {U(125)} and look at line 2.

h3. Current behaviour
!stale-name.png|width=1100,height={int(1100*h/w)}!

||Work order||Changed to||Name after the change||
|{U(125)}|2 pounds|still 3 pounds of R134a (added to the work order)|
|{U(117)}|2 pounds|still 3 pounds of R134a|
|{U(124)}|40, then 42 ounces|still 3 pounds of R134a|

It works for coolant: on {U(134)} "Change the coolant, 12 gallons" became "Change the coolant, 10 gallons", and on {U(120)} "Top up coolant with 2 gallons of red coolant" became 3 gallons.

h3. Expected behaviour
The amount in the line name changes with the part, as it does for coolant.

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030. The new chat isn't on Production."""
json.dump({"title":"the line name keeps the old refrigerant amount after the amount is changed","image":"/tmp/coach/stale-name.png","dup_words":["old name","line name","r134a","refrigerant","keeps its old"],"relates":["SV-12808"],"body":b},open('/tmp/coach/b15.json','w'))
w,h=Image.open('/tmp/coach/split-words.png').size
b=f"""h3. Summary
After splitting a draft in two by message, ShopCoach's reply reads wrong: it puts "the" in front of the full job name, like "is now the replace rear shock absorbers and the replace rear air springs". Later replies about those drafts read the same way.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Replace the rear shocks. Replace the rear air springs." and wait for the two drafts.
# Send "Combine them into one line" and wait.
# Send "Split them into two lines" and wait.
# Read the reply, and the note next to {{{{Changed}}}} under the first of the two drafts.

*Fastest way to see it:* open {U(132)}, click {{{{ShopCoach Line Builder}}}} and read the last message.

h3. Current behaviour
!split-words.png|width={w//2},height={h//2}!

It happened 3 times out of 3:
* {U(132)}: "The rear shocks and air springs is now the replace rear shock absorbers and the replace rear air springs."
* {U(137)}: "The rear shocks and springs is now the replace both rear shocks and the replace both rear air springs."
* {U(121)}: "The front brakes and seals is now the replace front brake shoes and the replace front hub seals." A later change on it says "The replace front brake shoes: tech time set to 4 h".

h3. Expected behaviour
The reply uses the short job name, as it did just before the split: "The rear shocks and air springs now includes the rear shocks and the rear air springs." So after the split it would read "is now the rear shocks and the rear air springs".

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030. The new chat isn't on Production."""
json.dump({"title":"after splitting a line, the reply says \"the replace rear air springs\"","image":"/tmp/coach/split-words.png","dup_words":["split","the replace","short name","wording"],"relates":["SV-12808"],"body":b},open('/tmp/coach/b16.json','w'))
