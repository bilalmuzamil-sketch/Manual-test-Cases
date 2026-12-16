#!/usr/bin/env python3
"""build_digest.py — builds the DIGEST BY AREA of every learning (QA lead 16 Dec 2026: "make sure that you also use the learnings
from all previous testing you did, no learning should go in waste").

Reads every L-entry in build/LEARNINGS-LOG.md and its moved parts build/kb/LEARNINGS-LOG/0*.md (never into anyone's context — Rule 88),
sorts each entry into ONE area (keyword/tag scoring + the AREA_OF overrides below), states it as one bullet (the entry's title, plus its
"Reusable rule"/"Rule"/"Fix" line when the title is a story), merges near-duplicate bullets in an area into one that cites them all, drops
an entry another entry supersedes (the superseding bullet says "supersedes L0xyz"), and writes:

  build/kb/DIGEST-BY-AREA.md            index: one line per area + its bullet count, and the final "Entries with no lasting fact" list
  build/kb/DIGEST-BY-AREA/NN-<area>.md  one part per area: "See also" pointers (playbook sections, PROJECT-STATE files) + bullets, newest first

Usage:
  python3 build/testing-tools/build_digest.py            rebuild the digest (run it in the SAME pass as any new L-entry)
  python3 build/testing-tools/build_digest.py --check    exit 1 if the committed digest is not what a fresh build would write
  python3 build/testing-tools/build_digest.py --area L0813   print the area an entry lands in (to decide an override)
Then: python3 build/testing-tools/check_digest_coverage.py   (exit 0 = every L-number cited or listed as no lasting fact)

To correct the digest, edit the tables below (AREA_OF, FACT_OF, NO_LASTING, SUPERSEDES) — never hand-edit the generated files.
"""
import glob, os, re, sys, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LOGS = ['build/LEARNINGS-LOG.md'] + sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'build/kb/LEARNINGS-LOG/0*.md')))
OUT_INDEX = 'build/kb/DIGEST-BY-AREA.md'
OUT_DIR = 'build/kb/DIGEST-BY-AREA'
BILL_TO_LESSONS = 'build/bill-to/LESSONS-BILL-TO.md'

