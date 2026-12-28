import json
W=json.load(open('/tmp/coach/wo.json'))['wo']; U=lambda k:f"[{W[k]['n']}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
b=f'''h3. Summary
When you paste a long link in a ShopCoach message, it doesn't wrap in your message bubble. It runs past the bubble and off the screen, so part of it can't be read. A long part number does the same.

h3. Steps to reproduce
# On Staging Heavy Duty, open a work order with no lines and click {{{{ShopCoach Line Builder}}}} at the top right.
# Send "Replace the wiper blades like in https://www.freightlinerpartsonline.example.com/catalog/wipers/windshield-wiper-blade-22-inch-heavy-duty".
# Look at your own message at the top of the chat. The link goes past the grey bubble and is cut off at the right edge. On a phone, almost half of that line is missing.

*Fastest way to see it:* open {U(216)}, click {{{{ShopCoach Line Builder}}}} and look at the first message.

h3. Current behaviour
!long-link.png|width=480,height=261!

||Work order||Screen||What was sent||Fits in the bubble?||
|{U(216)}|Phone, 390 wide|A long link|(x) No, cut off by the screen|
|{U(216)}|Computer, 1440 wide|The same link|(x) No, cut off by the screen|
|{U(207)}|Computer, 1440 wide|A 72-character part number|(x) No, cut off by the screen|

h3. Expected behaviour
The whole message can be read. Long text goes onto the next line, as the draft's own name does on {W[207]['n']}.

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030. The new chat isn't on production yet.'''
json.dump({"title":"a long link in your own message runs off the screen and can't be read","image":"/tmp/coach/long-link.png","dup_words":["long link","overflow","bubble","runs off","cut off"],"relates":["SV-12808"],"body":b},open('b17.json','w'))
