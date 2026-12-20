#!/bin/bash
# final_rule169.sh — 20 Dec 2026 (Rule 169): the six design scripts brought in line with their reworded tests (10005401/02 reworded today on the QA
# lead's "A"; 10005403/05/06/08 reworded 17 Dec) run STRICT (no BT_SOFT) twice on Staging; run 1 also gives the pictures for 10005401/02.
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_WORKPLACE="Staging Lethbridge"
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
for r in 1 2; do
  echo "final3-R169-$r START $(date -u +%H:%M)" >> $S
  timeout 3600 npx playwright test tests/24-design.spec.ts --grep "@c10005401|@c10005402|@c10005403|@c10005405|@c10005406|@c10005408" --workers=1 --retries=0 --output=/tmp/claude-0/out/final-r169-$r --reporter=line > $O/R169-$r.log 2>&1
  echo "final3-R169-$r done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/R169-$r.log | grep -aoE '[0-9]+ (passed|failed|flaky|skipped)' | tr '\n' ' ')" >> $S
done
