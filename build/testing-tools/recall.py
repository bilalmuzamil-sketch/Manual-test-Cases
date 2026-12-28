#!/usr/bin/env python3
"""RECALL — "have I done something like this before, and where is it written down?" (Rule 127, QA lead 2026-10-13).

Run this BEFORE starting any new suite, task, probe or fix, with the words of the feature or the problem:

    python3 build/testing-tools/recall.py "drag a card to another technician"
    python3 build/testing-tools/recall.py "google analytics events" --top 20
    python3 build/testing-tools/recall.py "staging sign in cookie" --kind playbook,learning
    python3 build/testing-tools/recall.py "time zone" --ref origin/claude/slack-session-0sxnd9   # facts only (Rule 119)

It searches, without reading anything whole into your context (Rule 88):
  learning  build/LEARNINGS-LOG.md            one block per L-entry
  playbook  build/APP-ACTIONS-PLAYBOOK.md     one block per heading / dated bullet
  map       build/KNOWLEDGE-MAP.md            one row per "I am about to ..." line
  digest    build/kb/DIGEST-BY-AREA*          one block per bullet: every learning by area, with its L-entries (build_digest.py)
  skill     build/skills/*.md                 one block per heading
  rule      build/rules/RULES-*.md            one block per heading (never the 738 KB archive)
  project   build/*/PROJECT-STATE.md, RESUME-HERE.md, STAGING-READY.md, INTAKE-*.md, ANALYTICS-*.md, *-READY.md
  tool      build/testing-tools/* and build/*/run*/*.{mts,mjs,py,sh}   (file name + first comment lines)
and prints the best matches: score · kind · file:line · title · the line that matched. Open only what it points at.

Scoring (28 Dec 2026, after a saved note about labor types per location was drowned by project files and found out again):
a rare word counts more than a common one; words that stand together in ONE paragraph or bullet count most, then the title, then
the rest of the block; the learned stores (learning, playbook, digest, map, skill, rule, site facts) stand above project notes.
A whole-phrase hit adds a bonus. Short stop-words are ignored. Prefix matching (first 5 letters) lets
"seeding" find "seed", "timezone" find "time zone" via the synonym list.
"""
import argparse, bisect, glob, heapq, math, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STOP = set('a an the and or of to in on for with from by is are be was it this that as at into not no do does how what '
           'when where which who we i my me our you your can could should would will just then than there their'.split())
# Words people use for the same thing in this workspace. Extend freely: the cost of a missing synonym is a re-discovery.
SYN = {
    'login': ['sign-in', 'signin', 'sign in', 'quick-login', 'cookie', 'session', 'sso'],
    'signin': ['login', 'sign-in', 'quick-login', 'cookie', 'sso'],
    'cookie': ['sv_sso_session', 'phpsessid', 'cf_clearance', 'session'],
    'analytics': ['google analytics', 'ga4', 'g/collect', 'collect', 'debugview', 'event'],
    'ga': ['google analytics', 'analytics', 'g/collect', 'ga4'],
    'timezone': ['time zone', 'tz', 'utc', 'asia/karachi', 'edmonton'],
    'zone': ['timezone', 'tz', 'utc'],
    'drag': ['drop', 'dragging', 'reorder', 'reassign'],
    'drop': ['drag'],
    'testrail': ['case', 'run', 'add_case', 'update_case', 'result'],
    'ticket': ['jira', 'story defect', 'defect'],
    'jira': ['ticket', 'story defect'],
    'defect': ['ticket', 'story defect', 'bug'],
    'screenshot': ['picture', 'annotate', 'annotated', 'png'],
    'picture': ['screenshot', 'annotate'],
    'role': ['permission', 'roles & permissions', 'reset to template'],
    'permission': ['role', 'fe_permissions'],
    'staging': ['app.staging', 'staging-all', 'staging-ready'],
    'production': ['prod', 'app.shopview.com'],
    'prod': ['production', 'app.shopview.com'],
    'seed': ['seeding', 'zzautotest', 'test data', 'create'],
    'blocked': ['blocker', 'unblock', 'blocker_gate'],
    'offline': ['network error', 'sleep page', 'setoffline'],
    'keyboard': ['focus', 'tab', 'tabindex'],
    'technician': ['tech', 'lead technician', 'staff'],
    'lead': ['lead technician', 'reassign'],
    'schedule': ['shift', 'shifts'],
    'filter': ['search', 'filters'],
    'report': ['reports'],
    'ruling': ['decision', 'qa lead', 'po'],
    'po': ['product owner', 'chris ward', 'question sheet'],
    'question': ['po', 'question sheet', 'ask'],
    'precondition': ['preconds', 'setup', 'custom_preconds'],
    'preconditions': ['preconds', 'setup'],
    'automated': ['automation', 'atmstatus', 'vlad', 'vladimir'],
    'branch': ['qa branch', 'qa.shopview.com'],
    'sleep': ['wake up', 'asleep', 'sleeping'],
    'impersonate': ['impersonation', 'view as', 'switch-user'],
    'labor': ['labour'], 'labour': ['labor'],
    'workplace': ['location'], 'location': ['workplace'],
    'appointment': ['shift', 'schedule'], 'shift': ['appointment'],
    'flaky': ['unsteady', 'fails sometimes'],
    'render': ['fr-view', 'served-page', 'escaping'],
}

