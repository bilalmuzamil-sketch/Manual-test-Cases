#!/bin/bash
# refresh.sh — data of the page https://claude.ai/artifact/PFhmkCPxh5ZbeaNkSKCvAc (slug b43696f0-658f-46a2-9ffa-d1b5e0ec7659): then upload_asset status.csv + tickets.csv, ArtifactData batch update datasets/tests + datasets/tickets {source:{kind:"file",url}, updated:{at,by}} with if_version (L1016)
cd "$(dirname "$0")"; python3 make_final_csv.py; cp ../staging-tickets.csv tickets.csv; date -u +%FT%TZ
