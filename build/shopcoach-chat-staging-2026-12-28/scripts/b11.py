import json
W=json.load(open('/tmp/coach/wo.json'))['wo']; U=lambda k:f"[{W[k]['n']}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
b=f"""h3. Summary
When you tell ShopCoach how many hours the customer approved, the plan can go over that number and nothing tells you. The advisor can add work the customer didn't agree to pay for.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines, for a 2019 truck (for example any unit of *ZZAUTOTEST ShopCoach Fleet* from SC-1 to SC-89).
# At the top right, click {{{{ShopCoach Line Builder}}}}.
# Type "Check why the A/C is not cooling. Customer approved 1 hour, no more." and press Enter.
# When the plan is ready, look at {{{{Estimated}}}} on the right: 1.25 h.
# Click {{{{Details}}}}. The steps are 1.0 h, then "Older truck: +15% · rounded up" adds 0.25 h.
# On another empty work order, send "Customer approved 2 hours, no more. Replace the water pump." The plan is far over 2 hours, and the reply doesn't mention it.

*Fastest way to see it:* open {U(113)} or {U(112)} and click {{{{ShopCoach Line Builder}}}}.

h3. Current behaviour
!hour-limit.png|width=1100,height=454!

||Work order||What was asked||Approved||Plan||
|{U(113)}|Check the A/C|1 h|1.25 h|
|{U(115)}|Diagnose the air leak|1 h|1.25 h|
|{U(116)}|Find out why the headlights flicker|1 h|1.25 h|
|{U(112)}|Replace the water pump|2 h|4.75 h|
|{U(107)}|Replace the turbo and the marker light|2 h|8.25 h|

* *Finding a fault:* ShopCoach keeps to the hour first, then adds the older-truck time on top.
* *Repairs:* the limit is ignored and not mentioned.
* The limit was kept 2 times, on {U(110)} ("Max 1 hour.") and {U(114)} ("One hour total authorized").

h3. Expected behaviour
* *Finding a fault:* the total stays within the approved time, older-truck time included. The [ShopCoach guide|https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1098055683], QA-09, says for one approved hour: _"total ≤1.00 h"_ and _"Record a scope failure if the allowance exceeds authorization."_
* *Repairs:* the guide has no rule for this. The hours may be right for the job, but the reply should at least say they are over what the customer approved. The exact fix is for [~accountid:712020:1f21c3b6-c183-4d46-9561-7b79f0e197ab] and [~accountid:712020:aa00b8d6-a71f-4259-8919-82a304227c20] to decide.

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030."""
json.dump({"title":"the plan goes over the hours the customer approved, without saying so","image":"/tmp/coach/hour-limit.png","dup_words":["customer approved","authorized 1","one hour","hour limit","over the approved"],"relates":["SV-13804"],"body":b},open('/tmp/coach/b11.json','w'))
