"""design_judge_prep_final.py — 19 Dec 2026 (final pass on Staging): copy of design_judge_prep.py that reads TONIGHT's soft-mode re-run of the 35 design
tests (BT_SOFT=1, 22:54–23:26 UTC) instead of the queue 35 chunks: line log /tmp/claude-0/final/design-soft.log, output folders
/tmp/claude-0/out/final-design-soft/<test>-c<case>/. For each case it lists the case text + design pictures (/tmp/claude-0/design-ref/<case>/),
the failed soft checks and the step pictures. Writes /tmp/claude-0/judge-final/<case>.md.  Usage: python3 design_judge_prep_final.py [log] [outdir]"""
import os, re, sys, glob
ANSI = re.compile(r'\x1b\[[0-9;]*[A-Za-z]')
LOG = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/final/design-soft.log'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/out/final-design-soft'
os.makedirs('/tmp/claude-0/judge-final', exist_ok=True)
log = ANSI.sub('', open(LOG, encoding='utf-8', errors='replace').read())
blocks = re.split(r'\n\s+\d+\) tests/24-design\.spec\.ts:\d+:\d+ › ', log)
fails = {}
for b in blocks[1:]:
    m = re.search(r'@c(\d+)', b.split('\n', 1)[0])
    if not m: continue
    fails[m.group(1)] = [e.strip() for e in re.findall(r'Error: ([^\n]+)', b)]
for d in sorted(glob.glob(OUT + '/*')):
    m = re.search(r'c(\d{8})$', d)
    if not m: continue
    case = m.group(1); ref = f'/tmp/claude-0/design-ref/{case}/'
    steps = sorted(glob.glob(d + '/step-*.png'), key=lambda p: int(re.search(r'step-(\d+)', p).group(1))) + sorted(glob.glob(d + '/test-f*.png'))
    txt = open(ref + 'case.txt').read() if os.path.exists(ref + 'case.txt') else '(no case text)'
    with open(f'/tmp/claude-0/judge-final/{case}.md', 'w') as f:
        f.write(f'# {case}\n\n{txt}\n\n## Failed checks (soft)\n' + ('\n'.join('- ' + e for e in fails.get(case, [])) or '- none') +
                '\n\n## Step pictures\n' + '\n'.join('- ' + s for s in steps) + '\n\n## Design pictures\n' + '\n'.join('- ' + p for p in sorted(glob.glob(ref + 'design-*.png'))) + '\n')
    print(case, 'fails', len(fails.get(case, [])), 'pictures', len(steps))