# ---- areas: key, title, keywords (a tag hit scores 3, a title hit 2, a hit in the first 600 characters 1), see-also pointers -------------
AREAS = [
 ('signin', 'Sign-in and sessions (QA sites, Staging, production, cookies, quick-login)',
  ['signin', 'sign-in', 'sign in', 'login', 'log in', 'cookie', 'sv_sso', 'phpsessid', 'cloudflare', 'cf_clearance', 'quick-login', 'quicklogin',
   'session', 'otp', 'password', 'sso', 'signout', 'sign out', 'switch-user', 'impersonat', '2fa', 'credential'],
  ['playbook §A. Auth & session', 'playbook "THE THREE-COOKIE LADDER ON A QA BRANCH API HOST"', 'playbook "CORRECTION 2026-09-17 — sv_sso_session DOES EXPIRE"',
   'build/SITE-FACTS.md (sign-in per site)', 'build/skills/14-ACCESS-RESILIENCE.md', 'build/ENVIRONMENT-CREDENTIALS.md']),
 ('sites', 'Sites and environments (which site has what, builds changing)',
  ['qa-site', 'qa site', 'qa-branch', 'qa branch', 'staging', 'production', 'prod ', 'build ', 'redeploy', 'deploy', 'version', 'environment',
   'site-facts', 'site facts', 'v26.', 'feature flag', 'enabled on', 'sleeping', 'organization feature'],
  ['build/SITE-FACTS.md (read before any probe, Rule 156)', 'playbook §B. Environment / location', 'playbook §K. PRODUCTION access',
   'playbook "CREATING A SECOND ORGANISATION ON A QA BRANCH"', 'playbook "HOW SHOPVIEW WORKS ON v26.50.x"', 'build/PROD-VS-STAGING-COMPARE-METHOD.md']),
 ('tz', 'Locations and time zones',
  ['timezone', 'time zone', 'time-zone', 'asia/karachi', 'location', 'utc', 'clock', 'edmonton'],
  ['Rule 125 (set the location zone to the browser zone and prove it)', 'playbook §B. Environment / location', 'build/testing-tools/tz-match-check.mjs (if present: recall.py "tz-match-check")']),
 ('wo', 'Work orders and lines',
  ['work order', 'work-order', 'wo line', 'wo-line', 'labor', 'labour', 'line status', 'complaint', 'authorize', 'authorise', 'estimate', 'canned line', 'new line'],
  ['playbook §C. Work Orders', 'playbook §D. WO Lines', 'playbook "§Y — WORK ORDER LINES: EVERY STATUS AND EVERY OPERATION"',
   'playbook "CREATE INVOICE IS GATED ON THE WORK ORDER BEING COMPLETE"', 'playbook "PROVEN: UI-driven WO seeding"']),
 ('parts', 'Parts, part sales, inventory, picking',
  ['part sale', 'part-sale', 'parts', 'part number', 'inventory part', 'add part', 'inventory', 'picking', 'pick ', 'vendor invoice', 'special order',
   'purchase order', 'receive', 'stock', 'core charge', 'vendor'],
  ['playbook §E. Parts', 'playbook "§X — ORDERING AND RECEIVING A SPECIAL-ORDER PART"', 'playbook "§Z — PART SALES, PART SALE CREDITS, CREDIT MEMOS"',
   'build/inline-add-edit-parts/PROJECT-STATE.md']),
 ('inv', 'Invoices, credits, reverse',
  ['invoice', 'credit memo', 'credit-memo', 'reverse', 'issue credit', 'credit note', 'void', 'finance tab'],
  ['playbook INVOICING / PAYMENTS', 'playbook "Credit memo states — how to CREATE each one"', 'playbook "INVOICE-DESIGN LANE — ROUTES AND CONTROLS"',
   'build/invoice-ui-refresh/PROJECT-STATE.md']),
 ('pay', 'Payments, deposits, refunds',
  ['payment', 'deposit', 'refund', 'overpa', 'charge account', 'pay ', 'store credit', 'remit'],
  ['playbook INVOICING / PAYMENTS', 'playbook "CUSTOMER PORTAL (ShopPay) — staging entry"']),
 ('cust', 'Customers, contacts, Bill To, credit terms',
  ['sv-11638', 'sv11638', 'run 62', 'qb1', 'bill-to', 'bill to', 'billto', 'customer', 'contact', 'credit-terms', 'credit term', 'net 30',
   'change-customer', 'fleet', 'vehicle', 'vin'],
  [BILL_TO_LESSONS + ' (Bill To write-up — read it instead of re-deriving Bill To detail)', 'build/bill-to/PROJECT-STATE.md',
   'build/credit-terms/PROJECT-STATE.md', 'playbook CUSTOMERS / VENDORS', 'playbook "HOW SHOPVIEW WORKS ON v26.50.x"']),
 ('roles', 'Roles and permissions',
  ['role', 'permission', 'fe_permissions', 'reset to template', 'staff', 'custom-roles', 'see financial', 'seefinancial', 'access level'],
  ['Rule 118 (Reset To Template proves a role is default)', 'playbook §G. Roles & permissions testing', 'playbook ROLES / STAFF / ADMIN',
   'playbook "STAGING — permissions, roles and location switching"', 'build/custom-roles/PROJECT-STATE.md', 'build/CUSTOM-ROLES-PERMISSION-VIU-PROCESS.md']),
 ('reports', 'Reports and lists (filters, exports, aging)',
  ['aging', 'a/r', 'sv11315', 'overdue', 'days past', 'report', 'filter', 'export', 'csv', 'list ', 'dashboard', 'sales by',
   'technician utilization', 'wip', 'inventory value', 'column', 'sort'],
  ['build/aging-reports/PROJECT-STATE.md', 'build/report-suite/PROJECT-STATE.md', 'build/filters/PROJECT-STATE.md',
   'playbook "N. REPORT SUITE QA BRANCH sv8582"', 'playbook "§O — FILTERS QA BRANCH"', 'playbook "§S — LIST ENDPOINTS DO NOT ALL TAKE THE SAME PAGING PARAMETERS"']),
 ('pdf', 'Printed documents / PDF',
  ['pdf', 'print', 'printer', 'printed'],
  ['build/printer-friendly-wo/PROJECT-STATE.md', 'playbook "INVOICE-DESIGN LANE — ROUTES AND CONTROLS"']),
 ('portal', 'Customer portal and card reader',
  ['portal', 'shoppay', 'shop pay', 'card reader', 'stripe', 'terminal', 'tap to pay', 'stripe-terminal'],
  ['playbook "CUSTOMER PORTAL (ShopPay) — staging entry"', 'build/SITE-FACTS.md (sv12289 is the shop site the portal accepts)']),
 ('qb', 'QuickBooks',
  ['quickbooks', 'quick-books', 'qbo', 'qb sandbox', 'intuit'],
  ['playbook "QUICKBOOKS — the QA lead\'s sandbox companies"', 'build/SITE-FACTS.md']),
 ('ah', 'Accounting Hub',
  ['accounting hub', 'accountinghub', 'accounting-hub', 'ibs'],
  ['build/SITE-FACTS.md (Accounting Hub per site)', BILL_TO_LESSONS]),
 ('sched', 'Schedule / WO board / tech view',
  ['run498', 'run 498', 'wob', 'minimap', 'undo', 'lead technician', 'reassign', 'tech-view', 'schedule', 'wo-board', 'wo board', 'tech view',
   'techview', 'technician', 'card-size', 'density', 'board', 'shift', 'drag', 'calendar', 'timesheet', 'clock in'],
  ['build/wo-board-tech-view/PROJECT-STATE.md', 'build/schedule/PROJECT-STATE.md', 'playbook "§P — SCHEDULE QA BRANCH sv8685"',
   'playbook "§T — AN AUTOMATED KEYBOARD SWEEP CAN CLOCK YOU IN"']),
 ('gs', 'Global search',
  ['sv9160', 'gs_', 'global search', 'global-search', 'search modal', 'search panel', 'search service', 'scope tab', 'typequery', 'palette',
   'search term', 'prefix match', 'recent activity', 'keyword search', 'search', 'pg_trgm', 'gs-'],
  ['build/global-search/PROJECT-STATE.md', 'playbook "§GS — GLOBAL SEARCH V2"', 'playbook "GS.5 — UNBLOCKING RECIPES"',
   'playbook "§Y — THE IN-PAGE LIST SEARCH IS NOT THE GLOBAL SEARCH"', 'build/global-search/e2e']),
 ('fees', 'Fees and discounts',
  ['fee', 'discount', 'adjustment', 'shop supplies', 'tax'],
  ['build/fees-discounts/PROJECT-STATE.md', 'playbook §F. Adjustments / Fees & Discounts', 'playbook "FEES & DISCOUNTS (qb env)"']),
 ('analytics', 'Google Analytics events',
  ['page_location', 'sv11722', 'analytics', 'ga4', 'g/collect', 'debugview', 'gtag'],
  ['Rule 107 amendment 2026-10-12 (test the events the product sends, not Google\'s report)', 'recall.py "google analytics"']),
 ('design', 'Invoice design / UI layout',
  ['design', 'figma', 'layout', 'tooltip', 'emptystate', 'empty state', 'font', 'spacing', 'long value', 'overflow'],
  ['build/invoice-ui-refresh/PROJECT-STATE.md', 'build/invoice-design-selection/PROJECT-STATE.md', 'playbook §M. Figma',
   'build/skills/02-SOURCE-CHECK.md (design reference = link + route)']),
 ('tr', 'TestRail / TMS (results, runs, case editing, prefixes)',
  ['testrail', 'tms', 'test run', 'run ', 'results', 'result ', 'case ', 'cases', 'prefix', 'fr-view', 'expected', 'precondition', 'steps',
   'retest', 'automated', 'custom_', 'add_case', 'update_case', 'section', 'titles'],
  ['playbook §J. TestRail API', 'playbook "§W — WRITING A PASS\'S RESULTS INTO A TESTRAIL RUN"', 'build/skills/09-TEST-EXECUTION.md',
   'build/testing-tools/push_results_to_run.py', 'Rules 113, 122, 123, 130, 132, 133, 135, 148, 158']),
 ('jira', 'Jira and tickets (filing rules, comment format, statuses)',
  ['jira', 'ticket', 'defect', 'story defect', 'filing', 'sv-1', 'story defect', 'qa complete', 'qacomplete', 'obsolete', 'genuine', 'rule140', 'rule-140', 'rule-154',
   'rule-155', 'comment'],
  ['build/skills/06-DEFECT-PREP.md', 'playbook "Filing a defect ticket — the organisation\'s required format"', 'playbook "§Z — jira.sh OUTPUT CARRIES A STATUS SUFFIX"',
   'build/ATLASSIAN-JIRA-ACCESS-METHOD.md', 'Rules 62, 112, 113, 120, 140, 143, 152, 154, 155, 162']),
 ('pw', 'Playwright / automation harness and queues',
  ['playwright', 'harness', 'queue', 'run_queue', 'probe', 'spec.ts', 'e2e', 'bridge', 'headless', 'selector', 'script', 'tool', 'runner',
   'unattended', 'long-run', 'restart', 'deadlock', 'offline', 'node ', 'mjs', 'python'],
  ['playbook §I. UI automation (Quasar)', 'playbook HEADLESS-AUTOMATION TECHNIQUES', 'playbook §L. Git practice with parallel workers',
   'build/testing-tools/probe_lib.mjs, probe_guard.mjs, run_queue.sh', 'Rules 104, 105, 115']),
 ('comm', 'Slack / Gmail / communication rules',
  ['slack', 'gmail', 'email', 'message', 'plain_check', 'layman', 'question', 'reply', 'handoff', 'words used below', 'plain words'],
  ['Rules 98, 99, 103, 134, 141, 151, 161', 'build/testing-tools/plain_check.py', 'build/skills/07-PO-QUESTIONS.md']),
 ('meth', 'QA lead rulings and working rules (methodology mistakes not to repeat)',
  ['rule', 'ruling', 'qa lead', 'qa-lead', 'methodology', 'mistake', 'never', 'always', 'source', 'prd', 'verify', 'instrument',
   'positive-control', 'evidence', 'judging', 'scope', 'authoris', 'authoriz'],
  ['CLAUDE.md (the rule index) and build/rules/RULES-*.md (recall.py --rule N)', 'build/skills/00-COMMON-CORE.md', 'build/OUTSTANDING-ITEMS-REGISTER.md']),
]
GENERAL = {'sites', 'tr', 'jira', 'pw', 'comm', 'meth'}   # words used everywhere: title/tag hits only, at 3/4 weight, so a feature area wins when it applies
METHOD_TAGS = {'methodology', 'mistake-corrected', 'rule', 'ruling', 'qa-lead'}