def words(q):
    return [w for w in re.findall(r"[a-z0-9_/.\-]+", q.lower()) if w not in STOP and len(w) > 1]

def read(path, ref):
    if ref:
        rel = os.path.relpath(path, ROOT)
        r = subprocess.run(['git', '-C', ROOT, 'show', f'{ref}:{rel}'], capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else ''
    try:
        with open(path, encoding='utf-8', errors='replace') as f: return f.read()
    except OSError: return ''

def files(ref):
    pats = {
        'learning': ['build/LEARNINGS-LOG.md', 'build/kb/LEARNINGS-LOG/[0-9]*.md', 'build/kb/LEARNINGS-LOG/INDEX.md'],
        'playbook': ['build/APP-ACTIONS-PLAYBOOK.md', 'build/kb/APP-ACTIONS-PLAYBOOK/[0-9]*.md'],
        'map': ['build/KNOWLEDGE-MAP.md'],
        'digest': ['build/kb/DIGEST-BY-AREA.md', 'build/kb/DIGEST-BY-AREA/[0-9]*.md'],   # 16 Dec 2026: every learning by area, one block per bullet
        'site': ['build/SITE-FACTS.md'],
        'skill': ['build/skills/*.md'],
        'rule': ['build/rules/RULES-*.md'],
        'project': ['build/*/PROJECT-STATE.md', 'build/*/*/RESUME-HERE.md', 'build/*/*/STAGING-READY.md',
                    'build/*/INTAKE-*.md', 'build/*/*/ANALYTICS-*.md', 'build/BLOCKED-*.md', 'build/*-METHOD.md',
                    'build/*-PROCESS.md', 'build/TESTING-RUNBOOK.md', 'build/OUTSTANDING-ITEMS-REGISTER.md',
                    'build/*/RESUME*.md', 'build/*/*.md', 'build/*/*/*.md'],   # 10 Dec 2026: resume notes, DEFECTS-FILED etc. were unindexed
        'tool': ['build/testing-tools/*', 'build/*/run*/*.mts', 'build/*/run*/*.mjs', 'build/*/run*/*.py', 'build/*/run*/*.sh',
                 'build/*/e2e/*.ts', 'build/*/*/tools/*', 'build/*/*/*.mjs', 'build/*/*/*.py', 'build/*/*/*.sh', 'build/*/*.mjs', 'build/*/*.py'],   # 10 Dec 2026: scripts outside run* folders (e.g. bill-to/stg) were unindexed
    }
    if ref:
        ls = subprocess.run(['git', '-C', ROOT, 'ls-tree', '-r', '--name-only', ref, 'build/'], capture_output=True, text=True).stdout.split()
        import fnmatch
        seen = set()
        for kind, ps in pats.items():
            for p in ps:
                for rel in ls:
                    if rel not in seen and fnmatch.fnmatch(rel, p) and 'ARCHIVE' not in rel: seen.add(rel); yield kind, os.path.join(ROOT, rel)
        return
    seen = set()
    for kind, ps in pats.items():
        for p in ps:
            for path in sorted(glob.glob(os.path.join(ROOT, p))):
                if path in seen: continue
                seen.add(path)
                if os.path.isfile(path) and 'ARCHIVE' not in path and not path.endswith('/recall.py') and os.path.getsize(path) < 3_000_000: yield kind, path
    # 10 Dec 2026 (QA lead: "there should not be a single learning/rule/playbook/skill/discovery ... not retrievable"): every other committed
    # note or script anywhere under build/ is indexed too — notes as 'project', scripts as 'tool' (1,031 files were invisible before).
    ls = subprocess.run(['git', '-C', ROOT, 'ls-files', 'build'], capture_output=True, text=True).stdout.split('\n')
    for rel in ls:
        if not rel.endswith(('.md', '.py', '.mjs', '.mts', '.sh', '.ts')) or 'ARCHIVE' in rel or '/node_modules/' in rel: continue
        path = os.path.join(ROOT, rel)
        if path in seen or not os.path.isfile(path) or os.path.getsize(path) >= 3_000_000: continue
        seen.add(path); yield ('project' if rel.endswith('.md') else 'tool'), path

HEAD = re.compile(r'^(#{1,4} |- \*\*\(\d{1,2} \w{3} 20\d\d|- \*\*\(20\d\d-|\| \*\*)')

def blocks(kind, path, text):
    lines = text.splitlines()
    if kind == 'tool':
        head = '\n'.join(lines[:12])
        yield 1, os.path.basename(path), head
        return
    if kind == 'digest':   # one block per bullet, titled with its area, so a hit points at one fact and its L-entries
        area = next((l[2:] for l in lines if l.startswith('# ')), '')
        for i, l in enumerate(lines, 1):
            if l.startswith('- ') or l.startswith('| 0') or l.startswith('| 1') or l.startswith('| 2'): yield i, f'[{area[:40]}] {l[2:160]}', area + '\n' + l
        return
    if kind == 'map':
        for i, l in enumerate(lines, 1):
            if l.startswith('|') and not set(l) <= set('|- '): yield i, l[:160], l
        return
    start, title, buf = 1, (lines[0] if lines else ''), []
    for i, l in enumerate(lines, 1):
        if HEAD.match(l) and buf:
            yield start, title, '\n'.join(buf)
            start, title, buf = i, l, []
        if not buf: title = l
        buf.append(l)
    if buf: yield start, title, '\n'.join(buf)

LEARNED = {'learning', 'playbook', 'digest', 'map', 'skill', 'rule', 'site'}
PARA = re.compile(r'\n\s*\n|\n(?=\s*(?:[-*|]|\d+\.) |\*\*)')

_A = {}
def hits(qws, low):
    out = set()
    for w in qws:
        alts = _A.get(w)
        if alts is None: alts = _A[w] = [w] + SYN.get(w, []) + ([w[:5]] if len(w) > 6 else [])
        for a in alts:
            if a in low: out.add(w); break
    return out

KEEP = 60
def rank(qws, phrase, cand, total):
    """cand: (kind, path, line, title, body, words hit in the block). Returns the same with a score in front, best first."""
    df = {w: sum(w in c[5] for c in cand) for w in set(qws)}; idf = {w: math.log(1 + total / (1 + df[w])) for w in df if df[w]}   # a word nobody wrote (a typing slip) does not count against the rest
    top = sum(idf.values()) or 1
    g = lambda ws: sum(idf[w] for w in ws) / top; out = []
    pre = []   # the best a block could reach; blocks that cannot come among the first KEEP are not read paragraph by paragraph
    for c in cand:
        gh = g(c[5])
        if gh > .12: w = 1 if c[0] in LEARNED else .75; gt = g(hits(qws, c[3][:400].lower())); pre.append((((8 if gh > .25 else 4) * gh + 4 * gt + 2 * gh + 4 * bool(phrase and gh > .9 and phrase in c[4].lower())) * w, gh, gt, w, c))
    pre.sort(key=lambda r: -r[0]); kept = []
    for bound, gh, gt, w, c in pre:
        if len(kept) >= KEEP and bound < kept[0]: break
        kind, path, line, title, body, h = c; low = body.lower(); best = 0; para = ''
        if gh > .25:   # a very long paragraph holds many words by chance: it counts less
            for q in PARA.split(low):
                x = g(hits(qws, q)) / (1 + max(0, len(q) - 700) / 3000)
                if x > best: best, para = x, q
            if para: k = low.find(para); para = body[k:k + len(para)] if len(low) == len(body) else para
        else: best = gh * .5
        v = round((8 * best + 4 * gt + 2 * gh + (4 if phrase and phrase in low else 0)) * w, 1); out.append((v,) + c[:5] + (h, para))
        heapq.heappush(kept, v) if len(kept) < KEEP else heapq.heappushpop(kept, v)
    out.sort(key=lambda r: (-r[0], r[1] != 'map', r[2], r[3])); return out

def search(q, kinds=None, ref=None):
    """The search itself, also used by recall_reminder.py (the hook that looks things up by itself)."""
    qws = list(dict.fromkeys(words(q))); phrase = q.lower().strip() if len(qws) > 1 else ''; cand = []; B = load(ref, kinds)
    H = {}; big, start = joined(ref, kinds)
    for w in qws:
        hits([w], '')   # fills _A[w], the words that mean the same
        for a in _A[w]:
            a = a.encode('ascii', 'replace'); i = big.find(a)
            while i >= 0:
                k = bisect.bisect_right(start, i) - 1; H.setdefault(k, set()).add(w); i = big.find(a, start[k + 1]) if k + 1 < len(start) else -1
    cand = [B[k][:5] + (H[k],) for k in sorted(H)]
    return qws, rank(qws, phrase, cand, len(B))

_J = {}
def joined(ref=None, kinds=None):
    key = (ref, tuple(sorted(kinds)) if kinds else None)
    if key not in _J:
        start, n = [], 0
        for b in load(ref, kinds): start.append(n); n += len(b[5]) + 1
        _J[key] = ('\x00'.join(b[5] for b in load(ref, kinds)).encode('ascii', 'replace'), start)   # one byte per letter: searched several times faster
    return _J[key]

def results(q, kinds=None, ref=None, least=0):
    """(score, kind, file, line, title, what matched), best first — what the command prints."""
    _, found = search(q, kinds, ref); res = []
    for v, kind, path, line, title, body, h, para in found[:KEEP]:
        if v < least: continue
        # the best paragraph, else the first line that carries a query word
        snip = ' '.join(para.split()) or next((l.strip() for l in body.splitlines()[1:] if any(w in l.lower() for w in h)), '')
        res.append((v, kind, os.path.relpath(path, ROOT), line, title.strip()[:120], snip[:170]))
    return res

_B = {}
def load(ref=None, kinds=None):
    """Every block once, kept for the next question of the same process."""
    key = (ref, tuple(sorted(kinds)) if kinds else None)
    if key not in _B: _B[key] = [(k, p, l, t, b, b.lower()) for k, p in files(ref) if not kinds or k in kinds for l, t, b in blocks(k, p, read(p, ref))]
    return _B[key]

def print_sections(a):
    """Print whole sections by heading, so a file of ANY size is read one section at a time (Rule 128)."""
    if a.rule:
        rx = re.compile(r'^(#{1,4}) .*\b(?:RULE|Rule|Standing Rule)\s+' + re.escape(a.rule) + r'(?![0-9])')
        paths = sorted(glob.glob(os.path.join(ROOT, 'build/rules/RULES-*.md')))
    else:
        if not a.file: sys.exit('--section needs --file')
        stem = os.path.splitext(os.path.basename(a.file))[0]
        paths = [os.path.join(ROOT, a.file)] + sorted(glob.glob(os.path.join(ROOT, 'build/kb', stem, '[0-9]*.md')))
        ws = words(a.section)
    n = 0
    for path in paths:
        lines = read(path, None).split('\n'); i = 0
        while i < len(lines):
            m = re.match(r'^(#{1,4}) ', lines[i])
            hit = m and ((a.rule and rx.match(lines[i])) or (a.section and all(w in lines[i].lower() for w in ws)))
            if hit:
                lvl = len(m.group(1)); j = i + 1
                while j < len(lines) and not (re.match(r'^(#{1,4}) ', lines[j]) and len(re.match(r'^(#{1,4}) ', lines[j]).group(1)) <= lvl):
                    j += 1
                print(f'===== {os.path.relpath(path, ROOT)}:{i+1}'); print('\n'.join(lines[i:j]).rstrip()); print(); n += 1; i = j
            else: i += 1
    if not n: print('no matching heading — try fewer words, or recall.py "<words>" to find where it lives')
    return 0

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('query', nargs='*')
    ap.add_argument('--top', type=int, default=15)
    ap.add_argument('--kind', help='comma list: learning,playbook,map,digest,site,skill,rule,project,tool')
    ap.add_argument('--ref', help='search another branch (git ref) instead of the working tree — facts only (Rule 119)')
    ap.add_argument('--min', type=int, default=2, help='minimum score to show')
    ap.add_argument('--show', type=int, default=0, help='also print the text of the best N blocks (up to 80 lines each)')
    ap.add_argument('--rule', help='print rule N in full with EVERY amendment, wherever it sits in the rule files (no size limit)')
    ap.add_argument('--section', help='print the section(s) whose heading contains these words; use with --file')
    ap.add_argument('--file', help='file for --section (a split store is searched across its parts too)')
    a = ap.parse_args()
    if a.rule or a.section: return print_sections(a)
    if not a.query: ap.error('give search words, or --rule N, or --section "<heading>" --file <path>')
    q = ' '.join(a.query); kinds = set(a.kind.split(',')) if a.kind else None
    res = results(q, kinds, a.ref, a.min)
    if not res:
        print(f'RECALL "{q}": nothing found. Try other words (the feature name, the screen, the error text) or --ref '
              'origin/claude/slack-session-0sxnd9. If it really is new, write what you learn into the right file in the '
              'same pass (Rule 93/127) so the next search finds it.')
        return 0
    print(f'RECALL "{q}" — {len(res)}{"+" if len(res) >= KEEP else ""} matching blocks, best {min(a.top, len(res))} shown (open only what you need):')
    for s, kind, rel, line, title, snip in res[:a.top]:
        print(f'{s:>4} {kind:<8} {rel}:{line}  {title}')
        if snip and snip != title: print(f'             ↳ {snip}')
    for s, kind, rel, line, title, snip in res[:a.show]:
        lines = read(os.path.join(ROOT, rel), None).split('\n')[line - 1:]
        end = next((k for k, l in enumerate(lines[1:], 1) if HEAD.match(l)), len(lines))
        print(f'\n===== {rel}:{line}'); print('\n'.join(lines[:min(end, 80)]).rstrip())
    return 0

if __name__ == '__main__':
    sys.exit(main())
