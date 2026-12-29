import json; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
w,h=Image.open('/tmp/coach/n/guess-label.png').size
b=f'''When ShopCoach guesses something, a label under the draft shows the guess, for example "Guessed: rear axle". The label always makes the first letter small. That is fine for normal words, but it breaks engine names, makes and codes.

For example:
* "Guessed: dD15 water pump" instead of "DD15 water pump" ({L('82708')}, picture).
* "Guessed: pACCAR MX-13" instead of "PACCAR MX-13" ({L('82030')}, picture).
* "Guessed: dEF doser" instead of "DEF doser" ({L('77624')}, picture).
* "Guessed: dT12 automated" instead of "DT12 automated" ({L('77663')}).

ShopCoach guesses the engine on many plans for a Freightliner Cascadia, so advisors will see "dD15" often.

h2. Steps to Reproduce
# On Staging Heavy Duty, open a work order with no lines, for a Freightliner Cascadia without a VIN. At the top right, click *ShopCoach Line Builder*.
# Send: "Replace the water pump."
# Wait until the plan is ready. Look at the label under the draft's name.
#* It says "Guessed: dD15 water pump".
# Click the label. The list that opens says "DD15 water pump", with a capital D.

If ShopCoach doesn't guess the engine this time, open {L('82708')}, click *ShopCoach Line Builder* and look at the label under Draft 1.

*Actual Result:* The label shows the engine name with a small first letter, "dD15".

*Expected Result:* The label shows names and codes as they are in the list: "Guessed: DD15 water pump". Normal words can stay small, as in "Guessed: rear axle".

h2. Screenshots
!guess-label.png|width={w//2},height={h//2}!

h2. Environment
Staging: https://app.staging.shopview.com (version v26.52.5-15cfb97), Staging Heavy Duty - 9919, 29 December 2026.
The new chat isn't on Production.

h2. Sources
The list of answers behind the same label, in the same chat, has the correct names: "DD15 water pump", "DD13 water pump".'''
json.dump({'kind':'functional','title':'the "Guessed" label shows engine names with a small first letter ("dD15", "pACCAR", "dEF")','body':b,'image':'/tmp/coach/n/guess-label.png','dup_words':['dD15','small first letter','guessed:'],'relates':[]},open('/tmp/coach/b50.json','w'))
