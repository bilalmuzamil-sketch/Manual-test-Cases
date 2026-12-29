exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0]); T=T.replace('c02580c','5537b2e')
b=H+f"""Type *"Oil change plus grease"* and ShopCoach plans three jobs instead of two. The third, called *"Change plus"*, is the oil change and the grease again. It is ticked and has its own hours and parts, so the customer pays for the oil change twice.
In the example that is 2 extra hours, $299.90, and "Change plus" is printed on the customer's estimate.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Oil change plus grease_
# Look at the plan: *Draft 1 Oil change*, *Draft 2 Grease* and *Draft 3 Change plus*. All three are ticked.
# Click *Add 3 lines*, close the panel and open the *Finance* tab: job 03 on the estimate is "Change plus".

{img('plusx.png')}

*Fastest way to see it:* open {L('bk_f')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Message||Work order||Made-up job||
|Oil change plus grease|{L('bk_f')}|Change plus, 2 h, ticked|
|Oil change plus grease (again)|{L('bl_a')}|Change plus, 1.75 h, ticked|
|Oil change plus air filter|{L('bl_b')}|Change plus, 1.5 h, ticked|
|Coolant change plus new hoses|{L('bl_d')}|Change plus, 3 h, ticked|
|Tire change plus alignment|{L('bl_f')}|Change plus, 2 h, ticked|
|Belt change plus a new tensioner|{L('bk_d')}|Change plus, 1.25 h, ticked|
|Oil change along with fuel filters|{L('bl_g')}|Change along, 1.5 h, ticked|
|Oil change plus one extra oil filter to go|{L('bj_e')}|Change plus, 1.25 h, ticked|
|Oil change plus fuel filters|{L('bk_b')}|ShopCoach asks: Is "change plus" just the oil and fuel filter service?|
|Tire rotation plus alignment|{L('bk_c')}|None, right|

h3. Expected behaviour
Two jobs: the oil change and the grease. [Requirement S2-R1|https://shopview.atlassian.net/wiki/spaces/PM/pages/978354179]: "ShopCoach proposes separate lines for the described work". "Plus" and "along with" only join two jobs.

*Where it comes from:* [LineBuilderLineValidator.php, lines 295 to 343|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/LineBuilderLineValidator.php#L295-L343]. The check for forgotten jobs looks for "change", "check", "replace" or "install" followed by a word no job has. In "oil change plus" it takes "change" as the action and "plus" as the part.{T}"""
json.dump({'title':'"Oil change plus grease" bills the oil change twice, as a made-up job called "Change plus"','body':b,'image':'/tmp/coach/n/plusx.png','dup_words':['change plus','made-up'],'relates':['SV-12805']},open('t28.json','w'))
