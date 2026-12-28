import json
from PIL import Image
w,h=Image.open('/tmp/coach/role-reset.png').size
b=f"""h3. Summary
{{{{Reset To Template}}}} on a role switches off "Build lines with ShopCoach", and a new role made from a template starts with it off, even when the role can create and edit lines. Once the role is saved like that, people who have it lose the ShopCoach Line Builder.

h3. Steps to reproduce
# On Staging Heavy Duty, open Settings, then {{{{Roles & Permissions}}}}.
# On the *Service Advisor* row, click the pencil icon at the right end.
# Scroll to the {{{{Work order lines}}}} card. {{{{Create & Edit}}}} is ticked and {{{{Build lines with ShopCoach}}}} is on.
# At the bottom, click {{{{Reset To Template}}}}, then {{{{Reset}}}} in the message.
# Look at the {{{{Work order lines}}}} card again. {{{{Create & Edit}}}} is still ticked, but {{{{Build lines with ShopCoach}}}} is off.
# Leave without saving, so the shared role isn't changed.
# On {{{{Roles & Permissions}}}}, click {{{{Create Custom Role}}}}, pick *Service Advisor* and apply it. {{{{Build lines with ShopCoach}}}} is off there too.

*Fastest way to see it:* open [Roles & Permissions|https://app.staging.shopview.com/administration/roles-permissions] and edit Service Advisor.

h3. Current behaviour
!role-reset.png|width={w//2},height={h//2}!

* It happens on the system roles I tried: Service Advisor and Parts Manager.
* Production doesn't have this problem. There is no separate switch there: anyone who can create and edit lines gets the line builder, so resetting a role takes nothing away.

h3. Expected behaviour
Resetting a role, or making one from a template, keeps "Build lines with ShopCoach" on when the role has Create & Edit for work order lines (in shops that have ShopCoach).

[SV-12813|https://shopview.atlassian.net/browse/SV-12813] says: _"It's on by default for every role that already has line Create & Edit, Technician included."_

h3. Where it is in the code
The templates leave this permission out on purpose, because they also reach shops without ShopCoach: [FEPermissionMappings.php, line 811|https://github.com/ShopView/shopview/blob/8ce40307834cf39b29572c804e264f5ff37123d8/api/src/Auth/UI/Cli/OneOff/Mapping/FEPermissionMappings.php#L811-L815]. The role screen then copies the template as it is: [EditRole.vue, line 621|https://github.com/ShopView/shopview/blob/8ce40307834cf39b29572c804e264f5ff37123d8/app/src/components/ts/administration/EditRole.vue#L621-L650]. It came in with PR #5070.

Seen on Staging Heavy Duty on 28 December 2026, version v26.52.4-8ce4030. Production checked the same day, v26.52.4-3673ef5."""
json.dump({"title":"resetting a role to its template turns off Build lines with ShopCoach","image":"/tmp/coach/role-reset.png","dup_words":["reset to template","reset a role","role template","from a template"],"relates":["SV-12813","SV-13371"],"body":b},open('/tmp/coach/b12.json','w'))
