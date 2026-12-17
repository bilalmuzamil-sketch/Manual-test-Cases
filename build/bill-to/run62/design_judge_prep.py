"""design_judge_prep.py — 17 Dec 2026: for each Bill To design test run in SOFT mode on Staging (queue 35, BT_SOFT=1), list what is needed to judge it
by hand: the case's own text (/tmp/claude-0/design-ref/<case>/case.txt), its design pictures (design-*.png there, fetched from the TMS case), the
checks that failed (from the Playwright line log of the chunk) and the step pictures taken (step-N.png). Writes /tmp/claude-0/judge/<case>.md.
Usage: python3 design_judge_prep.py <chunk-number> [<chunk-number> …]   (a number = queue 35 chunk; a name like stg36 = that re-run queue's log/output)"""
import os, re, sys, glob
ANSI = re.compile(r'\x1b\[[0-9;]*[A-Za-z]')
os.makedirs('/tmp/claude-0/judge', exist_ok=True)
for n in sys.argv[1:]:
    log = ANSI.sub('', open(f'/tmp/claude-0/q-stg35-c{n}.log' if n.isdigit() else f'/tmp/claude-0/q-{n}.log', encoding='utf-8', errors='replace').read())
    blocks = re.split(r'\n\s+\d+\) tests/24-design\.spec\.ts:\d+:\d+ › ', log)
    fails = {}
    for b in blocks[1:]:
        m = re.search(r'@c(\d+)', b.split('\n', 1)[0]);
        if not m: continue
        errs = [e.strip() for e in re.findall(r'Error: ([^\n]+)', b)]
        fails[m.group(1)] = errs
    for d in sorted(glob.glob(f'/tmp/claude-0/out/stg35-c{n}/*' if n.isdigit() else f'/tmp/claude-0/out/{n}/*')):
        m = re.search(r'c(\d{8})$', d)
        if not m: continue
        case = m.group(1); ref = f'/tmp/claude-0/design-ref/{case}/'
        steps = sorted(glob.glob(d + '/step-*.png')) + sorted(glob.glob(d + '/test-failed-*.png'))
        txt = open(ref + 'case.txt').read() if os.path.exists(ref + 'case.txt') else '(no case text)'
        with open(f'/tmp/claude-0/judge/{case}.md', 'w') as f:
            f.write(f'# {case}\n\n{txt}\n\n## Failed checks (soft)\n' + ('\n'.join('- ' + e for e in fails.get(case, [])) or '- none') +
                    '\n\n## Step pictures\n' + '\n'.join('- ' + s for s in steps) + '\n\n## Design pictures\n' + '\n'.join('- ' + p for p in sorted(glob.glob(ref + 'design-*.png'))) + '\n')
        print(case, 'fails', len(fails.get(case, [])), 'pictures', len(steps))
