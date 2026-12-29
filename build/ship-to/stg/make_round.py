#!/usr/bin/env python3
"""make_round.py r30 — makes the scripts of a new whole Ship To round on Staging out of the last proven one (round r29 of 28 Dec 2026, L1017): stg/round-<r>/ and run70/*_<r>.py. Only the round's own tags change (r29, n29us, PART B 29 …), never a test number. Then edit nothing by hand: corrections go into the r29 originals or below."""
import glob, os, re, sys
R = sys.argv[1]; N = R[1:]; H = os.path.dirname(os.path.abspath(__file__)); D = f'{H}/round-{R}'; os.makedirs(D, exist_ok=True)
def conv(t): t = t.replace('repeat-1229', f'round-{R}').replace('r29.py', f'{R}.py'); t = re.sub(r'(?<=[A-Za-z])29', N, t); t = t.replace('${c}29', '${c}' + N).replace('{c}29', '{c}' + N).replace('<c>29', '<c>' + N); return re.sub(r'(PART [AB]) 29', rf'\1 {N}', t)
out = []
for f in glob.glob(f'{H}/repeat-1229/*'):
    if os.path.isfile(f): p = f'{D}/{conv(os.path.basename(f))}'; t = conv(open(f).read()); open(p, 'w').write(t); os.chmod(p, 0o755); out.append(p)
for f in ('judge_design_r29.py', 'judge-design-r29-own.json', 'qb_fill_r29.py', 'release_day_r29.py', 'r29_pairs.py', 'r29_hand.py', 'post_round.sh', 'save_round.sh'):
    b = conv(f) if 'r29' in f else f.replace('.sh', f'_{R}.sh'); p = f'{H}/../run70/{b}'; open(p, 'w').write(conv(open(f'{H}/../run70/{f}').read())); os.chmod(p, 0o755); out.append(p)

# ---- corrections learned at the end of round r29 (L1017), put in here so that every later round has them
def sub(f, a, b, n=1): t = open(f).read(); assert t.count(a) >= 1, (f, a[:80]); open(f, 'w').write(t.replace(a, b, n))
A, B, Q, PO = f'{D}/a.sh', f'{D}/b.sh', f'{D}/qb.sh', f'{H}/../run70/post_round_{R}.sh'
sub(A, '(LANES=4 ', '(LANES=${LN:-4} '); REL = "SECT=20 ST_LITERAL=1 ST_REL=1 ST_STAMP=none ST_T=480000 ./run.sh staging grel%s$c tests/run.spec.ts -g \"@c$c\"" % N
sub(A, f'  MODE=empty ./run.sh staging q{N}mapback', f'  for c in 10007842 10007844 10007846; do {REL}; done\n  MODE=empty ./run.sh staging q{N}mapback')
sub(A, f'  echo "CA{N} DONE', f'  for c in 10007840 10007841 10007843; do {REL}; done\n  echo "CA{N} DONE')
sub(B, 'LANES=4 ./lanes_new_tester.sh', 'LANES=${LN:-4} ./lanes_new_tester.sh'); sub(B, 'LANES=5 ./lanes_new_tester.sh', 'LANES=${LN:-4} ./lanes_new_tester.sh')
sub(B, f'SECT=13 ./run.sh staging g13r{N}5769', f'ST_WORKPLACE= SECT=13 ./run.sh staging g13r{N}5769')   # needs a location without QuickBooks
sub(B, f'echo "PART B {N} DONE', f'./run.sh staging sw{N} tests/112-legacy-switch.spec.ts\necho "PART B {N} DONE')   # pictures of the layout switch for 10005785
sub(Q, f'echo "QB{N} DONE', f'cd $Q; cp -r /tmp/claude-0/qbo/after /tmp/claude-0/qbo/after-before-{R} 2>/dev/null; bash $S/round-{R}/rel_read.sh ca > $L/rel-ca.log 2>&1; timeout 500 node before.mjs check "STAGING Canada" > $L/before-ca.txt 2>&1; bash $S/round-{R}/rel_read.sh us > $L/rel-us.log 2>&1; timeout 500 node before.mjs check "QA 2 US" > $L/before-us.txt 2>&1; timeout 200 node lists.mjs QB3-customer QB5-customer >> $L/before-us.txt 2>&1\necho "QB{N} DONE')
sub(PO, '9[128]|13|20', '9[0-9]|13|20')   # 93 and 97 are old proposal files of tests that stand in their own sections now
print(len(out), 'files'); print('\n'.join(os.path.relpath(p, H + '/..') for p in sorted(out)))
