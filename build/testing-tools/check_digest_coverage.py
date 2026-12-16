#!/usr/bin/env python3
"""check_digest_coverage.py — proves the digest by area (build/kb/DIGEST-BY-AREA.md + build/kb/DIGEST-BY-AREA/*.md) covers EVERY learning
(QA lead 16 Dec 2026: "no learning should go in waste"). Lists every L-number in build/LEARNINGS-LOG.md and build/kb/LEARNINGS-LOG/0*.md and
every L-number the digest cites; exits 1 if a learning is neither cited in an area part nor listed (with a reason) in the index's final
section "Entries with no lasting fact", or if the digest cites an L-number the log does not have. Run by selftest_workspace.py.

Usage: python3 build/testing-tools/check_digest_coverage.py [--list]     (--list prints every uncovered number, not only the first 30)
Fix a failure with: python3 build/testing-tools/build_digest.py   (and, for an entry with nothing to keep, its NO_LASTING table)
"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LOGS = [os.path.join(ROOT, 'build/LEARNINGS-LOG.md')] + sorted(glob.glob(os.path.join(ROOT, 'build/kb/LEARNINGS-LOG/0*.md')))
INDEX = os.path.join(ROOT, 'build/kb/DIGEST-BY-AREA.md')
PARTS = sorted(glob.glob(os.path.join(ROOT, 'build/kb/DIGEST-BY-AREA/*.md')))
NOLAST = '## Entries with no lasting fact'

def main():
    hdr = re.compile(r'^#{2,4}\s+(L\d{3,4})\b', re.M)
    log, entries = set(), 0
    for f in LOGS:
        ids = hdr.findall(open(f, encoding='utf-8').read()); entries += len(ids); log |= set(ids)
    if not os.path.exists(INDEX):
        print(f'no digest at {os.path.relpath(INDEX, ROOT)} — run build_digest.py'); return 1
    idx = open(INDEX, encoding='utf-8').read()
    head, _, tail = idx.partition(NOLAST)
    if not _:
        print(f'the index has no "{NOLAST[3:]}" section'); return 1
    listed, bad_reason = set(), []
    for l in tail.splitlines():
        m = re.match(r'^- (L\d{4}) — (.+)$', l.strip())
        if m:
            listed.add(m.group(1))
            if len(m.group(2).split()) < 3: bad_reason.append(m.group(1))
    cited = set()   # only the reference bracket that ENDS a bullet counts — an L-number mentioned inside a fact proves nothing
    for f in PARTS:
        for l in open(f, encoding='utf-8'):
            m = re.search(r'\((L\d{4}[^()]*)\)\s*$', l) if l.startswith('- ') else None
            if m: cited |= set(re.findall(r'\bL\d{4}\b', m.group(1)))
    missing = sorted(log - cited - listed, key=lambda x: int(x[1:]))
    phantom = sorted((cited | listed) - log, key=lambda x: int(x[1:]))
    both = sorted(cited & listed, key=lambda x: int(x[1:]))
    print(f'learnings: {len(log)} L-numbers ({entries} entries) · cited in the digest: {len(log & cited)} · listed as no lasting fact: '
          f'{len(log & listed - cited)} · NOT covered: {len(missing)} · cited but not in the log: {len(phantom)}')
    lim = None if '--list' in sys.argv else 30
    if missing: print('  NOT COVERED:', ', '.join(missing[:lim]))
    if phantom: print('  CITED BUT NOT IN THE LOG:', ', '.join(phantom[:lim]))
    if bad_reason: print('  NO-LASTING-FACT ENTRY WITHOUT A REASON:', ', '.join(bad_reason))
    if both: print('  note: cited AND listed as no lasting fact (harmless):', ', '.join(both[:lim]))
    return 1 if (missing or phantom or bad_reason) else 0

if __name__ == '__main__':
    sys.exit(main())
