#!/bin/bash
# final_e1c.sh — 20 Dec 2026: invoice-created email tests, phases 2 (contacts register from their invitations) and 3 (Create Invoice on screen), after the re-runs (final3-RR done).
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; until grep -q 'final3-RR done' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_WORKPLACE="Staging Lethbridge" BT_INVFILE=/tmp/claude-0/invmail-1219.json BT_INVTAG=btfin1219 BT_EVINV=/tmp/claude-0/ev-invmail-1219
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt); export BT_INVITES="$(cat /tmp/claude-0/invites-1219.json)"
for ph in reg inv; do
  echo "final3-E1$ph START $(date -u +%H:%M)" >> $S
  timeout 1800 npx playwright test tests/zz-stg-invmail.spec.ts --grep "@invmail$ph" --workers=1 --output=/tmp/claude-0/out/final3-E1$ph --reporter=line > $O/E1$ph.log 2>&1
  echo "final3-E1$ph done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/E1$ph.log | grep -aoE '[0-9]+ (passed|failed)' | tr '\n' ' ')" >> $S
done
