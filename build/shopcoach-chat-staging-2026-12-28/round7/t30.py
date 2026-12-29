import sys; sys.argv=['x']
exec(open('/tmp/coach/n/cm.py').read())
post('SV-15267',f"""A second everyday wording with the same cause: *"Replace the starter, check nothing else"* gives a job *"Check nothing else"*, 1.25 h, ticked ({L('bo_e')}). The advisor said not to check anything.""")
exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0]); T=T.replace('c02580c','5537b2e')
b=H+f"""When a customer only buys a part, ShopCoach gets it wrong most of the time. With *"no install"* it still adds 0.25 h of labor, which the customer pays for. With "parts only" it often makes an empty job or refuses.
"No install" added labor 4 of 4 times.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Sell him 2 wiper blades, no install_
# Look at *Draft 1 Sell 2 wiper blades*: Estimated is 0.25 h.

{img('sellx.png')}

*Fastest way to see it:* open {L('bf_b')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Message||Work order||Result||
|Sell him 2 wiper blades, no install|{L('bf_b')}|0.25 h of labor|
|Sell him a set of wiper blades, no install|{L('bg_a')}|0.25 h of labor|
|Sell him 4 lug nuts, no install|{L('bh_b')}|0.25 h of labor|
|Sell him 3 marker lights, no install|{L('bj_h')}|0.25 h of labor|
|4 mudflaps, parts only, no labor|{L('bg_c')}|"Estimate unavailable. The model gave no hours for this line." No parts, not ticked|
|Just the parts for front brakes, customer does the work|{L('bg_e')}|Same: no parts, not ticked|
|Replace the water pump. Also sell him a jug of coolant to take with him|{L('bh_c')}|The sale fails the same way, and the jug is put inside the water pump job|
|Parts only: 2 batteries and a terminal kit|{L('bf_a')}|"I can't help with that here yet."|
|Customer just wants to buy 2 headlight bulbs, he will put them in himself|{L('bg_b')}|"I can't help with that here yet."|
|Parts only, no labor: 2 batteries|{L('bh_a')}|Right: 2 batteries, 0 h|
|Give him 2 headlight bulbs, no labor|{L('bh_e')}|Right: 2 bulbs, 0 h|

h3. Expected behaviour
The parts with the quantity the advisor gave, and 0 hours, as the last two rows already do. If ShopCoach should not handle part sales at all, it should say that every time instead of adding labor. That choice is for [~accountid:712020:1f21c3b6-c183-4d46-9561-7b79f0e197ab] and [~accountid:712020:aa00b8d6-a71f-4259-8919-82a304227c20].

*Probably:* a job with 0 hours is treated as a failed estimate, so it either gets the smallest time (0.25 h) or fails.{T}"""
json.dump({'title':'a part sold with "no install" still gets 0.25 h of labor, and "parts only" often fails','body':b,'image':'/tmp/coach/n/sellx.png','dup_words':['no install','parts only'],'relates':['SV-12805']},open('t30.json','w'))