# ---- curation tables (edit these, never the generated files) --------------------------------------------------------------------------
AREA_OF = {          # 'L0nnn' or 'L0nnn@<date>' (for the few reused numbers) -> area key
    'L0006': 'roles', 'L0008': 'roles', 'L0016': 'roles', 'L0030': 'roles',
    'L0032': 'pw', 'L0033': 'pw', 'L0023': 'pw',
    'L0645': 'pw', 'L0698': 'pw', 'L0639': 'pw',
    'L0675': 'pdf', 'L0691': 'pdf',
    'L0074': 'tr', 'L0066': 'jira',
}
FACT_OF = {         # 'L0nnn' -> replacement bullet text, where the title does not state the fact (also the text of a MERGE group)
    'L0056': 'One QA branch can hold more than one organisation, and the dev (quick-)login reaches only one of them — find the other org\'s login before calling its data missing',
    'L0064': 'Staging cookie: about a 24-hour window; the DEV MODE quick-login panel works only while that cookie is live and does not reopen an expired one',
    'L0839': 'Rule 155: a ticket that passes QA moves Ready for QA → TESTING QA → QA Complete, an empty QA Assignee is set to the signed-in QA lead, and the label QAcomplete is added (existing labels kept); read it back',
}
MERGE = [            # entries that say the same thing: one bullet citing all (text = FACT_OF of the LAST id, else its own fact)
    ['L0055', 'L0056'], ['L0062', 'L0064'], ['L0837', 'L0839'],
]
NO_LASTING = {       # 'L0nnn' -> five-word reason (the final section of the index)
    'L0841': 'one-off status page refresh, no rule',
    'L0323': 'tool glitch fixed, nothing to apply',
}
SUPERSEDES = {       # 'L0new' -> ['L0old', ...] in addition to what the entries themselves say ("supersedes/corrects L0xyz")
    'L0646': ['L0644'],
}
SUPERSEDED_WHOLE = { # an old entry whose MAIN claim was overturned: it is dropped as a bullet and cited inside the new one.
    'L0133', 'L0479', 'L0644',   # every other superseded entry was overturned only in part: its bullet stays, marked "partly superseded by …"
}

