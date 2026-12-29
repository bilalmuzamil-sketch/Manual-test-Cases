exec(open('/tmp/coach/n/t21.py').read().split("b=H+f")[0])
b=H+f"""When the advisor adds a job with a short second message, such as "Same for the rear" or "Paint it", ShopCoach understands what is meant but doesn't put it in the job's name. The work order and the customer's estimate then show a job called only "Rear", "Grease" or "Paint it".
It happened 7 of 10 times.
"""+WH+f"""# Open a work order that has a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Type _Replace the front shocks_, press Enter and wait for the plan.
# Type _Same for the rear_ and press Enter. Draft 2 is called *Rear*.
# Click *Add 2 Lines*, close the chat and open the *Finance* tab. Line 02 of the estimate is called *Rear*.

{img('names.png')}

*Fastest way to see it:* open {L('ao_f','finance',', Finance tab')}.

h3. Current behaviour
||First message||Second message||Work order||Name of the new job||
|Replace the front shocks|Same for the rear|{L('ao_f')}|Rear|
|Replace the fuel tank strap|Paint it|{L('ao_c')}|Paint it|
|Replace the fifth wheel jaw kit|Grease it|{L('ao_b')}|Grease|
|Replace the air dryer|Pressure test it|{L('ao_d')}|Pressure test it|
|Rebuild the front hubs|Then align it|{L('al_h')}|Align|
|Replace the AC condenser|Recharge it|{L('al_e')}|Recharge it|
|Replace condenser and drier|Recharge it|{L('ae_f')}|Recharge it. A later reply says "Changed the it"|

Right: "And the other side" became "Replace right mirror" ({L('ao_h')}). "Recharge it" ({L('ao_a')}) and "Flush it and test it" ({L('al_f')}) went onto the first job.

h3. Expected behaviour
The name says what the job is for, as it does with "And the other side": "Replace rear shocks", "Paint fuel tank strap", "Recharge AC".

[SV-15193|{J}SV-15193] is about names in a list of jobs ("starter, then the alternator"). This one is about a second message.{T}"""
json.dump({'title':'"same for the rear" or "paint it" becomes a job named only "Rear" or "Paint it" on the estimate','body':b,'image':'/tmp/coach/n/names.png','dup_words':['named only','same for','paint it'],'relates':['SV-12805','SV-15193']},open('t26.json','w'))
