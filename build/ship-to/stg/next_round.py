#!/usr/bin/env python3
"""next_round.py 31 32 <end of the version> [start, epoch] — makes the scripts of the next Ship To repeat out of the last one (round-r31): only the round's own tags change, never a test number. With a start time, results that already ran after it on that version count. L1026: the server part of Staging can be older than the version its page shows."""
import glob, json, os, re, shutil, sys
A, B, VER = sys.argv[1:4]; H = os.path.dirname(os.path.abspath(__file__)); S = f'{H}/round-r{A}'; D = f'{H}/round-r{B}'; R = f'{H}/../run70'; L = '/tmp/claude-0/shipto'; os.makedirs(D, exist_ok=True)
def conv(t):
    t = re.sub(rf'(?<=[A-Za-z]){A}(?!\d)', B, t); t = re.sub(rf'((?:PART [AB]|QB US)) {A}(?!\d)', rf'\1 {B}', t); t = re.sub(rf'(\$\{{c\}}|\{{c\}}|<c>){A}(?!\d)', rf'\g<1>{B}', t); return re.sub(r"(VER', '|VER:-|VER=\$\{VER:-)[0-9a-f]{7}", rf'\g<1>{VER}', t).replace("('r%s', 'r%s'," % (B, int(A) - 1), "('r%s', 'r%s'," % (B, A))
for f in glob.glob(S + '/*'):
    p = f'{D}/{os.path.basename(f)}'
    if f.endswith('lists.json') or f.endswith('PLAN.md'): shutil.copy(f, p) if f.endswith('.json') else None; continue
    if os.path.isfile(f): open(p, 'w').write(conv(open(f).read())); os.chmod(p, 0o755)
for f in (f'judge_design_r{A}.py', f'judge-design-r{A}-own.json', f'qb_fill_r{A}.py', f'release_day_r{A}.py', f'r{A}_pairs.py', f'r{A}_hand.py'):
    if os.path.exists(f'{R}/{f}'): p = f'{R}/{conv(f)}'; open(p, 'w').write(conv(open(f'{R}/{f}').read())); os.chmod(p, 0o755)
if len(sys.argv) > 4:
    os.makedirs(f'{L}/r{B}/keep', exist_ok=True); open(f'{L}/r{B}.start', 'w').write(sys.argv[4])
    for a, b in (('/tmp/claude-0/qbo/out', 'qbo-out'), (L + '/rd/after', 'rd-after'), (L + '/portal', 'portal')): shutil.copytree(a, f'{L}/r{B}/keep/{b}', dirs_exist_ok=True) if os.path.isdir(a) else None
    for x in ('qb-prepared-staging.json', 'qb-credits-staging.json'): shutil.copy(f'{H}/{x}', f'{L}/r{B}/keep/')
os.system(f"grep -rnE '(^|[^0-9]){A}([^0-9]|$)' {D}/*.sh {D}/*.py {R}/*r{B}*.py | cut -c1-200")
