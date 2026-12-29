#!/usr/bin/env bash
# Our user Eli with each restricted role in turn; his own role (first argument) is put back at the end. usage: roles_eye.sh "<own role>" "<role>"...
source /tmp/claude-0/s/251706331645/scratchpad/sbt/env.sh; set -a; . /tmp/techprod/alias.env; set +a; export LOC='Test-SV-13755 Location F'; own=$1; shift; O=$OUT/roles.txt; : > $O
for r in "$@" "$own"; do echo "=== $r" >> $O; timeout 80 node p289_role.mjs Eli "$r" 2>&1 | grep -E "after|FAIL" >> $O; [ "$r" = "$own" ] || WHO=eli timeout 80 node p292_eye.mjs >> $O 2>&1; done; echo "END" >> $O