# ---- parsing -------------------------------------------------------------------------------------------------------------------------
HDR = re.compile(r'^(#{2,4})\s+(L\d{3,4})\b(.*)$')

def entries():
    out = []
    for f in LOGS:
        cur = None
        for i, l in enumerate(open(os.path.join(ROOT, f), encoding='utf-8').read().split('\n'), 1):
            m = HDR.match(l)
            if m:
                cur = {'id': m.group(2), 'file': f, 'line': i, 'head': m.group(3), 'body': []}; out.append(cur); continue
            if cur is not None:
                if re.match(r'^#{1,2} ', l): cur = None; continue
                cur['body'].append(l)
    for e in out:
        e['body'] = '\n'.join(e['body'])
        e['tags'] = set(re.findall(r'#([a-z][a-z0-9\-]+)', e['head'] + ' ' + e['body']))
        m = re.search(r'20\d\d-\d\d-\d\d', e['head']) or re.search(r'20\d\d-\d\d-\d\d', e['body'][:400])
        e['date'] = m.group(0) if m else ''
        e['key'] = e['id'] + '@' + e['date']
    return out

def clean(s):
    s = re.sub(r'\*\*|`|(?<!\w)\*|\*(?!\w)|_{2,}', '', s)
    return re.sub(r'\s+', ' ', s).strip()

