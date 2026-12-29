exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0]); T=T.replace('c02580c','5537b2e')
b=H+f"""*"Replace the drive brake shoes and wheel seals"* is a normal request for a whole axle. ShopCoach plans it for *one wheel*: one shoe set and one seal. The shop quotes about half the work and orders half the parts.
It shows as "Guessed: one wheel end", so a careful advisor can correct it. But the advisor already wrote "seals", and on other tries the same words give both sides.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines (2020 Freightliner Cascadia used here). Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Replace the drive brake shoes and wheel seals_
# Look at Draft 1 and Draft 2: both say *Guessed: one wheel end*, with 1 shoe set and 1 wheel seal.

{img('oneendx.png')}

*Fastest way to see it:* open {L('cl_f')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Message||Work order||Wheel seals||Shoe sets||
|Replace the drive brake shoes and wheel seals|{L('cl_f')}|1|1|
|Same message again|{L('cm_a')}|1|2, so the two jobs don't match|
|Replace the rear brake shoes and wheel seals|{L('cm_d')}|1|1|
|Replace the drive wheel seals|{L('cm_h')}|1| |
|Tandem axle trailer, wheel seals and brake shoes|{L('cl_a')}|1|1|
|Tandem axle air brake trailer, wheel seals and brake shoes|{L('cj_e')}, {L('ck_f')}, {L('cl_b')}|1, three times|1, three times|
|Replace the wheel seals and brake shoes (trailer)|{L('cl_d')}|2|1, so the two jobs don't match|
|Replace the steer brake shoes and wheel seals|{L('cm_f')}|2, right|2, right|
|Replace the wheel seals|{L('cm_c')}|2, right| |
|Replace the drive brake shoes|{L('cm_b')}| |2, right (4.5 h)|

h3. Expected behaviour
At least both ends of one axle: 2 seals and 2 shoe sets, the same in both jobs. If ShopCoach isn't sure, the guess should start from both ends. ShopCoach's own instructions say it: a plural such as "wheel seals" is "never one", and "a plural on an axle ... means both wheel ends of that axle" ([EnrichesLinesWithSchemaV2.php, line 501|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/EnrichesLinesWithSchemaV2.php#L501]).

*Probably:* a second instruction says the opposite: wheel-end work "is one wheel end unless the advisor typed both sides" ([LineBuilderV2Assistant.php, line 4748|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/LineBuilderV2Assistant.php#L4748]). Which of the two wins changes from one build to the next.{T}"""
json.dump({'title':'"replace the drive brake shoes and wheel seals" is planned for one wheel: 1 seal and 1 shoe set','body':b,'image':'/tmp/coach/n/oneendx.png','dup_words':['wheel end','one wheel','1 seal'],'relates':['SV-12805']},open('t34.json','w'))
