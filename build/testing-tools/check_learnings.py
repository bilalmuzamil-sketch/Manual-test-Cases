#!/usr/bin/env python3
"""Is every saved lesson still reachable and usable? (Rule 115) READ-ONLY.

  python3 build/testing-tools/check_learnings.py              # full check, asks GitHub too
  python3 build/testing-tools/check_learnings.py --offline    # skip GitHub (e.g. just before committing)
  python3 build/testing-tools/check_learnings.py --selftest   # break a copy six ways; each must be caught

Exit 0 = usable. Exit 1 = something a lesson depends on is broken; fix it before other work.
"""
import os, re, shutil, subprocess, sys, tempfile

CARD, LOG, INDEX = 'build/BEFORE-YOU-ACT.md', 'build/LEARNINGS-LOG.md', 'CLAUDE.md'
CARD_LIMIT = 8000           # the card loads every session; past this it stops being a card
FIRST_CHECKED = 46          # older entries are history: append-only, and some name files since moved


def run(cmd, cwd, timeout=40):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout.strip(), p.stderr.strip()
    except (OSError, subprocess.TimeoutExpired) as e:
        return 99, '', str(e)


def check(root, offline):
    bad, note = [], []
    path = lambda p: os.path.join(root, p)
    for p in (CARD, LOG, INDEX):
        if not os.path.exists(path(p)):
            return ['%s is missing' % p], note
    card, log, index = (open(path(p), encoding='utf-8').read() for p in (CARD, LOG, INDEX))

    if not re.search(r'(?m)^@%s\s*$' % re.escape(CARD), index):
        bad.append('%s does not import the card (line "@%s"), so it will not load' % (INDEX, CARD))
    if LOG not in index:
        bad.append('%s never names the lessons log' % INDEX)
    if len(card.encode()) > CARD_LIMIT:
        bad.append('the card is %d bytes, over %d: move detail to the log' % (len(card.encode()), CARD_LIMIT))

    heads = re.findall(r'(?m)^(?:### |\*\*)L(\d{4})\b', log)
    parts = re.split(r'(?m)^(?=(?:### |\*\*)L\d{4}\b)', log)
    recent = [p for p in parts if (m := re.match(r'(?:### |\*\*)L(\d{4})', p)) and int(m.group(1)) >= FIRST_CHECKED]
    for i in sorted(set(re.findall(r'\bL(\d{4})\b', card))):
        n = heads.count(i)
        if n != 1:
            bad.append('the card cites L%s, which the log holds %d times (must be exactly 1)' % (i, n))
    for i in sorted({h for h in heads if heads.count(h) > 1}):
        (bad if int(i) >= FIRST_CHECKED else note).append('L%s is used for more than one lesson' % i)
    for p in recent:
        i = re.match(r'(?:### |\*\*)L(\d{4})', p).group(1)
        if 'L' + i not in card and i != '0053':
            bad.append('L%s is in the log but no row of the card leads to it' % i)

    files = set(re.findall(r'build/[\w./-]+\.(?:py|mjs|sh|md|json)\b', card + '\n'.join(recent)))
    for f in sorted(files):
        if not os.path.exists(path(f)):
            bad.append('a lesson points at %s, which does not exist' % f)
            continue
        if f.endswith('.py'):
            try:
                compile(open(path(f), encoding='utf-8').read(), f, 'exec')
            except SyntaxError as e:
                bad.append('%s no longer loads: %s' % (f, e))
        elif f.endswith(('.mjs', '.sh')):
            rc, _, err = run(['node', '--check', path(f)] if f.endswith('.mjs') else ['bash', '-n', path(f)], root)
            if rc:
                bad.append('%s no longer loads: %s' % (f, (err.splitlines() or ['?'])[-1]))

    if not offline:
        keep = sorted(files | {CARD, LOG, INDEX})
        rc, out, _ = run(['git', 'status', '--porcelain', '--'] + keep, root)
        if rc or out:
            bad.append('not committed yet: ' + (out.replace('\n', '; ') or 'git could not answer'))
        _, branch, _ = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], root)
        _, head, _ = run(['git', 'rev-parse', 'HEAD'], root)
        rc, out, err = run(['git', 'ls-remote', 'origin', 'refs/heads/' + branch], root)
        if rc:
            bad.append('could not ask GitHub, so NOT proven saved: ' + err[-120:])
        elif not out.startswith(head):
            bad.append('GitHub does not hold this version of branch %s' % branch)
    return bad, note, len(files), len(recent)


def selftest(root):
    def broken(name, change):
        d = tempfile.mkdtemp()
        try:
            for p in ('CLAUDE.md',):
                shutil.copy(os.path.join(root, p), d)
            os.makedirs(os.path.join(d, 'build'))
            for e in ('BEFORE-YOU-ACT.md', 'LEARNINGS-LOG.md', 'QUICKBOOKS-AND-SIGN-IN-GUIDE-2026-12-09.md'):
                shutil.copy(os.path.join(root, 'build', e), os.path.join(d, 'build'))
            shutil.copytree(os.path.join(root, 'build/testing-tools'), os.path.join(d, 'build/testing-tools'))
            if change:
                change(d)
            return check(d, True)[0]
        finally:
            shutil.rmtree(d)

    def edit(p, a, b):
        def go(d):
            f = os.path.join(d, p); s = open(f, encoding='utf-8').read(); assert a in s, a
            open(f, 'w', encoding='utf-8').write(s.replace(a, b, 1))
        return go
    tool = 'build/testing-tools/make_evidence_image.py'
    cases = [('untouched copy', None, None),
             ('card not imported', edit(INDEX, '@' + CARD, ''), 'does not import'),
             ('tool deleted', lambda d: os.remove(os.path.join(d, tool)), 'does not exist'),
             ('tool damaged', edit(tool, 'import json', 'import json ('), 'no longer loads'),
             ('id used twice', edit(LOG, '**L0047 (', '**L0046 ('), 'L0046'),
             ('lesson not on the card', edit(CARD, '| L0051 |', '| |'), 'no row of the card'),
             ('card too long', edit(CARD, '# BEFORE', '#' + ' x' * 5000 + ' BEFORE'), 'over')]
    ok = True
    for name, change, want in cases:
        got = broken(name, change)
        good = (not got) if want is None else any(want in g for g in got)
        ok &= good
        print('  %s  %s%s' % ('PASS' if good else 'FAIL', name, '' if good else '  -> %r' % got))
    print('SELFTEST PASSED' if ok else 'SELFTEST FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    if '--selftest' in sys.argv:
        sys.exit(selftest(root))
    res = check(root, '--offline' in sys.argv)
    for n in res[1]:
        print('note (history, not a failure):', n)
    for b in res[0]:
        print('BROKEN:', b)
    if res[0]:
        print('%d PROBLEM(S): fix these before other work (Rule 115)' % len(res[0])); sys.exit(1)
    print('LEARNINGS USABLE: %d lessons on the card, %d files they rely on all present and loading%s'
          % (res[3], res[2], '' if '--offline' not in sys.argv else ' (GitHub not checked)'))
