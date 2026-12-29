exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0]); T=T.replace('c02580c','5537b2e')
b=H+f"""ShopCoach changes the advisor's words into broken job names, and they go on the customer's estimate. *"Remount the fuel tank with new straps"* becomes *"Replace remount fuel tank with new straps"*. *"Swap the steer tires, both"* becomes *"Both swap steer tires"*.
It happened 11 of 16 times with these two kinds of sentence.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Remount the fuel tank with new straps_
# Look at the name of Draft 1: *Replace remount fuel tank with new straps*.
# Click *Add 1 line*, close the panel and open the *Finance* tab. The same name is on the estimate.

{img('remountx.png')}

*Fastest way to see it:* open {L('bt_b')} and click the *Finance* tab.

h3. Current behaviour
||Message||Work order||Job name||
|Remount the fuel tank with new straps|{L('bt_b')}|Replace remount fuel tank with new straps|
|Rehang the driver door with new hinges|{L('bt_a')}, {L('bu_a')}|Replace rehang the driver door with new hinges, both times|
|Secure the exhaust with new clamps|{L('bu_f')}|Replace secure the exhaust with new clamps|
|Fill the hubs with new oil|{L('bu_e')}|Replace fill the hubs with new oil|
|Swap the steer tires, both|{L('bu_d')}|Both swap steer tires|
|Rebuild the front calipers, both|{L('bt_f')}|Both rebuild front calipers|
|Reseal the rear hubs, both|{L('bu_h')}|Both reseal rear hubs|
|Rotate the drive tires, all 8|{L('bt_e')}, {L('bu_c')}|All 8 rotate the drive tires, both times|
|Grease the slack adjusters, all 6|{L('bu_g')}|All 6 grease slack adjusters|
|Tighten the u-bolts, all 8|{L('bt_c')}|Tighten all 8 U-bolts, right|
|Clean the injectors, all 6|{L('bt_d')}|Clean all 6 injectors, right|

h3. Expected behaviour
A name the customer can read, close to what the advisor typed: "Remount fuel tank with new straps", "Swap both steer tires", "Rotate all 8 drive tires".

*Where it comes from:* [LineBuilderV2Assistant.php, lines 1848 to 1865|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/LineBuilderV2Assistant.php#L1848-L1865]. Any name with "with new ..." gets "Replace" in front, unless it starts with a verb from a fixed list. Words like remount, rehang, secure and fill are not on it. "Both" and "all 8" move to the front the same way, unless the first word is one of a short list of verbs.{T}"""
json.dump({'title':'broken job names on the estimate: "Remount the fuel tank with new straps" becomes "Replace remount fuel tank with new straps"','body':b,'image':'/tmp/coach/n/remountx.png','dup_words':['remount','both swap','job name'],'relates':['SV-12805']},open('t31.json','w'))