def sentence(b, n=230):
    b = clean(re.sub(r'^\s*[-#>]+\s*', '', b.strip()))
    b = re.sub(r'^20\d\d-\d\d-\d\d\s*·\s*', '', b)
    m = re.match(r'(.{20,%d}?[.!?])(\s|$)' % n, b)
    return m.group(1) if m else (b[:n].rsplit(' ', 1)[0] + ' …' if len(b) > n else b)

LESSON = re.compile(r'\*\*(?:Reusable rule|The rule now|The rule|Rule|What to do|Fix):\*\*\s*(.+)')
NARRATIVE = re.compile(r'^(I |I\'|He |My |What happened|Two |Three |Four |Five |Six |Wave |Run \d|Fourth|A sweep|The five)', re.I)

IMP = re.compile(r"\b(must|never|always|only|instead|first|before|don't|do not|use|run|check|read|is not|are not|not the|means|trap|rule)\b|⇒|→|=", re.I)

def lesson(e):
    """The body sentence that most reads like an instruction (imperative words, early, no long ids or links, not a story)."""
    body = re.sub(r'#[a-z][\w\-]+', '', e['body'])
    sents = []
    for para in re.split(r'\n(?=- |\* |\d+\. )|\n\n', body):
        p = clean(re.sub(r'^\s*[-*]\s*|^\s*\d+\.\s*', '', para))
        for x in re.split(r'(?<=[.!?])\s+(?=[A-Z"])', p):
            x = re.sub(r'\s*→\s*(?:L\d{4}|Rule)[^.]*$', '', x).strip()
            if 40 <= len(x) <= 240 and not re.match(r'(On \d|What happened|Why it|Evidence|Graduated|Source|Files?:|Scripts?:|I |We |He )', x): sents.append(x)
    best, bs = None, 1.5
    for i, x in enumerate(sents):
        sc = len(IMP.findall(x)) * 2 - i * 0.3 - (3 if re.search(r'\b\d{6,}\b|https?://|_blob', x) else 0)
        if sc > bs: bs, best = sc, x
    return best

