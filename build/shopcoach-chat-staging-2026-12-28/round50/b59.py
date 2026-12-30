import json
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
rows=[('Drop 3 and 4.','Draft 5 and Draft 6 removed','Draft 3 and Draft 4 removed','li_e'),('Keep only 4.','Only Draft 6 (left mirror) is kept','Only Draft 4 (starter) is kept','li_g'),('Take off 4.','Draft 6 (left mirror) removed','Draft 4 (starter) removed','lh_j'),('Take 4 off, the customer declined it.','Draft 6 (left mirror) removed','Draft 4 (starter) removed','li_h')]
body=f'''After the first drafts are added, new drafts get the next numbers: Draft 3, Draft 4 and so on. When the advisor then names a draft only by its number, ShopCoach sometimes counts the rows of the new plan instead and changes another draft. The job the customer doesn't want stays in the plan, and a job they do want is removed.

For example:
* The plan shows Draft 3 horn, Draft 4 starter, Draft 5 wiper blades and Draft 6 left mirror. "Drop 3 and 4." removes the wiper blades and the left mirror. The horn and the starter stay ticked ({L('li_e')}, picture).
* "Take 4 off, the customer declined it." removes the left mirror. The starter stays ticked ({L('li_h')}).

h2. Steps to Reproduce
# On Staging Heavy Duty, open a work order with no lines (used here: 2024 Freightliner Cascadia).
# Click *ShopCoach Line Builder* at the top right and send: "Replace the air dryer cartridge and the fuel cap."
# When the plan is ready, click *Add 2 Lines*.
# Send: "Replace the horn, the starter, the wiper blades and the left mirror." The new drafts are Draft 3 to Draft 6.
# Send: "Drop 3 and 4."

*Actual Result:* Another draft is changed. 4 of 13 messages with only a number did this:
||Message||What happens||Should be||Work order||
'''+'\n'.join(f'|{a}|{b}|{c}|{L(k)}|' for a,b,c,k in rows)+f'''

The other 9: refused as a saved line 6 times ([SV-15336|https://shopview.atlassian.net/browse/SV-15336]), asked which job once, and right twice: "Remove number 4." ({L('li_c')}) and "Make number 4 three hours." ({L('li_f')}).
With the word "draft" it was right both times: "Remove draft 4." ({L('lh_c')}) and "Make draft 3 two hours." ({L('lh_e')}).

*Expected Result:* The number is the draft number shown on screen. "Drop 3 and 4." removes Draft 3 and Draft 4. If ShopCoach isn't sure, it asks.

h2. Screenshots
!wrong-draft.png|width=836,height=HHH!

h2. Environment
Staging: https://app.staging.shopview.com (version v26.52.5-16c3ca9), Staging Heavy Duty - 9919, 30 December 2026.
The new chat isn't on Production.

h2. Sources
[ShopCoach V1 requirements|https://shopview.atlassian.net/wiki/spaces/PM/pages/1098055683]:
* About the labels Draft 1, Draft 2: _"Stable references within the conversation. Draft numbers keep advancing through later plans."_
* FR-11: _"Use a displayed draft label when a request applies to one job."_
'''
from PIL import Image
w,h=Image.open('/tmp/coach/n/wrong-draft.png').size; body=body.replace('width=836,height=HHH',f'width={w//2},height={h//2}')
json.dump({'kind':'functional','title':'after a first Add, "Drop 3 and 4" removes Draft 5 and Draft 6 instead of Draft 3 and Draft 4','image':'/tmp/coach/n/wrong-draft.png','dup_words':['wrong draft','draft number','keep advancing'],'relates':['SV-15336','SV-15102'],'body':body},open('/tmp/coach/b59.json','w'))
