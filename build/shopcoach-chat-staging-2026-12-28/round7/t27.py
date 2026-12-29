exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0]); T=T.replace('c02580c','5537b2e')
b=H+f"""Advisors often say "quote" when they want jobs planned: "Quote an alternator and a starter". ShopCoach often answers *"I can't help with that here yet"* and plans nothing. The same request with "Replace" is planned.
It happened 8 of 15 times. A new user would think ShopCoach can't do quotes at all.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Quote an alternator and a starter_
# Read the reply: *"I can't help with that here yet. On this work order I can build lines from the jobs you describe and change the plan with you."* No plan appears.

{img('quote.png')}

*Fastest way to see it:* open {L('bc_e')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Message||Work order||Result||
|Quote an alternator and a starter|{L('bc_e')}, {L('bd_a')}|Refused, both times|
|Give me a quote on 4 drive tires|{L('bc_f')}, {L('bd_b')}|Refused, both times|
|Price out a turbo replacement|{L('bc_c')}, {L('bd_c')}|Refused, both times|
|Quote rear brakes and an oil change|{L('bd_h')}|Refused|
|Quote for windshield replacement|{L('bd_g')}|Refused|
|Can you quote front brakes and drums|{L('bd_e')}|Planned, right|
|Customer wants a quote on a radiator|{L('bd_f')}|Planned, right|
|Quote a radiator / Quote him a clutch|{L('bc_a')}, {L('bc_b')}|Planned|
|Need an estimate for front brakes / Estimate for a water pump please|{L('bc_d')}, {L('bc_g')}|Planned, right|
|Write up a quote for new shocks all around|{L('bc_h')}|Planned, but the job is named "Write up a quote for new shocks all around" on the customer's estimate too|

h3. Expected behaviour
A request to quote a repair is planned like any other request: here two jobs, Replace alternator and Replace starter. ShopCoach's own reply says it can "build lines from the jobs you describe". Prices still stay out of the chat.

*Where it seems to come from:* [LineBuilderRouter.php, line 244|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/CoachEngine/LineBuilder/Application/Service/LineBuilderRouter.php#L244] sends messages about "prices" to the "other" answer, and "quote" is probably taken for a price question.{T}"""
json.dump({'title':'"quote an alternator and a starter" is refused with "I can\'t help with that here yet"','body':b,'image':'/tmp/coach/n/quote.png','dup_words':['quote',"can't help",'refused'],'relates':['SV-12805']},open('t27.json','w'))