def fact(e):
    f = base_fact(e)
    if e['id'] in FACT_OF: return f
    l = lesson(e)
    if l and len(words(l) - words(f)) >= 3:
        l = re.sub(r'^(Reusable rule|The rule now|The rule|Rule|Fix|What to do|Trap):\s*', '', l)
        f = f.rstrip('.') + ' · ' + l
    if len(f) > 420: f = f[:417].rsplit(' ', 1)[0] + ' …'
    return f

def base_fact(e):
    if e['id'] in FACT_OF: return FACT_OF[e['id']]
    h = re.sub(r'^[\s—·:\-]+', '', e['head'].strip())
    parts = [p for p in re.split(r'\s+[—·]\s+', h) if p and not re.fullmatch(r'\(?\d{4}-\d{2}-\d{2}\)?', p.strip())
             and not re.fullmatch(r'(#[\w\-]+\s*)+', p.strip())]
    title = re.sub(r'\s*\(20\d\d-\d\d-\d\d\)\s*$', '', clean(' — '.join(parts)))
    m = LESSON.search(e['body'])
    if m and (len(title) < 25 or title.lower().startswith('what happened')): return sentence(m.group(1), 260)
    if len(title) < 25: title = (title + ': ' if title else '') + sentence(e['body'])
    if len(title) > 300: title = title[:297].rsplit(' ', 1)[0] + ' …'
    return title

def score(e):
    tags, title, bh = e['tags'], e['head'].lower(), e['body'][:600].lower()
    sc = {}
    for key, _, kws, _ in AREAS:
        s = 0
        for k in kws:
            kk = k.strip()
            if kk in tags or kk.replace(' ', '-') in tags: s += 3
            if k in title: s += 2
            elif k in bh and key not in GENERAL: s += 1
        sc[key] = s * (0.75 if key in GENERAL else 1)
    return sc

def area(e):
    if e['key'] in AREA_OF: return AREA_OF[e['key']]
    if e['id'] in AREA_OF: return AREA_OF[e['id']]
    sc = score(e); best = max(sc, key=lambda k: sc[k])
    return best if sc[best] > 0 else 'meth'

STOPW = set('a an the and or of to in on for with from by is are be was it this that as at into not no do does how what when where which who '
            'we i my me our you your can its one two'.split())
def words(s): return {w for w in re.findall(r'[a-z0-9]+', s.lower()) if len(w) > 2 and w not in STOPW}

