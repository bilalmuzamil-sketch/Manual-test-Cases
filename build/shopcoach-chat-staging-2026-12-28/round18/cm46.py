exec(open('/tmp/coach/cm44.py').read().split("A=f'''")[0])
from PIL import Image
w,h=Image.open('/tmp/coach/n/both-shops.png').size
A=f'''The same rule also doubles the part when the message has the word *"pair"* or *"both"*, whatever it is about. "Replace the air compressor. Both shops said it's bad" plans 2 air compressors. Staging, 29 December 2026, version v26.52.5-15cfb97.

!both-shops.png|width={w//2},height={h//2}!

*"Pair it" (connect two devices): wrong 7 of 7 times*
||Message (one part each)||Planned, ticked||Work order||
|Replace the TPMS sensor and pair it with the dash|2 sensors|{L('82364')}, {L('82378')}|
|Replace the right rear TPMS sensor and pair it with the dash|2 sensors|{L('82383')}|
|Replace the radio and pair it with his phone|2 radios|{L('82380')}|
|Replace the key fob and pair it to the truck|2 key fobs|{L('82381')}|
|Replace the ELD tablet and pair it|2 tablets|{L('82382')}|
|Install a new backup camera and pair it with the monitor|2 cameras|{L('82384')}|

Right with other words: "program it to the dash" {L('82379')} and "connect it to his phone" {L('82385')} plan one part.

*"Both" about something else: wrong 5 of 8 times*
||Message (one part each)||Planned, ticked||Work order||
|Replace the air compressor. Both shops said it's bad|2 air compressors|{L('82388')}|
|Replace the radio, both drivers complained about it|2 radios|{L('82386')}|
|Replace the seat, both drivers use it|2 seats|{L('82390')}|
|Replace the driver seat, the old one hurts both his knees|2 driver seats|{L('82391')}|
|Replace the left mirror, it's broken on both ends|2 left mirrors|{L('82392')}|

*Where it comes from:* the word list that means "two": [LineBuilderV2Assistant.php, BOTH_SIDES_PATTERN|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/LineBuilderV2Assistant.php#L230], used at the end of typedQuantity ([lines 2941 to 2943|https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/LineBuilderV2Assistant.php#L2941-L2943]).'''
U='https://shopview.atlassian.net/rest/api/2/issue/SV-15203'
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
print(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/both-shops.png',U+'/attachments')[:90])
d=json.loads(c('-X','POST','-H','Content-Type: application/json',U+'/comment','--data-binary',json.dumps({'body':A}))); print(d.get('id') or d)
r=json.loads(c(U+f"/comment/{d['id']}?expand=renderedBody"))['renderedBody']; print(r.count('<img'),r.count('<table'),r.count('workorders/'))
