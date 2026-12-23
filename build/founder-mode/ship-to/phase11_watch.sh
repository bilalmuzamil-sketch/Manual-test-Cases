#!/bin/bash
# Is Ship To Phase 11 (commit c9e7e74) in the build on a QA site? Reads only the page's version stamp and the branch history. No sign-in.
# usage: phase11_watch.sh [site ...]   prints one line per site: YES / NO / UNKNOWN
R=/home/user/shopview; P=c9e7e74; B=SV-13430-ship-to-feature
for s in "${@:-sv13430}"; do
  v=$(curl -s -m 20 https://$s.qa.shopview.com/ | grep -o 'app-version" content="[^"]*' | sed 's/.*"//'); h=${v##*-}
  [ -z "$v" ] && { echo "$s UNKNOWN: no version read"; continue; }
  # fetch the branch only when the site's commit is new to the local copy (the slow part)
  [ -d $R/.git ] && ! git -C $R rev-parse -q --verify "$h^{commit}" >/dev/null 2>&1 && timeout 50 git -C $R fetch -q --depth=400 origin $B:refs/remotes/origin/$B 2>/dev/null
  if ! git -C $R rev-parse -q --verify "$h^{commit}" >/dev/null 2>&1 || ! git -C $R rev-parse -q --verify "$P^{commit}" >/dev/null 2>&1; then echo "$s UNKNOWN: $v (commit not in the local copy)"
  elif git -C $R merge-base --is-ancestor $P $h; then echo "$s YES: $v has Phase 11"; else echo "$s NO: $v"; fi
done
