#!/bin/bash
# refresh_staging_page.sh — 16 Dec 2026: rebuilds both data files of the "Bill To testing on Staging" page (TMS run 62 read-only + the Staging queue
# status file). Upload/DB writes are then done with the Artifact + ArtifactData tools (see make_staging_csv.py / make_progress_csv.py headers).
cd "$(dirname "$0")" && python3 make_staging_csv.py | tail -1 && python3 make_progress_csv.py | sed 's|^.*/||' && date -u +%Y-%m-%dT%H:%M:%SZ