def build():
    E = entries()
    by_id = collections.defaultdict(list)
    for e in E: by_id[e['id']].append(e)
    # supersession: the entry's own words, plus the table
    sup_by = {}   # old id -> new id
    for e in E:
        text = e['head'] + '\n' + e['body']
        for old in re.findall(r'(?:supersed(?:es|ing)|corrects|withdraws|replaces)\s+(L\d{4})\b', text, re.I):
            if old != e['id'] and old in by_id: sup_by.setdefault(old, e['id'])
        for new in re.findall(r'superseded\s+by\s+(L\d{4})\b', text, re.I):
            if new != e['id'] and new in by_id: sup_by.setdefault(e['id'], new)
    for new, olds in SUPERSEDES.items():
        for old in olds: sup_by[old] = new
    # an entry superseded by a later one disappears as its own bullet; (follow chains, never a cycle)
    def final(i, seen=()):
        j = sup_by.get(i)
        return i if j is None or j in seen else final(j, seen + (i,))
    merged_into = {i: grp[-1] for grp in MERGE for i in grp}
    heads = {}    # merge-group head id -> bullet
    groups = collections.defaultdict(list)   # area -> list of bullets
    for e in E:
        if e['id'] in NO_LASTING: continue
        if e['id'] in SUPERSEDED_WHOLE and e['id'] in sup_by: continue   # cited inside the bullet that overturned it
        f = fact(e)
        b = {'ids': [e['id']], 'dates': [e['date']], 'fact': f, 'w': words(base_fact(e)),
             'sup': sorted(o for o in SUPERSEDED_WHOLE if o in sup_by and final(o) == e['id']),
             'part': sorted(o for o, n in sup_by.items() if n == e['id'] and o not in SUPERSEDED_WHOLE),
             'by': sup_by.get(e['id']) if e['id'] not in SUPERSEDED_WHOLE else None,
             'method': bool(e['tags'] & METHOD_TAGS) or bool(re.search(r'\bQA lead\b|\bRule \d+', e['head']))}
        head = merged_into.get(e['id'])
        a = area(e) if head is None else area(next(x for x in E if x['id'] == head))
        if head is not None and head in heads:
            o = heads[head]
            o['ids'] += b['ids']; o['dates'] += b['dates']; o['sup'] += b['sup']; o['part'] += b['part']; o['method'] |= b['method']
            if e['id'] == head: o['fact'] = f
            continue
        if head is not None:
            heads[head] = b
            if head in FACT_OF: b['fact'] = FACT_OF[head]
            groups[a].append(b); continue
        for o in groups[a]:   # automatic: near-identical titles in one area
            if len(o['w'] & b['w']) / max(1, len(o['w'] | b['w'])) >= 0.6:
                if b['dates'][0] >= max(o['dates']): o['fact'] = b['fact']
                o['ids'] += b['ids']; o['dates'] += b['dates']; o['sup'] += b['sup']; o['part'] += b['part']; o['method'] |= b['method']
                break
        else:
            groups[a].append(b)
    return E, groups, sup_by

def ref(b):
    ids = sorted(set(b['ids']), key=lambda x: int(x[1:]))
    d = max(b['dates']) if any(b['dates']) else ''
    s = ', '.join(ids) + (f' · {d}' if d else '')
    if b['sup']: s += '; supersedes ' + ', '.join(sorted(set(b['sup']), key=lambda x: int(x[1:])))
    if b['part']: s += '; supersedes part of ' + ', '.join(sorted(set(b['part']), key=lambda x: int(x[1:])))
    if b.get('by'): s += f"; partly superseded by {b['by']} — read that first"
    return f'({s})'

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:40]

