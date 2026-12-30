import json
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
rows=[('Remove 2 and 4.',['le_e','lf_a']),('Take off 2.',['le_d','lf_c']),('Remove 2.',['lf_b']),('Cancel 2.',['lf_f']),('Remove 1 and 3.',['lf_e']),('Take off 3 and 4.',['lf_h']),('Take off 8 and 13. (plan with 16 drafts)',['le_b']),('Make 2 three hours.',['lf_g'])]
assert sum(len(b) for a,b in rows)==10
body=f'''When the advisor names a draft only by its number, ShopCoach often takes it for a line already on the work order and refuses. It does this even when the work order has no lines. The drafts stay ticked, so work the customer doesn't want can be added.

For example:
* "Remove 2 and 4." is answered with "I can't change lines already on the work order yet, so line 2, is unchanged." Nothing is on the work order yet ({L('lf_a')}, picture).
* "Take off 8 and 13." on a plan with 16 drafts gets the same answer about line 8. Draft 13 isn't mentioned ({L('le_b')}).

h2. Steps to Reproduce
# On Staging Heavy Duty, open a work order with no lines (used here: 2024 Freightliner Cascadia).
# Click *ShopCoach Line Builder* at the top right and send: "Replace the horn, the starter, the wiper blades and the left mirror."
# When the plan with Draft 1 to Draft 4 is ready, send: "Remove 2 and 4."

*Actual Result:* ShopCoach refuses, and all 4 drafts stay in the plan. 10 of 16 messages with only a number were refused like this:
||Message||Work order||
'''+'\n'.join(f"|{a}|{', '.join(map(L,b))}|" for a,b in rows)+f'''

In 4 of the 16 it asked which jobs were meant: "Take off 2 and 4." ({L('le_c')}), "Take 3 off." ({L('le_g')}), "Delete 2 and 4." ({L('le_h')}) and "Take off drafts 2 and 4." ({L('le_i')}).
It worked for "Drop 2 and 4." ({L('le_f')}) and "Remove number 2." ({L('lf_d')}). It also works with the job names ({L('le_j')}).

*Expected Result:* When the work order has no lines, the number is the draft with that number. "Remove 2 and 4." removes Draft 2 and Draft 4.

h2. Screenshots
!remove-by-number.png|width=843,height=730!

h2. Environment
Staging: https://app.staging.shopview.com (version v26.52.5-16c3ca9), Staging Heavy Duty - 9919, 30 December 2026.
The new chat isn't on Production.

h2. Sources
[ShopCoach V1 requirements|https://shopview.atlassian.net/wiki/spaces/PM/pages/1098055683]:
* FR-11: _"Use a displayed draft label when a request applies to one job."_ and _"A reference such as “line 1” can identify saved work."_ Here there is no saved work.
* Checks for the plan: _"A saved line number must not redirect an edit to the wrong draft."_
'''
json.dump({'kind':'functional','title':'"Remove 2 and 4" is refused as "already on the work order" when the work order has no lines','image':'/tmp/coach/n/remove-by-number.png','dup_words':['by number','already on the work order yet','remove draft'],'relates':['SV-15109'],'body':body},open('/tmp/coach/b58.json','w'))
