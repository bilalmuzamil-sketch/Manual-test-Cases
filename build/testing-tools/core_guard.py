#!/usr/bin/env python3
"""CORE GUARD — add rules to CLAUDE.md §1 (the must-obey list) without ever dropping an instruction.
(QA lead, 2026-12-16: "In the future we would add more rules so you should have a nice mechaism to be able to add such
rules while ensuring that adding a new rule stays with you without dropping any instructions".)

The size cap is enforced by check_section1_size.py. This file enforces the other half of the §1 ADMISSION GATE —
"NOTHING IS DELETED BY THIS GATE … A gate that loses a ruling has failed" — and keeps the rule book's numbering whole.

    python3 build/testing-tools/core_guard.py check [--staged | --base <rev>]   # the gate (pre-commit runs --staged)
    python3 build/testing-tools/core_guard.py plan  [--need <bytes>]            # what could be moved out of §1
    python3 build/testing-tools/core_guard.py --selftest

check — fails (exit 1) when:
  (1) NOTHING DROPPED: a sentence that was in §1 at the base revision (default HEAD) is no longer in §1 AND cannot be
      found word for word in a home file: build/rules/RULES-*.md, build/skills/*.md, build/APP-ACTIONS-PLAYBOOK.md or
      CLAUDE.md outside §1. The archive and INTEGRITY.md do not count as homes (they hold old copies, not instructions).
      Comparison ignores markdown emphasis, backticks and line wrapping only — a reworded sentence counts as dropped
      until its old wording sits in its home. So the order is always: COPY the old sentence into the rule/skill, THEN
      shorten §1. Sentences under 30 characters are ignored (labels, pointers).
  (2) NUMBERING WHOLE: the Standing Rules in build/rules/RULES-*.md run 1..N with no gap or duplicate; CLAUDE.md §2 has
      exactly one index row per rule; "There are **N numbered Standing Rules**" and "all N rules" both say N.
  (3) POINTERS RESOLVE: every "(NN)" / "(NN · MM)" rule number in a §1 bullet heading is ≤ N, and every backticked
      build/… path in §1 exists.
  (4) SIZE: delegates to check_section1_size.py (cap 20,000 bytes).
plan — lists §1 fragments that look like EVIDENCE (quotes, dates, examples, "Full text", worked cases, parentheses), with
their byte cost, largest first: the candidates to move into the rule/skill the bullet points at (gate clauses 2 and 5).

HOW TO ADD A RULE TO §1 (the mechanism)
  1. Write the rule in full in build/rules/RULES-61-ONWARD.md; add its §2 index row; bump the two counts.
  2. Draft the §1 text: imperative only, ≤ 400 bytes per subject; if a bullet on that subject exists, AMEND it.
  3. If check_section1_size.py says it will not fit: run `core_guard.py plan --need <bytes>`, pick EVIDENCE (never an
     imperative), copy it word for word into the rule or skill the bullet points at, then shorten §1.
  4. Run `core_guard.py check` — it must exit 0 — and record the admission in build/rules/INTEGRITY.md.
  The pre-commit hook (build/git-hooks/pre-commit) runs step 4 on every commit that stages CLAUDE.md.
"""
import argparse, os, re, subprocess, sys, tempfile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
START, END = '## 1 · CRITICAL CORE', '## 2 · THE RULE INDEX'
MIN_LEN = 30


def git(*a, repo=REPO):
    return subprocess.run(['git', *a], cwd=repo, capture_output=True, text=True)


def read_rev(path, rev, repo=REPO):
    """rev: None = working tree, ':' = staged index, else a git revision."""
    if rev is None:
        try: return open(os.path.join(repo, path), encoding='utf-8').read()
        except OSError: return None
    r = git('show', f'{rev}{path}' if rev == ':' else f'{rev}:{path}', repo=repo)
    return r.stdout if r.returncode == 0 else None


def list_files(rev, repo=REPO):
    if rev is None:
        out = []
        for d, _, fs in os.walk(os.path.join(repo, 'build')):
            out += [os.path.relpath(os.path.join(d, f), repo) for f in fs]
        return out
    r = git('ls-files', '-s', repo=repo) if rev == ':' else git('ls-tree', '-r', '--name-only', rev, repo=repo)
    lines = r.stdout.splitlines()
    return [l.split('\t', 1)[1] for l in lines] if rev == ':' else lines


def section1(text):
    a = text.index(START); b = text.index(END, a)
    return text[a:b], text[:a] + text[b:]


def norm(s):
    s = re.sub(r'\*\*|`|(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)', '', s)
    s = re.sub(r'^\s*[->]\s+', ' ', s, flags=re.M)
    return re.sub(r'\s+', ' ', s).strip()


