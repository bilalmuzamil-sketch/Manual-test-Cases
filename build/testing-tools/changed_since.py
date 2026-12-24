#!/usr/bin/env python3
"""changed_since.py (Rule 129): before correcting a test, see what another session already changed. Reads TMS only, writes nothing there.
    python3 build/testing-tools/changed_since.py save <copy.json> --run 70          # keep a copy of every test in the run
    python3 build/testing-tools/changed_since.py show <copy.json> [--cases 1,2]     # each changed test: when, and the exact lines
"""
import argparse, difflib, html, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bill-to-bv', 'tms'))
F = ('title', 'preconditions', 'steps', 'expected', 'refs')
lines = lambda x: [y.strip() for y in re.sub(r'<[^>]+>', '\n', html.unescape(x or '')).split('\n') if y.strip()]
def changes(old, new):
    out = [f"{x}: {l}" for x in F for l in difflib.unified_diff(lines(old.get(x)), lines(new.get(x)), n=0, lineterm='') if l[:3] not in ('---', '+++') and l[:2] != '@@']
    return out + ([f"folder: {old['section_id']} -> {new['section_id']}"] if old.get('section_id') != new.get('section_id') else [])
def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('do', choices=['save', 'show']); a.add_argument('copy'); a.add_argument('--run', type=int); a.add_argument('--cases'); a = a.parse_args()
    from tms_client import TMS
    t = TMS(); old = {} if a.do == 'save' else {k['id']: k for k in json.load(open(a.copy))}
    ids = [int(x) for x in a.cases.split(',')] if a.cases else list(old) or [i['case_id'] for i in t.get_all(f'/runs/{a.run}/items') if i.get('case_id')]
    now = list(ThreadPoolExecutor(6).map(t.case, ids))
    if a.do == 'save': json.dump(now, open(a.copy, 'w')); return print(len(now), 'tests saved')
    n = 0
    for k in now:
        o = old.get(k['id'])
        if o is None: print('NOT IN THE COPY', k['id'], k['title']); n += 1; continue
        d = changes(o, k)
        if d or o['version_no'] != k['version_no']: n += 1; print(f"C{k['id']} version {o['version_no']} -> {k['version_no']}, {k['updated_at'][:16]}"); [print('   ', x[:400]) for x in d]
    print(f"{len(now)} tests read, {n} changed since the copy")
if __name__ == '__main__': main()
