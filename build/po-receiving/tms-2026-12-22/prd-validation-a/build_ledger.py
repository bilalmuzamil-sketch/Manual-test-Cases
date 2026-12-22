"""Rule 156 answer ledger for PO and Receiving: PRD-VALIDATION-ANSWER-LEDGER.json and .md.
Inputs: the answers collection of https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn saved by ArtifactData (argv[1], one JSON per answer) and the
saved page HTML (argv[2]) for the question titles (array Q, read as data). Cases from drafts/ALL-DRAFTS-2026-12-21.json."""
import json, datetime, re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(H + '/../..')
ANS, HTML = sys.argv[1], sys.argv[2]
s = open(HTML, encoding='utf-8').read()
qsrc = s[s.index('const Q=['):s.index('const F=[')]
titles = re.findall(r'\{p:"[^"]*",t:"((?:[^"\\]|\\.)*)"', qsrc)
assert len(titles) >= 12
A = {c['key']: c for c in json.load(open(S + '/drafts/ALL-DRAFTS-2026-12-21.json'))}
TMS = json.load(open(S + '/tms-2026-12-21/write-result-2026-12-21.json'))['cases']
def C(k, st):
    c = A[k]; tid = c['tms_id'] or TMS.get(k)
    return {'key': k, 'tms_id': tid, 'c_id': ('C%d' % tid) if tid else None,
            'action': c['action'] if st != 'covered' else 'none', 'status': st, 'held': c['held'], 'title': c['title']}
M = {
 1: ('PRD as written', "no behaviour change; Tasks follows the work order's own part status",
     [('PR-S1-10', 'covered'), ('PR-S1-11', 'covered'), ('PR-S1-70', 'covered'), ('PR-S1-76', 'covered'), ('PR-S1-140', 'covered'), ('PR-INV-095', 'covered')],
     'The prerequisite tickets shipping first is an engineering order, not testable behaviour; recorded here only.'),
 2: ('changes (clarifies S2-R18, S5-R5, S5-R6)', 'the rest of a smaller order or of a still-needed Cancel is its own part on Auth To Order and counts as not received',
     [('PR-S1-25', 'covered'), ('PR-S1-89', 'covered'), ('PR-S5-11', 'rewritten'), ('PR-S1-145', 'new-case'), ('PR-S5-12', 'covered'), ('PR-S5-13', 'covered')], ''),
 3: ('changes (S15-R31 replaced)', 'a release-day PO is deleted like any PO: job parts go to the S1-R29 tab, inventory lines leave the PO',
     [('PR-S15-S11', 'rewritten'), ('PR-S15-S12', 'rewritten'), ('PR-S15-S13', 'rewritten'), ('PR-S5-42', 'rewritten'), ('PR-S5-36', 'covered'), ('PR-S15-S14', 'covered')], ''),
 4: ('changes (clarifies S5-R7 with S7-R18; deleting a work order keeps no block)', "only the deleted job's parts come off; the PO stays while it holds another job's moved part; History records it",
     [('PR-S5-65', 'new-case'), ('PR-S5-66', 'new-case'), ('PR-S5-28', 'covered'), ('PR-INV-017', 'covered')],
     'Both new cases are held on question 35 (how a line is moved), like PR-S7-09.'),
 5: ('keeps today', 'a line that has a core keeps its Core charge field on Edit Vendor Invoice, with the cost rules; adding a core stays out of scope',
     [('PR-INV-058', 'rewritten'), ('PR-INV-058-2', 'new-case'), ('PR-S13-136', 'rewritten')], 'Rule 156 worked example.'),
 6: ('keeps today', 'a PO closed as Fulfilled stays closed, off the Receive tab and never Overdue; an Awaiting job part on one shows on Receive',
     [('PR-S15-S19', 'new-case'), ('PR-S15-S20', 'new-case'), ('PR-INV-004-3', 'covered'), ('PR-INV-070', 'covered')],
     'Both new cases need records made on staging before deployment (PR-S15-S20 also a screenshot of the part as "Awaiting").'),
 7: ('changes (S13-R64 extended)', 'the same QuickBooks check and message run before Add to Vendor Invoice and Continue Receiving',
     [('PR-S13-137', 'new-case'), ('PR-S13-138', 'new-case'), ('PR-S13-113', 'covered'), ('PR-S13-114', 'covered'), ('PR-S13-115', 'covered')], ''),
 8: ('PRD as written', 'Delete PO, Delete Vendor Invoice and removing PO lines need Vendor and order management › Delete, checked on the server too',
     [('PR-S16-03', 'covered'), ('PR-S16-04', 'covered'), ('PR-S16-05', 'covered'), ('PR-S16-06', 'covered'), ('PR-S16-07', 'covered'), ('PR-S16-08', 'covered'),
      ('PR-S16-30', 'covered'), ('PR-INV-077', 'covered'), ('PR-S16-38', 'new-case'), ('PR-S16-39', 'new-case')], ''),
 9: ('keeps today for US QuickBooks companies; changes elsewhere (S17-R2)', 'outside the US ShopView sends its own tax on bills; US bills get no tax',
     [('PR-S17-01', 'rewritten'), ('PR-INV-097', 'new-case')], 'PR-INV-097 needs a US QuickBooks test company.'),
 10: ('keeps today (total = amount owed), plus new fields', 'the Open API total is the amount owed; freight and each vendor charge are returned too',
      [('PR-S19-12', 'new-case')], 'API case, AUTOMATION HOLD like the other Story 19 cases.'),
 11: ('keeps today', "the bar's Order (n), the Complete wizard's receive step and completion with Require Receiving off still order parts; each counts as an order (clock, assignee)",
      [('PR-INV-098', 'new-case'), ('PR-INV-099', 'new-case'), ('PR-INV-100', 'new-case'), ('PR-INV-101', 'new-case'), ('PR-S1-125', 'covered')], ''),
 12: ('PRD as written (choice B)', 'with Require Ordering Parts off, parts left at Auth To Order are on the Receive tab, with the clock from release day',
      [('PR-S15-S21', 'new-case'), ('PR-S15-S22', 'new-case'), ('PR-S1-06', 'covered'), ('PR-S15-S06', 'covered')], 'Both new cases need records made on staging before deployment.'),
}
rows = []
for n in sorted(M):
    a = json.load(open(os.path.join(ANS, 'q%d.json' % n)))
    kind, dec, cases, note = M[n]
    st = sorted({x for _, x in cases if x != 'covered'})
    rows.append({'question': n, 'title': titles[n - 1].replace('\\"', '"'), 'choice': a['choice'], 'note_verbatim': a['note'],
                 'answered': datetime.datetime.fromtimestamp(a['at'] / 1000, datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),
                 'keeps_today_or_changes': kind, 'decision_in_plain_words': dec, 'cases': [C(k, x) for k, x in cases], 'notes': note,
                 'status': '+'.join(st) if st else 'covered'})
