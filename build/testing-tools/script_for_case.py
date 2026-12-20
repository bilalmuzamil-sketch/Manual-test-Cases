#!/usr/bin/env python3
"""script_for_case.py — RULE 169 (QA lead 2026-12-20): find the Playwright script(s) of a test case, so a reworded test's script is corrected in the
same pass. Searches every build/*/e2e/tests/*.spec.ts for "@c<id>" (TMS tag) or "C<id>" (TestRail) and says whether the case is in a hand-over set.
Usage: python3 build/testing-tools/script_for_case.py <case id> [<case id> …]   (prints file:line: test title; exit 0 always)"""
import glob, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def find(cid):
    cid = cid.lstrip('Cc'); hits = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*', 'e2e', 'tests', '*.spec.ts'))):
        for n, l in enumerate(open(f, encoding='utf8', errors='replace'), 1):
            if re.search(rf'(@c{cid}\b|\bC{cid}\b)', l) and re.search(r'\btest(\.\w+)?\(', l): hits.append((os.path.relpath(f, ROOT), n, l.strip()[:150]))
    ho = [os.path.relpath(h, ROOT) for h in glob.glob(os.path.join(ROOT, '*', 'e2e', 'handover', 'handover-cases.txt')) if cid in {x.strip() for x in open(h)}]
    return hits, ho
if __name__ == '__main__':
    for cid in sys.argv[1:]:
        hits, ho = find(cid)
        if not hits: print(f'RULE 169: case {cid} has no Playwright script — nothing to correct.'); continue
        for f, n, l in hits: print(f'RULE 169: case {cid} has a Playwright script at build/{f}:{n} — correct it to the new wording in this pass and run it twice on the site. {l}')
        if ho: print(f'RULE 169: case {cid} is in the hand-over set ({", ".join(ho)}) — note the change in the hand-over README.')
