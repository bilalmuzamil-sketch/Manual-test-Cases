import json,sys; from PIL import Image; w,h=Image.open('/tmp/coach/live.png').size
json.dump({"title":"a second person in the same chat doesn't see new messages or plan changes until they reload","image":"/tmp/coach/live.png","dup_words":["without reload","second person","two people","live update","also here","stale plan","mercure"],"relates":["SV-12817"],"body":f"""Found while testing the new ShopCoach chat on staging ([SV-12817|https://shopview.atlassian.net/browse/SV-12817])

h3. Summary
When two people have the same ShopCoach chat open, the second person's screen never updates. New messages, new lines, changed hours and even "Added" don't show until they reload the page. Neither person is told that the other has the chat open.
*Where it happens:* staging. The new chat isn't on production yet.

h3. Steps to reproduce
# Sign in to [staging|https://app.staging.shopview.com] as *Admin* at *Staging Heavy Duty - 9919*. In another browser, sign in with the *Tech* quick login.
# As Admin, open a work order with no lines, click *ShopCoach Line Builder* and send _Replace the fuel filter_. Wait for the plan.
# As Tech, open the same work order and click *ShopCoach Line Builder*. Both screens show one line.
# As Admin, send _Also replace the air filter_ and wait for the second line.
# Look at the Tech screen without touching it. It still shows one line and no new message.
# Reload the Tech screen. Now the message and the second line are there.

!live.png|width=1100,height={round(1100*h/w)}!
_S2-63315. Left: the Admin's chat. Right: the Tech's chat at the same moment._

h3. Expected behaviour
From the [ShopCoach product document|https://shopview.atlassian.net/wiki/spaces/PM/pages/978354179], S20-R3: _"An already-open chat receives others' messages and Otto's replies without reload"_. S20-R4: _"Each sees the other's saved result without reload."_ S20-R1: _"Also here lists other people with the chat open"_.

h3. Current behaviour
||What the first person did||What the second person saw||
|Sent a message that added a line (2 of 2 tries)|Nothing, for more than 40 seconds|
|Changed the hours from 1.0 to 4.5|Still 1.0|
|Added the plan to the work order|Still "not added", with the Add button showing|
|Both had the chat open|No "Also here" on either screen|

It's the same when one person has the chat open in two tabs.
If the second person clicks Add on the old plan, it's refused safely with "The plan changed. Review the latest plan and try again.", so nothing wrong is saved.

*For the developer:* the chat's live connection (mercure.staging.shopview.com) opens and is accepted, but no message arrives on it when the plan changes. [SV-13708|https://shopview.atlassian.net/browse/SV-13708] describes the same effect on a local set-up when the service has no Core events address and secret, so that setting may be worth checking on staging. I have not confirmed the cause.

*Tested on:* 28 December 2026, staging, version v26.52.3-11911a6, Chrome."""},open('/tmp/coach/b1.json','w'))
