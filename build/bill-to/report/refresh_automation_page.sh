#!/bin/bash
# refresh_automation_page.sh — 18 Dec 2026: rebuilds the data of the "Bill To automation on Staging" page (https://claude.ai/artifact/7s6QR1s2LfMynwB91Qos6A)
# from the hand-over proof results (read-only, touches no site). Then, with the Artifact + ArtifactData tools: upload automation-parts.csv and
# automation-tests.csv as assets (asset: true, one call each), `update` datasets/parts and datasets/tests with the new source.url + updated.at
# (pin if_version), and delete the old blobs. automation-fixes.csv is hand-written: re-upload it (datasets/fixes) only when a new cause is added.
# Every 3 hours while the proof runs (scheduled task "Bill To automation page refresh"); delete that task when the hand-over proof is finished.
cd "$(dirname "$0")" && timeout 180 python3 make_automation_csv.py && date -u +%Y-%m-%dT%H:%M:%SZ
