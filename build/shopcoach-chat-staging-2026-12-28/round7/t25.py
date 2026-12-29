exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0])
import sys; C=sys.argv[1]; CNT=sys.argv[2]
b=H+f"""When a job was removed earlier in the chat and the advisor later says "keep them separate" about two combined jobs, ShopCoach puts the removed job back on the plan, ticked. The two jobs stay combined. The customer can be billed for work they declined.
It happened {CNT} times.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Send these messages one by one, and wait for the reply each time:
#* _Replace the horn, front brake shoes and rear brake shoes_
#* _Remove the horn_
#* _Put the brake jobs on one line_
#* _Actually keep them separate_
# Read the last reply: *"The horn: back in the plan"*.
# If the brakes were split as asked, try again on another work order.
# Look at the plan: the horn is back and ticked, and the front and rear brakes are still one line.

{img('keep.png')}

*Fastest way to see it:* open {L('al_a')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Removed earlier||Combined||Last message||Work order||Result||
|Horn|Front and rear brakes|Actually keep them separate|{L('al_a')}|Horn back, brakes still one line|
|Oil change ("he just did it")|Front and rear brakes|Actually keep them separate|{L('ae_a')}|Oil change back, brakes still one line|
|Wiper blades|Left and right headlight|Keep them as two lines after all|{L('an_b')}|Wiper blades back, headlights still one line|
|Horn|Turbo and EGR valve|Actually keep them separate|{L('an_c')}|Right: two lines again, horn stays off|
|Mirror|Starter and alternator|No, keep them separate|{L('an_a')}|Right: two lines again, mirror stays off|
|Nothing|Front and rear brakes|Actually keep them separate|{L('al_c')}|Right: two lines again|

h3. Expected behaviour
The two combined jobs become two lines again. The removed job stays off the plan.

*Where it seems to come from:* [LineBuilderConversation.php, line 692|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/CoachEngine/LineBuilder/Application/Service/LineBuilderConversation.php#L692]: the word "keep" counts as asking for a removed job again, and when no job is named, every removed job is offered ([line 711|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/CoachEngine/LineBuilder/Application/Service/LineBuilderConversation.php#L711]).{T}"""
json.dump({'title':'"keep them separate" brings back a job the customer declined, and the two jobs stay combined','body':b,'image':'/tmp/coach/n/keep.png','dup_words':['separate','combin','back in'],'relates':['SV-12805']},open('t25.json','w'))
