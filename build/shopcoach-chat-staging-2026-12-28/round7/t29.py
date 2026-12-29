exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0]); T=T.replace('c02580c','5537b2e')
b=H+f"""Ask for a repair plus a spare part for the customer to keep, and ShopCoach counts the spare twice: once inside the repair and once as its own job. "Replace the alternator belt and give him a spare belt" plans *3 belts* instead of 2, all ticked.
It happened 10 of 14 times. The shop orders, and the customer pays for, a part nobody asked for.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Replace the alternator belt and give him a spare belt_
# Look at the parts under *Draft 1 Replace the alternator belt*: 2 belts.
# Look at the parts under *Draft 2 Give him a spare belt*: 1 more belt.

{img('sparex.png')}

*Fastest way to see it:* open {L('bj_d')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Message||Work order||Wanted||Planned||
|Replace the alternator belt and give him a spare belt|{L('bj_d')}|2 belts|3|
|Same message again|{L('bn_c')}|2 belts|3 (one inside the repair is even named "Spare")|
|Replace the headlight. Plus a spare headlight for him to keep in the truck|{L('bj_b')}, {L('bn_d')}|2 headlights|3, both times|
|Replace the horn. Put a spare horn in the cab|{L('bh_f')}, {L('bj_f')}|2 horns|3, both times|
|Replace the wiper blades and sell him an extra set|{L('bn_b')}|2 sets|3 sets|
|Replace fuel filters and put a spare set in the cab|{L('bn_e')}|2 sets|3 sets|
|Oil change, and he wants 2 extra oil filters to take home|{L('bh_d')}|1 filter change + 2 filters|2 of each oil filter + 2 more|
|Oil change plus one extra oil filter to go|{L('bj_e')}|2 filters|3 or more|
|Oil change, and he wants 2 extra oil filters to take home (again)|{L('bj_a')}|1 + 2|Right|
|Replace the wiper blades and sell him an extra set (first try)|{L('bj_c')}|2 sets|Right, on one job|

h3. Expected behaviour
The repair gets what it uses (1 belt) and the spare is there once (1 belt): 2 belts in total. The advisor gave the quantities. [Requirement S2-R1|https://shopview.atlassian.net/wiki/spaces/PM/pages/978354179]: "ShopCoach proposes separate lines for the described work".

*Probably:* each job is estimated with the whole message in view, so the repair also counts the spare that already has its own job.{T}"""
json.dump({'title':'a spare part for the customer is counted twice ("replace the belt and give him a spare" plans 3 belts)','body':b,'image':'/tmp/coach/n/sparex.png','dup_words':['spare','extra set'],'relates':['SV-12805']},open('t29.json','w'))
