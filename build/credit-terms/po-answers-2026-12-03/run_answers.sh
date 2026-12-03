#!/bin/bash
set -e
cd /home/user/Manual-test-Cases/build
H=credit-terms/po-answers-2026-12-03
python3 testing-tools/tms_results_snapshot.py snap --tms-section 91454 --out $H/snap-before-answers.json
python3 $H/write_answers.py --apply
python3 testing-tools/tms_results_snapshot.py snap --tms-section 91454 --out $H/snap-after-answers.json
python3 testing-tools/tms_results_snapshot.py compare $H/snap-before-answers.json $H/snap-after-answers.json > $H/snap-compare-answers.txt 2>&1 || true
echo DONE
