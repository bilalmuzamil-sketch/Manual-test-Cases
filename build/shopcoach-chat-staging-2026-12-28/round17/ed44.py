import json,subprocess; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
C='https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/LineBuilderLineValidator.php'
sz=lambda n:'width={0},height={1}'.format(*[v//2 for v in Image.open('/tmp/coach/n/'+n).size])
U='https://shopview.atlassian.net/rest/api/2/issue/SV-15299'
def curl(*a): return subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
old=json.loads(curl(U+'?fields=description'))['fields']['description']; json.dump(old,open('/tmp/coach/sv15299_before.json','w')); fyi=old[old.index('FYI ['):]
print(curl('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/change-transmission.png',U+'/attachments')[:120])
body=f'''h3. Summary
An advisor types only what is wrong: "Transmission won't change gears." ShopCoach should plan a diagnosis. Instead the job is {{{{Change transmission}}}}, with a new transmission and 13 to 15 hours, already ticked. One click on Add puts a repair nobody asked for on the customer's estimate.

It happens when the text has a word like change, replaced, service, repair or adjusted in it, whatever the word is about. "Governor was replaced last week by another shop" plans a new air compressor.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Transmission won't change gears."
# Look at the draft. It is called {{{{Change transmission}}}} and has a new transmission in its parts.
# To compare, open another empty work order and send "Transmission won't shift gears." The draft is {{{{Diagnose transmission}}}}, 1.5 hours, no parts. This is right.

*Fastest way to see it:* open {L('82330')} and click {{{{ShopCoach Line Builder}}}}.

h3. Current behaviour
!change-transmission.png|{sz('change-transmission.png')}!

*New parts and many hours for a problem that hasn't been diagnosed:*
||Message||Job in the plan||Work order||
|Transmission won't change gears|Change transmission, 13 to 15 h, *new transmission*|{L('82321')}, {L('82330')}, {L('82331')}|
|Clutch won't release, can't change gear|Change clutch, 12 h, *new clutch kit*|{L('82335')}|
|Turbo makes a noise when he changes gears|Change turbo, 8 h, *new turbo*|{L('82336')}|
|Won't build air. Governor was replaced last week|Replace air, 5.5 to 7 h, *new air compressor*|{L('82286')}, {L('82289')}, {L('82297')}|
|Batteries go dead overnight. Alternator was replaced last month|Replace batteries, 2.75 and 3 h, *4 new batteries*|{L('82292')}, {L('82299')}|
|Brakes pull to the left. Pads were replaced (or installed) in October|Replace brakes / Install brakes, 3.75 and 3 h, *2 pad sets*|{L('82295')}, {L('82301')}|

!replace-air.png|{sz('replace-air.png')}!

*Only the name is wrong, and it is printed on the estimate:*
||Message||Job in the plan||Work order||
|Service brake light is on|Service service brake light|{L('82322')}|
|Complete loss of power on the highway|Complete complete loss of power|{L('82324')}|
|Cab temperature changes by itself|Change cab temperature|{L('82323')}|
|Driver can't remove the key from the ignition|Remove key removal|{L('82326')}|
|Oil change light is on|Change oil change light|{L('82327')}|
|Steering pulls after the front end repair at another shop|Repair steering pulls|{L('82328')}|
|Truck is hard to change gears when cold|Change hard to change gears|{L('82332')}|
|Overheating. Thermostat was replaced last week|Replace overheating|{L('82293')}|
|Truck loses power on hills. Fuel filters were replaced last week|Replace power|{L('82291')}|
|AC blows warm. Compressor was replaced last summer|Replace AC|{L('82294')}|
|Clutch slips under load. It was adjusted last month|Adjust clutch|{L('82303')}|
|Steering wanders. Drag link was changed in the summer|Change steering|{L('82304')}|

*Right, for comparison:* "Transmission won't shift" {L('82333')}, "Transmission won't shift gears" {L('82334')}, "Diagnose the transmission, it won't change gears" {L('82337')}, "Won't build air. Governor is new" {L('82298')} and "Batteries go dead overnight. Alternator is new" {L('82300')} all give a diagnosis with no parts.

h3. Expected behaviour
A complaint gives a diagnosis. ShopCoach V1 Product Requirements, FR-05: _"Check a symptom-only request for an investigation line rather than a presumed replacement."_ Its acceptance check also asks for no _"unrequested repair"_.

h3. Where it is in the code
After the message is split into jobs, a fixed rule compares the first word of the job name with the action words in the message: [LineBuilderLineValidator.php, checkedName|{C}#L637-L638]. "Change" in "won't change gears" counts as the typed action, so "Diagnose transmission" is renamed to "Change transmission". The hours and parts are then worked out for the new name. Without an action word in the message, the rule leaves the diagnosis alone ([lines 612 to 615|{C}#L612-L615]).

This is not [SV-15198], where finished work itself is planned again. Here the complaint is turned into a repair.

Seen on Staging Heavy Duty on 29 December 2026, version v26.52.5-15cfb97. The new chat isn't on Production.

'''+fyi
json.dump({'fields':{'description':body,'summary':'Functional: Shop Coach: "Transmission won\'t change gears" plans a new transmission (13 to 15 h) instead of a diagnosis'}},open('/tmp/coach/ed44.json','w'))
print('put',curl('-X','PUT','-H','Content-Type: application/json','--data-binary','@/tmp/coach/ed44.json','-w','%{http_code}',U))
f=json.loads(curl(U+'?fields=description,summary,attachment'))['fields']; print(f['summary'],f['description'].replace('\r','')==body,[a['filename'] for a in f['attachment']])
