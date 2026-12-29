import json
from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; S='https://app.staging.shopview.com/workorders/'; J='https://shopview.atlassian.net/browse/'
N=lambda k:'S2-'+W[k]['n'].split('-')[-1]; L=lambda k,t='lines',x='':f"[{N(k)}{x}|{S}{W[k]['id']}/{t}]"
def img(f): im=Image.open(f); return f"!{f}|width=640,height={round(640*im.height/im.width)}!"
H=f"Found while testing the new ShopCoach chat on staging ([SV-12805|{J}SV-12805])\n\nh3. Summary\n"
WH="*Where it happens:* staging. The new chat isn't on production yet.\n\nh3. Steps to reproduce\n# Sign in to [staging|https://app.staging.shopview.com] as *Admin* at *Staging Heavy Duty - 9919*.\n"
T="\n\n*Tested on:* 29 December 2026, staging, version v26.52.5-c02580c, Chrome."

G='https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/LineBuilderLineValidator.php'
b=H+f"""Technicians write what they checked and then what the truck needs. When the message starts with "Checked" or "Tested" and then says "needs ...", ShopCoach plans the check again, or plans the repair without its part. The check is already done; the customer needs the repair.
It happened 10 of 12 times.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Checked the alternator output, needs an alternator_
# Look at the plan: *Check alternator*, 0.75 h, *Parts (0)*. The new alternator is not there.

{img('needs.png')}

*Fastest way to see it:* open {L('ag_b')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Message||Work order||What was planned||
|Checked the alternator output, needs an alternator|{L('ag_b')}, {L('ah_a')}|Check alternator, 0.75 h, no parts|
|Tested the batteries, needs 4 new ones|{L('ag_a')}|Test 4 batteries, 0.75 h, no parts|
|No crank, checked the relay, needs a starter|{L('ag_c')}|Check starter, 1.25 h, no parts|
|Tested the fan clutch, it is bad, needs a new one|{L('ag_e')}|Test fan clutch, 0.75 h, no parts|
|Truck shuts off on the highway, checked wiring, needs crank sensor|{L('ag_f')}|Check crank sensor, 1.25 h, no parts|
|The same message|{L('aa_b')}|Crank sensor job, but the sensor is only under Optional parts|
|Tested the starter draw, needs a starter|{L('ah_b')}|Starter, 2.5 h, but the starter is only under Optional parts|
|Checked the water pump, needs a water pump|{L('ah_c')}|Water pump, 6.5 h, but the pump is only under Optional parts|
|Inspected the brakes, needs front shoes|{L('ah_d')}|Front shoes, 3.5 h, but the shoes are only under Optional parts|

Right: "Checked the turbo, needs replaced" ({L('ah_e')}) and "Truck won't start, needs a starter" ({L('ab_b')}). "Checked codes, needs a DPF pressure sensor" ({L('ag_d')}) planned the sensor, but also bills "Check codes", 0.75 h.

Under Optional parts the reason reads: "Marked optional by a fixed rule: the advisor typed a check, inspection, diagnosis, test or adjustment, which gets diagnostic time and no parts unless the shop decides otherwise."

h3. Expected behaviour
"Needs an alternator" is a request to replace the alternator: one job, with the alternator ticked. "Checked" and "tested" in the past are not new work.{T}"""
json.dump({'title':'"checked the alternator, needs an alternator" plans another check, without the alternator','body':b,'image':'/tmp/coach/n/needs.png','dup_words':['needs','checked','tested'],'relates':['SV-12805','SV-15205','SV-15208']},open('t23.json','w'))
b=H+f"""Some trucks have a Cummins engine that runs on natural gas (ISX12 G, ISX12N, L9N). These engines have spark plugs, and replacing them is regular service. ShopCoach takes every Cummins for a diesel, so it leaves the spark plugs and ignition coils off the job and says "the asset is diesel".
It happened 3 of 3 times when the engine name doesn't contain the word "gas" or "CNG".
"""+WH+f"""# Open a work order with no lines and a truck whose *Engine* is _Cummins Westport ISX12 G_. Click *ShopCoach Line Builder* at the top right.
# Type _Replace the spark plugs_ and press Enter.
# When the plan is ready, look under *Parts*: it says *None*.
# Click *Optional parts (1)*. The spark plugs are there, with the reason "the asset is diesel, and this is an ignition part".
# If you click *Add 1 Line*, the job is added without spark plugs.

{img('gas.png')}

*Fastest way to see it:* open {L('af_a')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Engine on the truck||Message||Work order||Spark plugs on the job?||
|Cummins Westport ISX12 G|Replace the spark plugs|{L('af_a')}|No, only optional|
|Cummins ISX12N|Replace the spark plugs and ignition coils|{L('af_b')}|No, plugs and coils only optional|
|Cummins L9N|Tune up: spark plugs and coils, oil change|{L('af_d')}|No, plugs and coils only optional|
|Cummins ISX12N CNG|Replace the spark plugs|{L('af_e')}|Yes, right|
|Cummins Westport ISL G natural gas|Replace spark plugs|{L('af_c')}|Yes, right|

h3. Expected behaviour
Spark plugs and ignition coils that the advisor asks for are ticked on a natural-gas engine.

*Where it comes from:* [LineBuilderLineValidator.php, line 204|{G}#L204] treats any engine name with "Cummins", "ISX", "ISL" or "L9" as diesel unless the name also has a word like "gas" or "CNG" ([line 816|{G}#L816] then makes ignition parts optional).{T}"""
json.dump({'title':'spark plugs are left off on natural-gas Cummins trucks, because they are taken for diesel','body':b,'image':'/tmp/coach/n/gas.png','dup_words':['spark plug','natural gas','diesel'],'relates':['SV-12805','SV-15211']},open('t24.json','w'))