def render():
    E, groups, sup_by = build()
    files = {}
    rows = []
    for n, (key, title, _, see) in enumerate(AREAS, 1):
        bl = sorted(groups.get(key, []), key=lambda b: (max(b['dates']), max(int(i[1:]) for i in b['ids'])), reverse=True)
        name = f'{n:02d}-{slug(title.split(" (")[0])}.md'
        out = [f'# {title}', '',
               f'Part {n:02d} of the digest of every learning (index: `{OUT_INDEX}`). One bullet = one durable fact or route, newest first, ending with',
               'the L-entries it comes from (`recall.py "L0nnn"` or the log/part file finds the full entry) and the date of the newest one. Facts tied to one',
               'site or build say so; check `build/SITE-FACTS.md` before relying on a site fact. Generated by `build/testing-tools/build_digest.py` — fix the',
               'tables in that script, never this file.', '', '**See also:** ' + ' · '.join(see), '']
        if key == 'cust':
            out += [f'**Bill To (TMS run 62, L0767–L0882):** the full write-up is `{BILL_TO_LESSONS}` (written by the main session); the bullets below',
                    'only state each entry\'s fact so nothing is lost — read the write-up before any Bill To test.', '']
        out.append(f'## Facts ({len(bl)})'); out.append('')
        for b in bl: out.append(f'- {b["fact"]} {ref(b)}')
        if not bl: out.append('- (no L-entry lands here yet — use the See also pointers)')
        if key == 'meth':
            elsewhere = collections.defaultdict(list)
            for k2, g in groups.items():
                if k2 == 'meth': continue
                for b in g:
                    if b['method']: elsewhere[k2] += b['ids']
            out += ['', '## Rulings and method lessons filed under a feature area', '',
                    'These entries carry a QA-lead ruling or a method lesson but were filed with the feature they came from. Read them there:', '']
            names = {k: t.split(' (')[0] for k, t, _, _ in AREAS}
            for k2, _, _, _ in AREAS:
                if elsewhere.get(k2):
                    ids = sorted(set(elsewhere[k2]), key=lambda x: int(x[1:]))
                    out.append(f'- **{names[k2]}:** ' + ', '.join(ids))
        files[f'{OUT_DIR}/{name}'] = '\n'.join(out) + '\n'
        rows.append((title, name, len(bl), sum(len(set(b['ids'])) for b in bl)))
    total_ids = sorted({e['id'] for e in E}, key=lambda x: int(x[1:]))
    dup = sorted({e['id'] for e in E if sum(1 for x in E if x['id'] == e['id']) > 1}, key=lambda x: int(x[1:]))
    idx = ['# DIGEST BY AREA — every learning, by area (QA lead 16 Dec 2026: "no learning should go in waste")', '',
           '**Read the part for your area BEFORE any probe, test or "blocked" on ShopView** (Rule 127), then `recall.py "<words>"` for anything finer.',
           f'Every L-entry in `build/LEARNINGS-LOG.md` and `build/kb/LEARNINGS-LOG/` is cited in exactly one area part, or listed in the last section',
           'below with its reason — proved by `python3 build/testing-tools/check_digest_coverage.py` (exit 0). **Add a new L-entry ⇒ run',
           '`python3 build/testing-tools/build_digest.py` and the coverage check in the SAME pass.** To move an entry to another area, reword a bullet,',
           'record a supersession or a "no lasting fact", edit the tables at the top of `build_digest.py` — never these generated files.', '',
           f'Learnings: **{len(total_ids)} L-numbers** ({len(E)} entries; {len(dup)} numbers were used twice in September: {", ".join(dup)} — both entries',
           'are covered). Superseded entries are cited inside the bullet that replaced them ("supersedes L0xyz"). Near-duplicate entries in one area are one bullet citing all.', '',
           '| # | Area | Part | Bullets | L-entries |', '|---|---|---|---|---|']
    for n, (title, name, nb, ni) in enumerate(rows, 1):
        idx.append(f'| {n:02d} | {title} | `{OUT_DIR}/{name}` | {nb} | {ni} |')
    idx += ['', 'Other sources this digest points into: `build/APP-ACTIONS-PLAYBOOK.md` (how-to recipes), `build/SITE-FACTS.md` (per site),',
            '`build/*/PROJECT-STATE.md` (per suite), `build/KNOWLEDGE-MAP.md` (task → file), `' + BILL_TO_LESSONS + '` (Bill To).', '',
            '## Entries with no lasting fact', '',
            'Each is still in the log; it states no fact or rule a later test could use. Reason in five words or so.', '']
    for i in sorted(NO_LASTING, key=lambda x: int(x[1:])):
        idx.append(f'- {i} — {NO_LASTING[i]}')
    files[OUT_INDEX] = '\n'.join(idx) + '\n'
    return files

def main():
    if '--area' in sys.argv:
        want = sys.argv[sys.argv.index('--area') + 1]
        for e in entries():
            if e['id'] == want: print(e['key'], '->', area(e), '|', fact(e)); print('   scores:', {k: v for k, v in score(e).items() if v})
        return 0
    files = render()
    if '--check' in sys.argv:
        bad = [p for p, t in files.items() if not os.path.exists(os.path.join(ROOT, p)) or open(os.path.join(ROOT, p), encoding='utf-8').read() != t]
        print('digest up to date' if not bad else 'digest is STALE — run build_digest.py: ' + ', '.join(bad[:5]))
        return 1 if bad else 0
    os.makedirs(os.path.join(ROOT, OUT_DIR), exist_ok=True)
    keep = set(files)
    for old in glob.glob(os.path.join(ROOT, OUT_DIR, '*.md')):
        if os.path.relpath(old, ROOT) not in keep: os.remove(old)
    for p, t in files.items():
        open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
    for p in sorted(files): print(f'{len(files[p].encode())//1024:>4} KB  {p}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
