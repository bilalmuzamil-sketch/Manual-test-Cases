exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0]); T=T.replace('c02580c','5537b2e')
b=H+f"""The plan has a starter and a horn. The advisor types *"Customer approved the starter only, add it"*. ShopCoach answers *"press Add 2 Lines"* and leaves the horn ticked. An advisor who does what the reply says puts a job on the work order that the customer didn't approve.
It happened every time with "add ... only" and "just add ...", 7 of 8 messages in all.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Replace the starter and the horn_. Wait for the two drafts.
# Type this and press Enter: _Customer approved the starter only, add it_
# Read the reply: *"To put them on the work order, press Add 2 Lines under the plan."* Draft 2, the horn, is still ticked.

{img('addonlyx.png')}

*Fastest way to see it:* open {L('ca_e')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Second message||Work order||Reply||
|Customer approved the starter only, add it|{L('ca_e')}, {L('cc_a')}|Press Add 2 Lines, both times|
|Just add the starter for now|{L('bx_d')}, {L('ca_a')}, {L('cc_b')}|Press Add 2 Lines, three times|
|Add the starter to the work order, not the horn|{L('cc_d')}|Press Add 2 Lines|
|Add the oil change only, he declined the rest (plan: front brakes, oil change, wipers)|{L('cc_e')}|Press Add 3 Lines|
|Only add the starter|{L('ca_b')}|Right: the horn is taken out, and the button says Add 1 Line|

h3. Expected behaviour
As with "Only add the starter": the jobs that aren't wanted now come out of the selection, and the reply names *Add 1 Line*. Or, if ShopCoach leaves that to the advisor, the reply says to untick the horn first.

*Where it comes from:* [PlanSummary.php, addPlanHint|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/CoachEngine/LineBuilder/Application/Service/PlanSummary.php#L322-L334]. Any message read as "add the plan" gets this fixed answer with the count of all ticked jobs. It doesn't look at which job the message names.{T}"""
json.dump({'title':'"Customer approved the starter only, add it" is answered with "press Add 2 Lines", which also adds the horn','body':b,'image':'/tmp/coach/n/addonlyx.png','dup_words':['starter only','Add 2 Lines'],'relates':['SV-12805']},open('t32.json','w'))
