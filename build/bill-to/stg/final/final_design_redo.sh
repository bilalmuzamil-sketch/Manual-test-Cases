#!/bin/bash
# final_design_redo.sh — 19 Dec 2026: design re-runs found by hand-judging (stg/final/design-specs): 10005388/92/93/96 at "Staging Heavy Duty"
# (Lethbridge remits to itself and prints no Remit box by PRD v36 S8-R5; on 16 Dec they ran at Heavy Duty) and 10005403 with its @paycols
# comparison picture (self-paying customer's payment window, the 17 Dec W7 wording). Soft mode, every step pictured. After final_part3b.sh.
S=/tmp/claude-0/final.status; until grep -q 'final3-auto2 ALL-DONE' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "final3-DR START $(date -u +%H:%M)" >> $S
BT_WORKPLACE="Staging Heavy Duty" timeout 3600 npx playwright test tests/24-design.spec.ts --grep "@c10005388|@c10005392|@c10005393|@c10005396" --workers=1 --retries=0 --output=/tmp/claude-0/out/final-design-redo-hd --reporter=line > /tmp/claude-0/final/design-redo-hd.log 2>&1
BT_WORKPLACE="Staging Lethbridge" timeout 3600 npx playwright test tests/24-design.spec.ts --grep "@c10005403|@paycols" --workers=1 --retries=0 --output=/tmp/claude-0/out/final-design-redo-pay --reporter=line > /tmp/claude-0/final/design-redo-pay.log 2>&1
echo "final3-DR done $(date -u +%H:%M)" >> $S
