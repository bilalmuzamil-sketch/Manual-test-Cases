exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0]); T=T.replace('c02580c','5537b2e')
b=H+f"""When the message starts with the kind of trailer, ShopCoach can take the trailer itself for a job. *"HD Electric brake trailer, brake inspection and bearing service"* gives three ticked jobs. The first is called *"HD Electric brake trailer"*, with 6 h and 4 wheel seals, on top of the bearing service. The customer pays for the bearing work twice.
The wording is a real job name from the saved service lines on staging. It happened 5 of 5 times with "electric brake trailer" and "air brake trailer".
"""+WH+f"""# Open a work order that has a customer and a trailer but no lines (2017 Great Dane Everest reefer used here). Click *ShopCoach Line Builder* at the top right.
# Type this and press Enter: _HD Electric brake trailer, brake inspection and bearing service_
# Look at *Draft 1 HD Electric brake trailer*: it is ticked and has its own hours and parts.

{img('elecx.png')}

*Fastest way to see it:* open {L('cg_3')} and click *ShopCoach Line Builder*.

h3. Current behaviour
||Message||Work order||Made-up job||
|HD Electric brake trailer, brake inspection and bearing service|{L('cg_3')}|HD Electric brake trailer, 6 h, 4 seals|
|Same message again|{L('cj_h')}|HD Electric brake trailer, 9 h, 6 seals|
|Electric brake trailer, brake inspection and bearing service|{L('cj_d')}|Electric brake trailer, 4 h, 2 seals|
|Electric brake trailer, wheel bearings and seals|{L('ck_c')}|Electric brake trailer, 2.25 h, a second set of bearings and seal|
|Air brake trailer, grease and check lights|{L('ck_a')}|Air brake trailer, 1 h|
|Hydraulic surge brake trailer, brake inspection|{L('ck_h')}|None, right|
|Hydraulic brake truck, front pads and rotors|{L('ck_b')}|None, right|
|Reefer trailer, PM service and lights|{L('cj_f')}|None, right|

h3. Expected behaviour
Two jobs: the brake inspection and the bearing service. The kind of trailer only describes the unit, as in the last three rows. [Requirement S2-R1|https://shopview.atlassian.net/wiki/spaces/PM/pages/978354179]: "ShopCoach proposes separate lines for the described work".{T}"""
json.dump({'title':'"Electric brake trailer, brake inspection and bearing service" bills the trailer itself as an extra job (6 h and 4 seals)','body':b,'image':'/tmp/coach/n/elecx.png','dup_words':['electric brake','trailer itself'],'relates':['SV-12805']},open('t33.json','w'))
