import json
from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
w,h=Image.open('/tmp/coach/n/not-built.png').size
rows=[('lj_f','Try the left mirror again.','The left mirror replacement is already in the plan.'),('lj_e','Try the horn and the wiper blades again.','The horn and wiper blades are already in the plan, but neither has estimated hours or parts yet.'),('lj_e','Try the horn again.','“Try the horn again” doesn’t specify a change I can make to that work.'),('lj_e','Try Draft 3 again.','Draft 3 is no longer available to edit.'),('lj_e','Estimate the wiper blades again.','The first wiper blades line has no estimate; ...')]
body=f'''When ShopCoach can't finish a draft, the draft is marked *Not built*. The screen gives no reason and no button to try again. Asking for it again in the chat is usually refused, so the draft stays *Not built*.

For example:
* Draft 6 "Replace left mirror" is *Not built*. "Try the left mirror again." is answered with "The left mirror replacement is already in the plan." ({L('lj_f')}, picture).
* "Try Draft 3 again." is answered with "Draft 3 is no longer available to edit." ({L('lj_e')}).

h2. Steps to Reproduce
Drafts failed on Staging on 30 December, when ShopCoach's service had trouble from about 03:50 UTC. This work order still has two of them.
# On Staging Heavy Duty, open {L('lj_e')} and click *ShopCoach Line Builder*.
# Scroll up to the plan and look at Draft 3 "Replace horn". It says *Not built*, with no hours and no parts.
# In the box at the bottom, send: "Try Draft 3 again."

*Actual Result:* ShopCoach answers "Draft 3 is no longer available to edit." and the draft stays *Not built*. I tried this 14 times on four work orders:
* By number, it was refused 4 of 4 times (Draft 3 twice, Draft 5, and Draft 4 on {L('lj_a')}).
* By name, it was refused 4 of 10 times. For example, "Try the horn again." is answered with "“Try the horn again” doesn’t specify a change I can make to that work."
* By name, 4 of 10 times a second draft appeared and the failed one stayed. "Build the left mirror again." added a job called "Build left mirror".
* By name, once it made the wrong job: on {L('lj_a')}, where all four drafts had failed, "Try the horn again." gave a new plan with one job called "Try the horn" (0.25 h).
* By name, once it helped: on {L('hq_c')} both failed drafts got 0.5 h, but no parts.

The failed draft can't be removed. It has no X, and "Remove Draft 6." is answered with "Draft 6 is no longer available to edit."

*Expected Result:* The screen says why the draft wasn't built, and the advisor can have it built again, with a button or by asking.

h2. Screenshots
!not-built.png|width={w//2},height={h//2}!

h2. Environment
Staging: https://app.staging.shopview.com (version v26.52.5-16c3ca9), Staging Heavy Duty - 9919, 30 December 2026. Tries that ended with "ShopCoach failed to answer that" are not counted.
The new chat isn't on Production.

h2. Sources
[ShopCoach V1 requirements|https://shopview.atlassian.net/wiki/spaces/PM/pages/1098055683], about an unknown or failed draft (Not built): _"Read the reason. Recover or re-request the missing work."_
'''
json.dump({'kind':'functional','title':'a draft marked "Not built" gives no reason and usually can\'t be built again','image':'/tmp/coach/n/not-built.png','dup_words':['not built','try again','no longer available'],'relates':[],'body':body},open('/tmp/coach/b60.json','w'))