answered = sorted(int(f[1:-5]) for f in os.listdir(ANS) if re.fullmatch(r'q\d+\.json', f))
assert answered == sorted(M), answered
L = {'page': 'https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn', 'made_by': 'PRD Review session (PRD v146 review for Ammar Mughamis); read for facts only (Rule 118)',
     'read': '2026-12-22: answers read at the start and the end of the pass, identical. 12 answered (q1-q12) of %d decisions in the first list; the wording fixes and the second list have no answers yet.' % len(titles),
     'rule': 'Rule 156', 'feature_squad': 'PO and Receiving', 'answers': rows,
     'unanswered': 'Page questions 13 onward and the second list: no answer yet; each gets a ledger row and a case when answered (Rule 156).'}
json.dump(L, open(S + '/PRD-VALIDATION-ANSWER-LEDGER.json', 'w'), indent=1, ensure_ascii=False)
o = ['# PO and Receiving — PRD Validation answer ledger (Rule 156)', '',
     'Page: [PRD Validation, PRD v146 review for Ammar Mughamis](https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn), made by the PRD Review session (facts only, Rule 118).',
     'Answers read 22 Dec 2026 at the start and the end of the pass (identical): **12 answered** (questions 1–12, saved 21 Dec 2026) of %d decisions in the first list; the wording fixes and the second list have no answers yet. Each later answer gets a row and a case.' % len(titles),
     'Every answered question has at least one case. "covered" = an existing case already tests the answer; "rewritten" = a case contradicted the answer and was rewritten top to bottom (Rule 134); "new-case" = drafted 22 Dec 2026. Drafts only: no TMS write yet (`tms-2026-12-22/NEXT-WRITE-LIST.json`).', '']
for r in rows:
    o += ['## Question %d — %s' % (r['question'], r['title']), '',
          '- **Choice:** %s · **answered:** %s · **keeps today or changes:** %s' % (r['choice'], r['answered'], r['keeps_today_or_changes']),
          '- **Ammar\'s note (verbatim):** "%s"' % r['note_verbatim'], '- **Decision in plain words:** %s' % r['decision_in_plain_words'], '- **Status:** %s' % r['status']]
    if r['notes']: o.append('- **Note:** ' + r['notes'])
    o += ['', '| Case | C-id | Status | Held | Title |', '|---|---|---|---|---|']
    for c in r['cases']:
        link = ('[%s](https://shopview.testrail.io/index.php?/cases/view/%d)' % (c['c_id'], c['tms_id'])) if c['tms_id'] else 'new (no id yet)'
        o.append('| %s | %s | %s | %s | %s |' % (c['key'], link, c['status'], 'yes' if c['held'] else '', c['title'].replace('|', '/')))
    o.append('')
o += ['## Needs staging set-up before the feature reaches staging (Rules 149, 151)', '',
      '- New: PR-S15-S19 and PR-S15-S20 (PO closed short with "Receive as order fulfilled"; PR-S15-S20 also a screenshot of the part as "Awaiting"), PR-S15-S21 and PR-S15-S22 (part left at Auth To Order, then Require Ordering Parts turned off).',
      '- Rewritten: PR-S15-S11, PR-S15-S12, PR-S15-S13, PR-S5-42 (POs open on the deployment day; records as before).',
      '- None of these is a screenshot comparison, so no "before" pictures are needed beyond PR-S15-S20\'s screenshot.', '']
open(S + '/PRD-VALIDATION-ANSWER-LEDGER.md', 'w').write('\n'.join(o))
print(len(rows), 'answers,', sum(len(r['cases']) for r in rows), 'case rows')
