#!/bin/bash
# Every 5 min: if the saved Staging sign-in still passes the Google gate (answer "not_authenticated", not "sso_required"),
# push its expected end 30 min ahead so the final queue keeps going; once it answers sso_required, stop pushing (the queue then waits for a new one).
E=/tmp/qa-cookies/staging-sso.expires
while true; do
  r=$(curl -s --max-time 20 -H "Cookie: $(cat /tmp/qa-cookies/staging-sso.txt)" https://api.staging.shopview.com/api/auth/me/fe-permissions | head -c 200)
  if echo "$r" | grep -q not_authenticated; then
    want=$(( $(date +%s) + 1800 )); [ "$(cat $E)" -lt "$want" ] && echo $want > $E
  elif echo "$r" | grep -q sso_required; then
    echo "sign-in keeper: saved Staging sign-in refused (sso_required) $(date -u +%H:%M)" >> /tmp/claude-0/final.status; 
    old=$(md5sum < /tmp/qa-cookies/staging-sso.txt); while [ "$(md5sum < /tmp/qa-cookies/staging-sso.txt)" = "$old" ]; do sleep 60; done
  fi
  sleep 300
done
