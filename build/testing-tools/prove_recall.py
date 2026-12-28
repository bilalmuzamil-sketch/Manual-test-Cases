#!/usr/bin/env python3
"""prove_recall.py — prove that saved learnings can be FOUND again (QA lead 24 Dec 2026: a learning that "becomes not useable" is not acceptable; Rule 127 amendment, L0935).
recall_questions.json holds questions in the words a later session would type and what must be among recall.py's first hits. Fails when a question finds nothing it should, and when one of the
newest learnings (from L0930 on) has no question at all. Run after every new learning; the self-test runs it too.  Usage: python3 build/testing-tools/prove_recall.py [--top 8]"""
import json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
T = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(T); top = sys.argv[sys.argv.index('--top') + 1] if '--top' in sys.argv else '8'
Q = json.load(open(f'{T}/recall_questions.json')); bad = []
sys.path.insert(0, T); import recall
def one(x):   # what recall.py prints for this question, in one process for many questions (a run of its own per question took minutes)
    o = '\n'.join(f'{f}:{l} {t} {sn}' for _, _, f, l, t, sn in recall.results(x['q'])[:int(top)])
    return x, [w for w in x['want'] if w in o]
os.nice(15); recall.joined()   # never in the way of a test run on the same computer
with ProcessPoolExecutor(3) as ex:
    for x, hit in ex.map(one, Q, chunksize=8):
        if not hit: bad.append(f'NOT FOUND: "{x["q"]}" should lead to {" or ".join(x["want"])}')
have = {w for x in Q for w in x['want']}; log = open(f'{B}/LEARNINGS-LOG.md').read()
for n in re.findall(r'^## (L(\d{4})) ', log, re.M):
    if int(n[1]) >= 930 and n[0] not in have: bad.append(f'NO QUESTION for {n[0]}: add one to recall_questions.json in the words you would search with')
print('\n'.join(bad) if bad else f'OK: {len(Q)} questions, every one leads to its learning'); sys.exit(1 if bad else 0)
