#!/bin/bash
# run.sh <walk> [walk...]: wake the QA site's sign-in service first (its first answer can take over 12 s and then the quick sign-in
# buttons never appear), then run up to 3 walks side by side and print their logs. Site from $BR, cookie from /tmp/qa-cookies only.
D=${OUT%/walk}; C="Cookie: sv_sso_session=$(sed 's/^sv_sso_session=//' /tmp/qa-cookies/$BR-sso.txt)"
for i in 1 2 3; do [ "$(curl -s -m 25 -o /dev/null -w '%{http_code}' -H "$C" https://${BR}api.qa.shopview.com/api/quick-login/users)" = 200 ] && break; done
for s in "$@"; do timeout ${LIM:-85} node ${s%%:*}.mjs $(echo "$s" | cut -s -d: -f2- | tr , ' ') > $D/${s//[:,]/-}.log 2>&1 & done; wait
for s in "$@"; do echo "=== $s"; cut -c1-${W:-1200} $D/${s//[:,]/-}.log | sed -E 's/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/<email>/g'; done
