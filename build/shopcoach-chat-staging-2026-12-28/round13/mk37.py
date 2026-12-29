import json; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
C='https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/FreshWorkScope.php'
w,h=Image.open('/tmp/coach/n/diag-only.png').size
body=f'''h3. Summary
When a message says "diagnosis only" or "diag only" about one problem, ShopCoach leaves out other repairs asked for in the same message. The reply doesn't mention them, so the customer's estimate can go out without that work.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Truck has no A/C, diagnosis only for now. Alternator is shot, both rear shocks are leaking."
# Wait for the plan. It has one draft, {{{{Diagnose A/C}}}}. The alternator and the shocks are missing.

*Fastest way to see it:* open {L('dp_j')} and click {{{{ShopCoach Line Builder}}}}.

h3. Current behaviour
!diag-only.png|width={w//2},height={h//2}!

The repairs were left out in 6 of 8 messages with "only". The same message with "diagnose it" or "diagnose" planned every job in all 4 pairs below.

||Message||Work order||Left out||Same message without "only"||
|No heat in the cab, diag only. Needs two new steer tires and the starter is bad.|{L('dp_c')}, {L('dp_i')}|steer tires, starter|{L('dp_d')}: all 3 jobs|
|Diagnosis only on the air leak. Water pump is leaking, swap it out.|{L('dp_g')}|water pump|{L('dp_h')}: both jobs|
|Coolant leak, diag only. Batteries are dead, needs 4 new ones.|{L('dp_k')}|batteries|{L('dp_l')}: both jobs|
|Left headlight is out. Air dryer is bad. Check engine light, diagnosis only.|{L('dp_m')}|air dryer|{L('dp_n')}: all 3 jobs|
|Truck has no A/C, diagnosis only for now. Alternator is shot, both rear shocks are leaking.|{L('dp_j')}|alternator, rear shocks|not tried|

The other two messages were right. In both, the repair starts with an action: "Swap the wiper blades" ({L('dp_a')}) and "Change the batteries" ({L('dp_e')}).

On {L('dp_i')}, {{{{How I split the work}}}} says the diagnosis "is separate from the tire and starter work", but there is no tire or starter draft.

h3. Expected behaviour
"Diagnosis only" applies to the problem it was typed with. The other jobs in the message are planned as usual. The ShopCoach requirements say it "proposes separate lines for the described work" (S2-R1).

h3. Where it is in the code
"Diagnosis only" is read for the whole message: [FreshWorkScope.php, line 94|{C}#L94]. A repair is then dropped when the advisor's own words for it don't include "replace", "repair", "install" or "fix": [lines 266 to 275|{C}#L266-L275]. The comment there says a limit on the diagnosis "takes nothing from the repairs typed beside it", but "diagnosis only" still does.

Seen on Staging Heavy Duty on 29 December 2026, version v26.52.5-c960de8. The new chat isn't on Production.'''
json.dump({'kind':'functional','title':'"diagnosis only" for one problem drops the other repairs in the message without saying so','body':body,'image':'/tmp/coach/n/diag-only.png','dup_words':['diag only','diagnosis only'],'relates':['SV-15098','SV-15148']},open('/tmp/coach/b37.json','w'),ensure_ascii=False); print(len(body))
