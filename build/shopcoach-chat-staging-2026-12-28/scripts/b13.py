import json
from PIL import Image
W=json.load(open('/tmp/coach/wo.json'))['wo']; U=lambda k:f"[{W[k]['n']}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
w,h=Image.open('/tmp/coach/skipped-request.png').size
b=f"""h3. Summary
When one message asks ShopCoach for two or more changes and it can't do one of them, it makes the others and says nothing about the one it skipped. The advisor reads "One change" and can easily think everything was done.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Replace the rear brake pads" and wait for the plan.
# Send "Remove the shims and set tech hours to 1.5".
# Read the reply: "One change: The rear brake pads: tech time set to 1.5 h". The shims aren't mentioned.
# Now send only "Remove the shims". This time ShopCoach explains why nothing changed.

*Fastest way to see it:* open {U(130)}, click {{{{ShopCoach Line Builder}}}} and read the last four messages.

h3. Current behaviour
!skipped-request.png|width={w//2},height={h//2}!

It happened 7 times out of 7:

||Work order||Message||What the reply left out||
|{U(130)} (twice)|Remove the shims and set tech hours to 2 (then 1.5)|the shims|
|{U(131)}|Set tech hours to 2 and make the price $300|the price|
|{U(129)}|Set tech hours to 2 and order the parts from the vendor|the parts order|
|{U(121)}|Set the brake shoe tech hours to 4 and put the hub seals line first|the line order|
|{U(120)}|Take the anti-rattle clips off, add 2 cans of brake cleaner and set tech hours to 1.5|the clips and the brake cleaner|
|{U(129)}|Take the anti-rattle clips off, add 2 cans of brake cleaner and set tech hours to 1.5|the clips|

h3. Expected behaviour
The reply also says what wasn't done and why, the same way it does when that request is sent alone. I didn't find a written rule for this, so the exact wording is for [~accountid:712020:1f21c3b6-c183-4d46-9561-7b79f0e197ab] and [~accountid:712020:aa00b8d6-a71f-4259-8919-82a304227c20] to decide.

h3. Where it is in the code
In the ShopCoach service, the instructions tell the AI: _"When you made calls, leave reply empty: the service writes what changed."_ The service then lists only the changes that were made. [LineReviser.php, line 1359|https://github.com/ShopView/shopview-shopcoach/blob/SHA/app/CoachEngine/LineBuilder/Application/Service/LineReviser.php#L1349-L1359]

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030. The new chat isn't on Production."""
import subprocess
b=b.replace('SHA',subprocess.run(['git','-C','/home/user/shopview-shopcoach','rev-parse','origin/develop'],capture_output=True,text=True).stdout.strip())
json.dump({"title":"when a message asks for several changes, the ones it skips aren't mentioned","image":"/tmp/coach/skipped-request.png","dup_words":["one change","left out of the reply","not mentioned","says nothing about","two changes in one"],"relates":["SV-12808"],"body":b},open('/tmp/coach/b13.json','w'))
