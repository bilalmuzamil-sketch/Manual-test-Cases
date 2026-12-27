#!/bin/bash
# fix_15020_on_staging.sh — hourly check (QA lead, 26 Dec 2026: "Keep checking until the phone number fix reaches staging"): is the fix of SV-15020 merged, and is it in the version Staging shows? Also the live status of SV-15020 and SV-15043. Read only.
HERE0="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd /home/user/shopview && git fetch -q origin develop SV-15020-keep-ship-to-phone-together 2>/dev/null || git fetch -q origin develop
V=$(curl -s https://app.staging.shopview.com/ | grep -o 'v26[^"<]*' | head -1); C=${V##*-}; echo "staging $V"
M=$(git log origin/develop --format='%h %cd %s' --date=iso --grep='15020' | head -3); git merge-base --is-ancestor 6583bf618 origin/develop && M="$M (6583bf618 merged)"; echo "develop $(git log -1 --format='%h %cd' --date=iso origin/develop): ${M:-fix not merged}"
git cat-file -e "$C^{commit}" 2>/dev/null && { { git merge-base --is-ancestor 6583bf618 "$C" || git log "$C" --oneline --grep='15020' -1 | grep -q .; } && echo "ON STAGING: yes" || echo "ON STAGING: no"; } || echo "ON STAGING: unknown, commit $C is not in the copy"
for k in SV-15020 SV-15043; do curl -s "https://shopview.atlassian.net/rest/api/3/issue/$k?fields=status,assignee,comment" | python3 -c "import sys,json;f=json.load(sys.stdin)['fields'];print('$k',f['status']['name'],(f['assignee'] or {}).get('displayName'),'comments',f['comment']['total'])"; done
# the Staging and QA-site sign-in too (QA lead 27 Dec: "Let me know once the staging log on ends."): ENDED = tell him at once with https://app.staging.shopview.com
python3 "$HERE0/../../testing-tools/signin_alive.py" staging sv13755
