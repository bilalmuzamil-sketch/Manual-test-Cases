import json
json.dump({"title":"Details doesn't explain the hours: steps add up to 1.8 h but the line says 2.0 h","image":"/tmp/coach/steps-sum.png","dup_words":["rounded","steps","Details","hours"],"relates":["SV-13869"],
"body":"""h3. Summary
When the time is rounded up, *Details* doesn't say so unless the truck is 5 years or older. The steps don't add up to the line's hours, and nothing explains the difference.

h3. Steps to reproduce
# Open [S2-66828|https://app.staging.shopview.com/workorders/@A@/lines] on Staging Heavy Duty (a 2022 truck).
# At the top right, click {{ShopCoach Line Builder}}.
# Under *Draft 1 Replace starter*, click {{Details}}.
# Compare the time under *Hours* with the step times on the right.

*To see it on a new work order:* use a truck from 2022 or newer, send "Replace the starter", and open {{Details}}. The steps differ each time, so it only shows when they don't add up to a quarter hour.

h3. Current behavior
*Hours* says 2.0 h. The steps are 0.2 + 0.3 + 1.0 + 0.3 = 1.8 h, and there is no line for the other 0.2 h.

@IMG@

||Job on S2-66828 (2022 truck)||Hours||Steps add up to||Explained||
|Replace starter|2.0 h|1.8 h|No|
|Replace water pump|6.5 h|6.4 h|No|
|Alternator|1.25 h|1.2 h|No|
|Wiper motor|1.5 h|1.5 h|Not needed|

On three older trucks (S2-66827, S2-66829, S2-66831) the sum is shown correctly.

h3. Expected behavior
The person can see how the steps lead to the line's hours, also when only rounding was added. For example: Steps 1.8 h, rounded up +0.2 h, Total 2.0 h.

The ShopCoach design lists this as one of the problems the new Details page was meant to fix: _"step rows whose hours didn't add up to the total … so people had to work out which rows counted."_

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030.""".replace('@A@',json.load(open('/tmp/coach/wo.json'))['wo'][91]['id'])},open('/tmp/coach/b9.json','w'))
