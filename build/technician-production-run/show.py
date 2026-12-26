#!/usr/bin/env python3
"""show.py <section number or case ids…> — print tests of run 90 compactly (repeated lines like "Attached pictures", Last checked and AUTOMATION left out)."""
import re, sys, glob, os
def short(c):
    """Shorter wording for my own reading only; the full text is in sections/."""
    tn = re.search(r'"(TP-S\d+-\d+)', c); c = c.replace(tn.group(1) + ' ', '~') if tn else c
    for a, b in [(r'\n[- ]*Use a desktop browser window about 1,700 px[^\n]*', ''), (r"\n[- ]*Sign in as a user whose role has 'Page Access → Reports', at the test location\.?", ''), (r'\n[ -]*Click Reports in the top menu\.', '\n[open]'), (r'\n - Click Technician Production in the Performance group\.', ''),
        (r'\n[\w-]+\.png', ''), (r'Step 1:\n - The Reports menu opens\.\n', ''), (r'Step 2:\n - The "Technician Production" report opens on the Completed tab\.\n', ''), (r' \((?:Reports → Timesheet Activities → New|clock in and out on the line)[^)]*\)', ''), (r': active staff members? at this location with Time Clock on', ''),
        (r' at this location with one approved line', ' w/ line'), (r'Estimated time ([\d.]+) hours', r'Est \1h'), (r' is marked Complete today', ' COMPLETE today'), (r'\n - Press Escape to close the panel\.', ' [Esc]'), (r'Have a customer named "~Customer"\.', ''), (r' for "~Customer"', ''), (r'\n - \s*\n', '\n'), (r'\n(Step \d+):\n - ', r'\n\1: ')]: c = re.sub(a, b, c)
    return c
H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:]
t = '\n'.join(open(f).read() for f in sorted(glob.glob(H + '/sections/*.txt')) if len(a[0]) > 3 or os.path.basename(f).startswith(a[0].zfill(2)))
for c in re.split(r'(?=^##### )', t, flags=re.M):
    if not c.strip() or (len(a[0]) > 3 and not any(c.startswith('##### ' + x) for x in a)): continue
    c = re.sub(r'\nAUTOMATION: READY[^\n]*|\nLast checked[^\n]*|\nAttached pictures|\n - \[img\][^\n]*|\n\[img\]|\n - Sign in as a user whose role has \'Page Access → Reports\', at the test location\.', '', c); c = short(c); print(re.sub(r'\n\s*\n+', '\n', c).strip())
