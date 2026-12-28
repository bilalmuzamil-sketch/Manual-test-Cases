import json; from PIL import Image
w,h=Image.open('partno.png').size
json.dump({"title":"a part number given in the message isn't saved on the part, so a stocked part arrives with no number and $0","image":"/tmp/coach/partno.png","dup_words":["part number","part_number","in stock","inventory request"],"relates":["SV-12805","SV-12810"],"body":f"""Found while testing the new ShopCoach chat on staging ([SV-12805|https://shopview.atlassian.net/browse/SV-12805])

h3. Summary
If the adviser gives a part number ("replace the serpentine belt with part number K080910"), ShopCoach writes the number into a name or description, or drops it, but never saves it as the part's number. The part then arrives as a vendor request with no part number and a $0.00 price, even when that exact part is in stock at the location.
*Where it happens:* staging. The new chat isn't on production yet.

h3. Steps to reproduce
# Sign in to [staging|https://app.staging.shopview.com] as *Admin* at *Staging Heavy Duty - 9919*.
# Go to *Parts*, then *Inventory*, and search K080910. There is one, with 1 available at $126.02.
# Open a work order with no lines, click *ShopCoach Line Builder* and send _Replace the serpentine belt with part number K080910_. Wait for the plan.
# Click *Add 1 Line*, then *Show on the work order*.
# Look at the part under the line. It starts with "(-)", which means no part number, and its price is $0.00.

!partno.png|width=1100,height={round(1100*h/w)}!

h3. Expected behaviour
The part is saved with number K080910 and linked to the stock part. From the [ShopCoach V1 requirements|https://shopview.atlassian.net/wiki/spaces/PM/pages/1098055683], "What the team receives": _"One exact eligible Part Library number and one active compatible local stock record"_ gives an _"Inventory request using the stock record and relevant local pricing data"_. Without a match, it's a _"Vendor request by description, retaining a usable number"_.

h3. Current behaviour
5 of 5 tries, each saved as a vendor request with an empty part number and no price:
||Work order||What I gave||Saved part name||Saved part number||
|S2-65649|Message: "...with part number K080910"|Serpentine belt K080910|empty|
|S2-65660|Message: "Install our K080910 serpentine belt"|Serpentine belt|empty|
|S2-65659|Message: "..., part # FS19624"|Fuel/water separator filter element (FS19624)|empty|
|S2-65645|Message: "Use part number P550848, quantity 2"|Engine oil filter|empty|
|S2-65661|*Add part* in the plan, name K080910|K080910|empty|

K080910 has one active stock record at this location. FS19624 has two and P550848 has none on hand, so those two may not link to stock, but their numbers should still be kept.

*For the developer:* the plan ShopCoach sends has the part's {{part_number}} empty every time. On Add, Core only looks up a match from that field ([PrepareBuildLinesQueryHandler.php, line 41|https://github.com/ShopView/shopview/blob/977e3e21e9eaa5c54d0edef72671af19f2ab3384/api/src/VehicleService/Inspections/Application/Handler/Build/PrepareBuildLinesQueryHandler.php#L41]), so it never finds the stock part.

*Tested on:* 28 December 2026, staging, version v26.52.4-055fbfe, Chrome."""},open('b4.json','w'))
