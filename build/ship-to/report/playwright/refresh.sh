#!/bin/bash
# refresh.sh "<plain words>" — makes the page's data files anew and tries the page in a local browser; then upload_asset (tests, parts, progress, fixes) and ArtifactData batch update {source: {kind: "file", url}, updated: {at, by}} — never kind "asset" (L1016); then testing-tools/look_dashboard.py
cd "$(dirname "$0")"; H=$PWD; [ -f ../../playwright/TMS-MAPPING.csv ] && [ "$(wc -l < ../../playwright/TMS-MAPPING.csv)" -ge 380 ] || export PW_PKG=/tmp/claude-0/pkgfull
python3 make_pw_csv.py --note "$1"; python3 -c "import datetime;print('AT',datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))"; cd /tmp/claude-0/m/hp && timeout 50 node $H/try_page.cjs | head -3
