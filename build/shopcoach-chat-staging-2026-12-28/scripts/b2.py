import json; from PIL import Image
T='[SV-12808|https://shopview.atlassian.net/browse/SV-12808]'; D='[ShopCoach V1 requirements|https://shopview.atlassian.net/wiki/spaces/PM/pages/1098055683]'
sz=lambda f:Image.open('/tmp/coach/'+f).size
w,h=sz('hand.png')
json.dump({"title":"hours typed by hand are replaced when more work is added to the same line","image":"/tmp/coach/hand.png","dup_words":["hours set by you","typed hours","hand-typed","manual hours","manual override","hours by hand"],"relates":["SV-12808"],"body":f"""Found while testing the new ShopCoach chat on staging ({T})

h3. Summary
If the adviser types their own hours on a draft line and then asks for one more thing on that line, ShopCoach throws the typed hours away and puts its own estimate back. The reply says what was added but doesn't mention the hours. In the example below the work grew, yet the hours dropped from 12 to 8.75.
*Where it happens:* staging. The new chat isn't on production yet.

h3. Steps to reproduce
# Sign in to [staging|https://app.staging.shopview.com] as *Admin* at *Staging Heavy Duty - 9919*.
# Open a work order with no lines, click *ShopCoach Line Builder* and send _Replace the radiator_. Wait for the plan.
# On Draft 1, click the *Estimated* hours, type 12 and press Enter. The line now says "hours set by you".
# Send _Add replacing the upper and lower radiator hoses to that job_ and wait.
# Look at *Estimated* on Draft 1.
If ShopCoach puts the hoses on a separate line instead, start again on another work order: the hours are only lost when the same line changes.

!hand.png|width=840,height={round(840*h/w)}!

h3. Expected behaviour
The hours the adviser typed stay, or ShopCoach adds the extra time to them. If it has to change them, the reply says so.
{D}, FR-11: _"Given a targeted correction ... Check that unrelated jobs and deliberate manual overrides survive."_

h3. Current behaviour
The typed hours were replaced every time the same line changed (6 of 6):
||Work order||Request||Change after typing the hours||Typed||After||
|S2-65297|Replace the radiator|Add the upper and lower hoses|12.0 h|8.75 h|
|S2-65299|Replace the front shocks|Make that all four shocks|12.0 h|4.0 h|
|S2-63418|Replace the turbocharger|Also replace the air intake boot|12.0 h|8.0 h|
|S2-63378|Replace the front brakes|Also replace the front rotors|6.5 h|5.25 h|
|S2-63377|Replace the fuel filter|Changed the guessed engine to "Detroit engine"|5.0 h|0.75 h|
|S2-63313|Replace the fuel filter|Changed the guess to both engines|5.0 h|1.0 h|

Works correctly: when the change is to a different line, the typed hours stay (S2-63379).

*Tested on:* 28 December 2026, staging, version v26.52.4-055fbfe, Chrome."""},open('b2.json','w'))
w,h=sz('tech.png')
json.dump({"title":"Tech hours stay at the old figure when more work is added to a line by message","image":"/tmp/coach/tech.png","dup_words":["tech hours","tech time","technician hours","follow the estimate"],"relates":["SV-12808"],"body":f"""Found while testing the new ShopCoach chat on staging ({T})

h3. Summary
When the adviser asks for more work on a draft line, ShopCoach raises the *Estimated* hours but usually leaves *Tech* at the old figure, even though nobody has set Tech. The line is then added to the work order with too little technician time for the job.
*Where it happens:* staging. The new chat isn't on production yet.

h3. Steps to reproduce
# Sign in to [staging|https://app.staging.shopview.com] as *Admin* at *Staging Heavy Duty - 9919*.
# Open a work order with no lines, click *ShopCoach Line Builder* and send _Replace the alternator_. Wait for the plan. Estimated and Tech show the same hours.
# Don't type any hours. Send _Also replace the drive belt and the belt tensioner on that job_ and wait.
# Compare *Estimated* and *Tech* on Draft 1.
It doesn't happen every time. If Tech changed too, or the work went on a separate line, try again on another work order.

!tech.png|width=840,height={round(840*h/w)}!

h3. Expected behaviour
Tech changes with Estimated until someone sets Tech. From the hand-over on [SV-13804|https://shopview.atlassian.net/browse/SV-13804]: _"Tech hours follow the estimate until you set them yourself. Change a line's estimate hours: Tech changes to match."_ {D}, FR-12: _"A manual Estimated edit carries Tech with it until Tech has been set independently."_

h3. Current behaviour
||Work order||Request||Added by message||Estimated||Tech||
|S2-63382|Replace the alternator|Drive belt and tensioner|2.25 to *3.25 h*|stays *2.25 h*|
|S2-63379|Replace the horn|Horn relay|1.0 to *1.5 h*|stays *1.0 h*|
|S2-63414|Replace the radiator|Upper and lower hoses|7.0 to *7.5 h*|stays *7.0 h*|

On S2-63382 I added the line to the work order: it saved with 3.25 h estimated and 2.25 h tech time.
Works correctly: when ShopCoach also renamed the line (for example "Replace radiator and upper and lower radiator hoses"), Tech changed with Estimated (S2-63381, S2-65297). Typing the hours by hand and asking for a set number of hours by message also move both.

*Tested on:* 28 December 2026, staging, version v26.52.4-055fbfe, Chrome."""},open('b3.json','w'))
