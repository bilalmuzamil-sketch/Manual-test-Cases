import json; from PIL import Image
w,h=Image.open('flash.png').size
json.dump({"title":"opening an existing chat first says there is no chat, or shows the new-chat start screen","image":"/tmp/coach/flash.png","dup_words":["there is no shopcoach","what do you need","start screen","flash","flicker","while loading"],"relates":["SV-12803"],"body":f"""Found while testing the new ShopCoach chat on staging ([SV-12803|https://shopview.atlassian.net/browse/SV-12803])

h3. Summary
Every time someone opens a work order's existing chat, the wrong screen shows for about a second before the chat appears. On a declined work order it says "There is no ShopCoach Line Builder on S2-63312." On an open one it shows the start screen for a new chat, "What do you need?", with *Add 1 Line* already clickable although the plan isn't on screen. It corrects itself, so the impact is small, but for a moment it looks as if the chat is gone.
*Where it happens:* staging. The new chat isn't on production yet.

h3. Steps to reproduce
# Sign in to [staging|https://app.staging.shopview.com] as *Admin* at *Staging Heavy Duty - 9919*.
# Open work order S2-63312 (declined, with a chat) and wait for the page to load.
# Click *ShopCoach Line Builder* at the top right and watch the panel as it opens. It says there is no ShopCoach Line Builder, then the chat appears.
# Do the same on S2-63416 (an estimate with a plan). "What do you need?" shows first, then the chat.
It lasts about a second, so watch the panel as you click.

!flash.png|width=1000,height={round(1000*h/w)}!

h3. Expected behaviour
While the chat is loading, show that it's loading, then the chat. The "no chat" message and the start screen only appear when there really is no chat. From the [ShopCoach product document|https://shopview.atlassian.net/wiki/spaces/PM/pages/978354179], S18-R1: the _"What do you need?"_ greeting is for _"a new chat"_, and S18-R5: _"The start shows only in a new chat"_.

h3. Current behaviour
||Work order||What shows first||How long, 5 tries each||
|S2-63312, declined|"There is no ShopCoach Line Builder on S2-63312."|0.8 to 1.1 seconds, 5 of 5|
|S2-63416, estimate|"What do you need?" with Add 1 Line|0.7 to 0.9 seconds, 5 of 5|

*Tested on:* 28 December 2026, staging, version v26.52.4-055fbfe, Chrome."""},open('b5.json','w'))
