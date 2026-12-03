#!/bin/bash
# 3 Dec 2026 Credit Terms TMS pass (QA lead: "Named set + TMS repairs (Recommended)", "OK Go Head, and do not care about the nightly runs").
# Rule 142: photograph before, write, keep runs 59/8 in step, set the folder currency note (Rule 140), photograph after, compare.
set -e
cd /home/user/Manual-test-Cases/build
H=credit-terms/tms-2026-12-03
python3 $H/check_ct.py | tail -1
python3 testing-tools/tms_results_snapshot.py snap --tms-section 91454 --out $H/snap-before-2026-12-03.json
python3 $H/write_ct.py --apply
python3 $H/sync_runs.py --apply
python3 - <<'PY'
import sys; sys.path.insert(0, "testing-tools")
from tms_client import TMS
t = TMS(log_path="credit-terms/tms-2026-12-03/ops-write-2026-12-03.jsonl")
desc = ("Test cases are current as of 12/03/2026. Before you start testing, check whether the PRD, design or any other source has changed "
        "since then; if it has, update the test cases first.")
code, d = t.update_section(91454, description=desc); print("folder note", code)
PY
python3 testing-tools/tms_results_snapshot.py snap --tms-section 91454 --out $H/snap-after-2026-12-03.json
python3 testing-tools/tms_results_snapshot.py compare $H/snap-before-2026-12-03.json $H/snap-after-2026-12-03.json > $H/snap-compare-2026-12-03.txt 2>&1 || true
tail -40 $H/snap-compare-2026-12-03.txt
