#!/usr/bin/env python3
"""Rule 160: everything learned stays findable and gets used.
  python3 build/testing-tools/learn.py find <words>     search every note, tool and project state; prints file:line and the matching lines
  python3 build/testing-tools/learn.py check            exit 1 when a saved learning can no longer be reached (runs in the pre-commit hook)
  python3 build/testing-tools/learn.py selftest         proves the check fails on planted faults"""
import sys, re, os, glob, subprocess, signal
signal.signal(signal.SIGPIPE, signal.SIG_DFL)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX, REG, CORE = 'build/LEARNINGS-INDEX.md', 'build/LESSONS-REGISTER.md', 'CLAUDE.md'
MAX = {INDEX: 24000, CORE: 130000}   # the old 738 KB CLAUDE.md was cut off on load: a file that grows past its limit is a file nobody sees
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8', errors='replace').read()

def sources():
    pats = [INDEX, REG, 'build/APP-ACTIONS-PLAYBOOK.md', 'build/LEARNINGS-LOG.md', 'build/PO-QUESTIONS-OPEN.md', 'build/OUTSTANDING-ITEMS-REGISTER.md', 'build/tms/*.md', 'build/skills/*.md', 'build/rules/RULES-*.md', 'build/*/PROJECT-STATE.md', 'build/founder-mode/*/PROJECT-STATE.md',
            'build/**/PATH-MAP.md', 'build/founder-mode/*/*LEDGER*.md', 'build/OBSERVED-UI-LABELS-*.md', 'build/testing-tools/*.py', 'build/testing-tools/*.mjs']
    out = []
    for p in pats:
        for f in sorted(glob.glob(os.path.join(ROOT, p), recursive=True)):
            f = os.path.relpath(f, ROOT)
            if f not in out and 'RULES-61-ONWARD' not in f: out.append(f)   # another session's rules (Rule 118)
    return out

def find(words, top=12):
    words = [w.lower() for w in words]; hits = []
    for rank, f in enumerate(sources()):
        lines = rd(f).split('\n'); code = not f.endswith('.md')
        if code: lines = lines[:25]
        block, start, blocks = [], 0, []
        for i, l in enumerate(lines + ['# end']):
            if (l.startswith('#') and not code) or l.startswith('| L-') or (l.startswith('| ') and 'OUTSTANDING' in f) or i == len(lines):
                if block: blocks.append((start, block))
                block, start = [], i
            block.append(l)
        for s, b in blocks:
            t = (f + ' ' + '\n'.join(b)).lower(); n = sum(w in t for w in words)
            if n: hits.append(((-n, -max(sum(w in l.lower() for w in words) for l in b), rank), f, s, b))
    hits.sort(key=lambda h: h[0]); shown = [h for h in hits if h[0][0] == hits[0][0][0]][:top] if hits else []
    for (n, _, _), f, s, b in shown:
        print('\n%s:%d  [%d of %d words]  %s' % (f, s + 1, -n, len(words), b[0].strip()[:130]))
        for l in sorted((l for l in b[1:] if any(w in l.lower() for w in words)), key=lambda l: -sum(w in l.lower() for w in words))[:3]: print('     ' + l.strip()[:260])
    if not shown: print('Nothing saved about this. When you have learned it, save it in this same pass (Rule 160).')
    return 0

def check(idx=None, reg=None, core=None):
    idx, reg, core = idx or rd(INDEX), reg or rd(REG), core or rd(CORE); bad = []
    if INDEX not in core[:40000]: bad.append('%s does not point to %s near its top: no session would open it' % (CORE, INDEX))
    for name, text in ((INDEX, idx), (CORE, core)):
        if len(text.encode()) > MAX[name]: bad.append('%s is %d bytes, over %d: it risks being cut off when loaded; shorten it' % (name, len(text.encode()), MAX[name]))
    for path, anchor in re.findall(r'`(build/[^`\s]+?\.(?:md|py|mjs|sh|json))`(?: "([^"]+)")?', idx):
        if not os.path.exists(os.path.join(ROOT, path)): bad.append('index points to a file that is gone: ' + path)
        elif subprocess.run(['git', 'ls-files', '--error-unmatch', path], cwd=ROOT, capture_output=True).returncode: bad.append('index points to a file that is not saved in git: ' + path)
        elif anchor and anchor not in rd(path): bad.append('index points to "%s", no longer in %s' % (anchor, path))
    for t in ['build/testing-tools/tms_client.py'] + re.findall(r'`(build/[^`\s]+?\.py)`', idx):   # the tools the index names must not lean on missing files either
        if os.path.exists(os.path.join(ROOT, t)) and 'learn.py' not in t:
            for p in set(re.findall(r'(?<![\w/])build/[\w./-]+?\.(?:md|py|json)\b', rd(t))):
                if 'somewhere-else' not in p and not os.path.exists(os.path.join(ROOT, p)): bad.append('%s leans on a file that is gone: %s' % (t, p))
    nums = re.findall(r'^\| (L-\d+)', reg, re.M)
    for n in nums:
        if not re.search(re.escape(n) + r'\b', idx): bad.append('lesson %s is saved but not in the index: it would not be seen' % n)
    if len(nums) != len(set(nums)): bad.append('two lessons share a number')
    return bad

def selftest():
    i, r, c = rd(INDEX), rd(REG), rd(CORE); base = check(i, r, c)
    faults = {'lesson missing from the index': check(i, r + '\n| L-999 | x |', c), 'dead file': check(i + '\n`build/GONE.md`', r, c), 'moved section': check(i + '\n`%s` "no such words here 123"' % REG, r, c),
              'main file no longer points to the index': check(i, r, c.replace(INDEX, 'x')), 'main file too big to load': check(i, r, c + 'x' * 200000)}
    for k, v in faults.items(): print('OK  ' if len(v) > len(base) else 'BROKEN', 'caught:', k)
    return 0 if all(len(v) > len(base) for v in faults.values()) else 1

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['find'] and a[1:]: sys.exit(find(' '.join(a[1:]).split()))
    if a == ['selftest']: sys.exit(selftest())
    if a == ['check']:
        b = check(); print('\n'.join('LEARNING OUT OF REACH: ' + x for x in b) or 'learnings check passed: every lesson indexed, every pointer works'); sys.exit(1 if b else 0)
    sys.exit(__doc__)
