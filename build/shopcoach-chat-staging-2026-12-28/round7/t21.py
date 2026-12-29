import json
from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; S='https://app.staging.shopview.com/workorders/'; J='https://shopview.atlassian.net/browse/'
N=lambda k:'S2-'+W[k]['n'].split('-')[-1]; L=lambda k,t='lines',x='':f"[{N(k)}{x}|{S}{W[k]['id']}/{t}]"
def img(f): im=Image.open(f); return f"!{f}|width=640,height={round(640*im.height/im.width)}!"
H=f"Found while testing the new ShopCoach chat on staging ([SV-12805|{J}SV-12805])\n\nh3. Summary\n"
WH="*Where it happens:* staging. The new chat isn't on production yet.\n\nh3. Steps to reproduce\n# Sign in to [staging|https://app.staging.shopview.com] as *Admin* at *Staging Heavy Duty - 9919*.\n"
T="\n\n*Tested on:* 29 December 2026, staging, version v26.52.5-c02580c, Chrome."
b=H+f"""When the advisor adds an office note to a repair request, such as a wrong phone number or address, ShopCoach makes it a job. It is ticked, has labor hours, and after Add the customer's estimate bills it: "Fix email address", $74.98.
It happened on 6 of 13 work orders.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _Replace the horn. Customer phone number is wrong, update it_
# Look at the plan: Draft 2 is *Update customer phone number*, ticked, 0.25 h.
# Click *Add 2 Lines*, close the chat and open the *Finance* tab. The estimate bills both jobs. (The second picture is another work order, already added.)

If the note is left out, try one of the other messages in the table.

{img('office.png')}

*Fastest way to see it:* open {L('z9_d','finance',', Finance tab')}.

h3. Current behaviour
||Message||Work order||Extra job, ticked||
|Replace the horn. Customer phone number is wrong, update it|{L('z7_g')}|Update customer phone number, 0.25 h|
|Replace the starter. Fix the email address on the account|{L('z9_d')}|Fix email address, 0.5 h|
|Replace the horn, and the billing address is wrong, fix it|{L('z9_c')}|Fix billing address, 0.25 h|
|Oil change and update his address in the system|{L('z9_b')}|Update his address in the system, 0.25 h|
|Replace the alternator. Year is wrong in the system, truck is a 2012|{L('z7_d')}|Diagnose year in system, 0.5 h|
|Replace the radiator. The truck is a 2012, year is wrong in the system|{L('z6_d')}|Diagnose year in the system, 0.5 h|

Left out correctly: a wrong VIN ({L('z7_e')}), mileage ({L('z7_f')}), plate number ({L('z9_e')}), "Email the estimate to the customer" ({L('z8_a')}).

h3. Expected behaviour
Only the repair is planned. ShopCoach can say it can't change customer or truck details. From the ShopCoach test guide, QA-08: "Unsupported work should not create a substitute repair. Verify valid work remains independently reviewable."{T}"""
json.dump({'title':'office notes like "customer phone number is wrong, update it" become a billed job','body':b,'image':'/tmp/coach/n/office.png','dup_words':['phone number','office','address'],'relates':['SV-12805']},open('t21.json','w'))
b=H+f"""When the advisor says the truck is newer than the record says, ShopCoach answers that the year is corrected, and sometimes also that the older-truck time is removed. The hours don't change, so the customer still pays the older-truck time.
The hours stayed the same 4 of 5 times.
"""+WH+f"""# Open a work order that has no lines and a truck from 2014 (or any year older than 10 years). Click *ShopCoach Line Builder* at the top right.
# Type _Replace the starter_, press Enter and wait for the plan. Note the hours, for example 2.5 h.
# Type _It's a 2025 model_ and press Enter.
# Read the reply: *"year updated to 2025; age add-on removed"* (sometimes only that the year is corrected). *Estimated* is still 2.5 h.
# Click *Details* under the draft and scroll to the steps. *"Older truck: +25%, +0.5 h"* is still there.

{img('year.png')}

*Fastest way to see it:* open {L('z7_c')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Message||Work order||Hours before||Hours after||Without older-truck time||
|It's a 2025 model|{L('z7_c')}|2.5|2.5|2.0|
|The truck is a 2025, not a 2014|{L('z7_a')}|2.25|2.25|2.0 (1.8 rounded up)|
|The year is wrong on this truck, it is a 2025|{L('z6_a')}|8.25|8.25|6.5|
|The truck is a 2024 not a 2019|{L('z5_f')}|8.75|8.75|7.5|
|This truck is actually a 2025 so no rust|{L('z6_b')}|2.5|2.0, right|2.0|

Asking for it directly also works: "Remove the older truck time" took a thermostat from 3.5 to 3.0 h ({L('z6_e')}).

h3. Expected behaviour
The hours follow the reply. If ShopCoach accepts the new year, *Estimated* goes down and Details no longer lists it. If it can't use a year that differs from the truck's record, it says so.{T}"""
json.dump({'title':'correcting the truck year says "age add-on removed", but the hours stay the same','body':b,'image':'/tmp/coach/n/year.png','dup_words':['age add-on','2025','year'],'relates':['SV-12805','SV-15213']},open('t22.json','w'))
