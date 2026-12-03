#!/bin/bash
set -e
cd /home/user/Manual-test-Cases/build
H=credit-terms/po-answers-2026-12-03
python3 testing-tools/tms_results_snapshot.py snap --tms-section 91454 --out $H/snap-before-round2.json
python3 $H/write_round2.py --apply
python3 testing-tools/tms_results_snapshot.py snap --tms-section 91454 --out $H/snap-after-round2.json
echo DONE