def sentences(sec):
    flat = norm(sec)
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z🛑🔒🎨⚠️("“*0-9])', flat)
    return [p.strip() for p in parts if len(p.strip()) >= MIN_LEN]


def home_files(names):
    keep = []
    for n in names:
        if n.startswith('build/rules/') and os.path.basename(n).startswith('RULES-') and n.endswith('.md'): keep.append(n)
        elif n.startswith('build/skills/') and n.endswith('.md'): keep.append(n)
        elif n == 'build/APP-ACTIONS-PLAYBOOK.md': keep.append(n)
    return keep


def check_dropped(base, head, repo=REPO):
    old_c, new_c = read_rev('CLAUDE.md', base, repo), read_rev('CLAUDE.md', head, repo)
    if old_c is None: return [], 'no base CLAUDE.md — nothing to compare'
    old1, _ = section1(old_c); new1, new_rest = section1(new_c)
    new1n = norm(new1)
    gone = [s for s in sentences(old1) if s not in new1n]
    if not gone: return [], f'{len(sentences(old1))} §1 sentences at base, all still in §1'
    corpus = norm(new_rest) + '\n'
    for f in home_files(list_files(head, repo)):
        t = read_rev(f, head, repo)
        if t: corpus += norm(t) + '\n'
    missing = [s for s in gone if s not in corpus]
    return missing, f'{len(gone)} sentence(s) left §1; {len(gone) - len(missing)} found word for word in a home file'


def rule_numbers(repo, rev):
    nums = []
    for f in sorted(list_files(rev, repo)):
        if f.startswith('build/rules/RULES-') and f.endswith('.md'):
            t = read_rev(f, rev, repo) or ''
            nums += [int(m) for m in re.findall(r'^(\d{1,3})\. \*\*', t, re.M)]
    return nums


def check_numbering(head, repo=REPO):
    probs = []
    nums = rule_numbers(repo, head)
    n = max(nums) if nums else 0
    dup = sorted({x for x in nums if nums.count(x) > 1}); gap = sorted(set(range(1, n + 1)) - set(nums))
    if dup: probs.append(f'rule numbers defined twice in RULES-*.md: {dup}')
    if gap: probs.append(f'rule numbers missing from RULES-*.md: {gap}')
    c = read_rev('CLAUDE.md', head, repo)
    rows = [int(x) for x in re.findall(r'^\| \*\*(\d{1,3})\*\* \|', c, re.M)]
    if sorted(rows) != list(range(1, n + 1)):
        probs.append(f'§2 index rows != rules 1..{n}: missing {sorted(set(range(1, n + 1)) - set(rows))}, '
                     f'extra/duplicate {sorted({x for x in rows if rows.count(x) > 1 or x > n})}')
    for pat, what in ((r'There are \*\*(\d+) numbered Standing Rules\*\*', '"There are N numbered Standing Rules"'),
                      (r'THE RULE INDEX — all (\d+) rules', '"all N rules"')):
        m = re.search(pat, c)
        if not m or int(m.group(1)) != n: probs.append(f'{what} says {m.group(1) if m else "nothing"}, rules file has {n}')
    return probs, n


def check_pointers(head, n, repo=REPO):
    probs = []
    s1, _ = section1(read_rev('CLAUDE.md', head, repo))
    files = set(list_files(head, repo)) if head is not None else None
    for line in s1.splitlines():
        if line.startswith('- **'):
            head_txt = line.split('.**', 1)[0]
            for grp in re.findall(r'\(([\d ·/+,]+)\)', head_txt):
                for x in re.findall(r'\d+', grp):
                    if int(x) > n: probs.append(f'§1 bullet points at rule {x}, but there are only {n}: {line[:80]}')
    for p in set(re.findall(r'`(build/[^`\s<>*]+?)`', s1)):
        p = p.rstrip('/.,')
        exists = (p in files or any(f.startswith(p + '/') for f in files)) if files is not None else os.path.exists(os.path.join(repo, p))
        if not exists: probs.append(f'§1 names a path that does not exist: {p}')
    return probs


EVID = re.compile(r'\((?:[^()]|\([^()]*\))*\)|\*"[^"]+"\*|"[^"]{40,}"|(?:Full text|Worked|Worked miss|Precedent|e\.g\.|example|Bar \()[^.]*\.')


def plan(need, repo=REPO):
    s1, _ = section1(read_rev('CLAUDE.md', None, repo))
    cands = []
    bullet = ''
    for line in s1.splitlines():
        if line.startswith('- **') or line.startswith('> **'): bullet = re.sub(r'\*', '', line)[:70]
        for m in EVID.finditer(line):
            frag = m.group(0)
            if len(frag.encode()) >= 25: cands.append((len(frag.encode()), bullet, frag))
    cands.sort(reverse=True)
    print(f'§1 evidence-like fragments (move to the rule/skill the bullet points at; NEVER an imperative). need {need} bytes')
    tot = 0
    for b, bl, f in cands[:40]:
        tot += b
        print(f'{b:5d}  [{bl}]\n       {f[:200]}')
    print('Read each before moving: a parenthesis can hold an imperative. Copy it word for word into its home, then shorten §1.')


def run_check(base, head):
    ok = True
    missing, info = check_dropped(base, head)
    print('NOTHING DROPPED:', info)
    for s in missing:
        ok = False; print('  DROPPED (not found in any home file):', s[:300])
    nprob, n = check_numbering(head)
    print(f'NUMBERING: rules 1..{n}', 'whole' if not nprob else '')
    for p in nprob: ok = False; print('  ', p)
    pprob = check_pointers(head, n)
    print('POINTERS:', 'all resolve' if not pprob else '')
    for p in pprob: ok = False; print('  ', p)
    if head is None:
        r = subprocess.run([sys.executable, os.path.join(REPO, 'build/testing-tools/check_section1_size.py')], capture_output=True, text=True)
        print('SIZE:', ' '.join(l.strip() for l in r.stdout.splitlines() if l.strip().startswith(('size', 'head', 'over'))))
        if r.returncode != 0: ok = False
    if not ok:
        print('\nCORE GUARD: REFUSED. A dropped sentence goes word for word into the rule or skill it belongs to FIRST, then '
              '§1 is shortened ("a gate that loses a ruling has failed"). Fix the numbering/pointers listed above.')
    else:
        print('CORE GUARD: PASS')
    return 0 if ok else 1


def selftest():
    tmp = tempfile.mkdtemp()
    def sh(*a): subprocess.run(a, cwd=tmp, check=True, capture_output=True)
    sh('git', 'init', '-q'); sh('git', 'config', 'user.email', 't@t'); sh('git', 'config', 'user.name', 't')
    os.makedirs(os.path.join(tmp, 'build/rules')); os.makedirs(os.path.join(tmp, 'build/skills'))
    claude = ('# X\nThere are **2 numbered Standing Rules**.\n## 1 · CRITICAL CORE\n'
              '- **RULE ONE (1).** Always do the first important thing in full. Evidence: it was learned on a long day (2026-01-01).\n'
              '- **RULE TWO (2).** Never do the second forbidden thing anywhere at all.\n'
              '## 2 · THE RULE INDEX — all 2 rules\n| **1** | one |\n| **2** | two |\n')
    rules = '1. **ONE.** Always do the first important thing in full.\n\n2. **TWO.** Never.\n'
    open(os.path.join(tmp, 'CLAUDE.md'), 'w').write(claude); open(os.path.join(tmp, 'build/rules/RULES-01-20.md'), 'w').write(rules)
    sh('git', 'add', '-A'); sh('git', 'commit', '-qm', 'base')
    res = []
    def t(name, cond): res.append(cond); print(('PASS ' if cond else 'FAIL ') + name)
    m, _ = check_dropped('HEAD', None, repo=tmp); t('unchanged §1: nothing dropped', m == [])
    open(os.path.join(tmp, 'CLAUDE.md'), 'w').write(claude.replace(' Evidence: it was learned on a long day (2026-01-01).', ''))
    m, _ = check_dropped('HEAD', None, repo=tmp); t('evidence removed without a home: caught', len(m) == 1 and 'long day' in m[0])
    open(os.path.join(tmp, 'build/rules/RULES-01-20.md'), 'w').write(rules + '\n§1 text moved here: Evidence: it was learned on a long\nday (2026-01-01).\n')
    m, _ = check_dropped('HEAD', None, repo=tmp); t('same evidence copied word for word (re-wrapped) into the rule: accepted', m == [])
    open(os.path.join(tmp, 'CLAUDE.md'), 'w').write(claude.replace('Never do the second forbidden thing anywhere at all.', 'Avoid the second thing.'))
    m, _ = check_dropped('HEAD', None, repo=tmp); t('an imperative reworded (softened) in §1: caught', any('second forbidden' in x for x in m))
    p, n = check_numbering(None, repo=tmp); t('numbering whole on the fixture', p == [] and n == 2)
    open(os.path.join(tmp, 'build/rules/RULES-01-20.md'), 'a').write('\n3. **THREE.** New.\n')
    p, n = check_numbering(None, repo=tmp); t('a rule added without its index row and count: caught', len(p) >= 2)
    open(os.path.join(tmp, 'CLAUDE.md'), 'w').write(claude.replace('(2).**', '(9).**'))
    t('a §1 pointer to a rule that does not exist: caught', any('rule 9' in x for x in check_pointers(None, 2, repo=tmp)))
    # real repo: §1 at HEAD vs working tree must be clean of drops for the current file to be trusted
    ok = all(res); print('selftest:', 'ALL PASS' if ok else 'FAILURES', f'({len(res)} checks)'); return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', nargs='?', choices=['check', 'plan'])
    ap.add_argument('--staged', action='store_true'); ap.add_argument('--base', default='HEAD')
    ap.add_argument('--need', type=int, default=0); ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest: sys.exit(selftest())
    if a.cmd == 'plan': plan(a.need); return
    if a.cmd == 'check': sys.exit(run_check(a.base, ':' if a.staged else None))
    print(__doc__)


if __name__ == '__main__':
    main()
