#!/bin/bash
# refresh.sh — data of the page https://claude.ai/artifact/Bk8f1iJdVUrwEAFgQUAMmB (slug 57011625-62d8-48c8-9998-47d263d6e00a): then upload_asset status.csv + tickets.csv, ArtifactData batch update datasets/tests + datasets/tickets {source:{kind:"file",url}, updated:{at,by}} with if_version (L1016)
cd "$(dirname "$0")"; python3 make_repeat_csv.py; cp ../staging-tickets.csv tickets.csv; date -u +%FT%TZ
