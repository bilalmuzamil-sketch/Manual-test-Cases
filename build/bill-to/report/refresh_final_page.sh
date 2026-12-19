#!/bin/bash
# refresh_final_page.sh — 19 Dec 2026: rebuilds both data files of the "Bill To final pass on Staging" page (https://claude.ai/artifact/HYeViExx4YFXRdpVyFgn4u):
# bill-to-final-status.csv (TMS run 62 read live, final-pass results only) and bill-to-final-progress.csv (/tmp/claude-0/final.status).
# Then: upload both as assets (Artifact publish asset:true url=…), ArtifactData batch update datasets/staging + datasets/progress
# (source.url = /_blob/<id>, updated.at = now, pinned with if_version), delete the old blobs, read data/users/me/check.
cd "$(dirname "$0")" && python3 make_final_csv.py | tail -1 && python3 make_final_progress_csv.py && date -u +%Y-%m-%dT%H:%M:%SZ
