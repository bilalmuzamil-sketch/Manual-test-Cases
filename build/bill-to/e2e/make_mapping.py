# make_mapping.py — writes TMS-MAPPING.csv: every TMS run-62 test (run item, case id, section, title, manual result) and the spec + test that
# automates it (found by its "@c<case id>" tag in tests/*.spec.ts). Run from build/bill-to/e2e; needs the TMS token at /tmp/tms/token.
import csv, glob, re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'testing-tools')); import tms_prefix_sweep as t
N = {1: 'Passed', 2: 'Blocked', 3: 'Untested', 4: 'Retest', 5: 'Failed', 6: 'Skipped'}
import subprocess
auto = {}
# Playwright's own list (it expands tests generated in loops, whose ids are not written as a literal "@c…"); falls back to the files
lst = subprocess.run(['npx', 'playwright', 'test', '--list'], capture_output=True, text=True, timeout=180).stdout
for line in lst.splitlines():
    m = re.search(r"([0-9A-Za-z_.-]+\.spec\.ts):\d+:\d+ .*@c(\d+)", line)
    if m: auto.setdefault(m.group(2), m.group(1))
if not auto:
    for f in sorted(glob.glob('tests/*.spec.ts')):
        for m in re.finditer(r"@c(\d+)", open(f).read()): auto.setdefault(m.group(1), os.path.basename(f))
rows = [['run_item', 'case_id', 'section', 'title', 'manual_result', 'automated_in']]
for x in sorted(t.items(62), key=lambda x: x['display_order']):
    rows.append([x['id'], x['case_id'], x['section_name'], x['title'], N.get(x.get('current_status'), ''), auto.get(str(x['case_id']), '')])
csv.writer(open('TMS-MAPPING.csv', 'w', newline='')).writerows(rows)
done = sum(1 for r in rows[1:] if r[5]); print(f'{len(rows)-1} tests, {done} automated')
