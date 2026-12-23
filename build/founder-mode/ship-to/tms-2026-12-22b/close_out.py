#!/usr/bin/env python3
"""After the 23 Dec 2026 write: put the real C-ids into the registers, matrix, path map, ledgers and handover. Reads write-state-2026-12-23.json."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(H); B = os.path.abspath(S + '/../..')
st = json.load(open(H + '/write-state-2026-12-23.json')); ID = dict(st['created']); ID['V35-12'] = 10007818
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
C = lambda k: 'C%d' % ID[k]
def sub(s): return re.sub(r'V3[56]-(?:US|ST)?\d+\b', lambda m: C(m[0]) if m[0] in ID else m[0], s)
# matrix
p = S + '/quickbooks-matrix/QUICKBOOKS-US-CANADA-MATRIX.md'; s = sub(rd(p))
s = re.sub(r'Keys V35-\.\.\. are drafts[^\n]*?write\. |Keys C\d+[^\n]*?write\. |Keys V35-[^\n]*?TMS write\. ', 'All in TMS since 23 Dec 2026. ', s); wr(p, s)
# PRD validation ledger
for f in ('PRD-VALIDATION-ANSWER-LEDGER.json', 'PRD-VALIDATION-ANSWER-LEDGER.md'):
    s = rd(S + '/' + f)
    s = s.replace('V35-1 (draft 22 Dec)', '%d' % ID['V35-1']).replace('"DRAFTED, waits for the TMS write"', '"CASED"').replace('V35-1 (draft 22 Dec, answers-34-39-2026-12-22/)', C('V35-1'))
    s = s.replace('DRAFTED, waits for the TMS write', 'CASED 23 Dec 2026'); wr(S + '/' + f, sub(s))
# path map
p = S + '/PATH-MAP.md'; s = rd(p); a = "| | Create Invoice right after a Ship To change | C10006550 (S5-E3, PRD v32) |"
assert a in s
s = s.replace(a, "| | Create Invoice right after a Ship To change (PRD v35: can't be used until the save ends) | C10006550 (Finance tab), C10007804 (part sale), C10007817 (top of the work order), C10007818 (lines bar), %s (\"⋮\" menu) |\n| | No internet: Create Invoice after a Ship To change | %s (held on question 40) |\n| | Continue in the over-discount warning while the change saves, fails or waits | %s, %s (developer or automated check) |" % (C('V35-13'), C('V35-11'), C('V35-9'), C('V35-10')))
s = s.rstrip() + "\n| \"Update All\" question on a saved address (S10-R9, S10-N5, PRD v36) | Documents the user can't edit; more than 10; more than 500 | %s |\n| Settings → Taxes, Delete (S9-E1, PRD v35) | \"In use\" block on Delete | C10007807, %s |\n| Reverse Invoice with a deleted Ship To tax (PRD review question 12) | Reverse Invoice window | %s |\n" % (', '.join(C('V36-%d' % i) for i in range(1, 6)), ', '.join(C(k) for k in ('V35-2', 'V35-3', 'V35-14')), C('V35-1')); wr(p, s)
# tech plan rows 76-80
settled = {'TP-76': ('35 (a): buttons and field can\'t be used until the save ends; PRD v35', 'C10006550, C10007804, C10007817, C10006552, C10006553, C10006557, C10006551 reworded; C10007818, %s new' % C('V35-13')),
           'TP-77': ('36 (a): both exact messages are in the PRD (v35). Where they show is question 40, open since 23 Dec 2026', '%s (held on 40), %s and %s (developer or automated check)' % (C('V35-11'), C('V35-9'), C('V35-10'))),
           'TP-78': ('37 (a): a saved Default Tax Settings is kept and only the hint shows; PRD v35', 'C10007815 reworded, hold lifted'),
           'TP-79': ('38 (a): the tax can be deleted straight away; build change', 'C10007807 reworded; %s, %s, %s new' % (C('V35-2'), C('V35-3'), C('V35-14'))),
           'TP-80': ('39 (a): compared with the customer\'s address as it is today; PRD v35', '%s new' % C('V35-15'))}
p = S + '/TECH-PLAN-SHEET-ROWS-LOCAL.json'; d = json.load(open(p)); n = 0
def walk(o):
    global n
    if isinstance(o, dict):
        if o.get('finding') in settled:
            q, c = settled[o['finding']]; o['how_settled'] = 'Answered by Chris Ward, 22 Dec 2026, question ' + q + '.'; o['what_we_changed_in_the_cases'] = c + ' (TMS, 23 Dec 2026).'; o['group'] = 'Settled by the PO (questions 35-39, 22 Dec 2026)'; n += 1
        [walk(v) for v in o.values()]
    elif isinstance(o, list): [walk(v) for v in o]
walk(d); assert n == 5, n; wr(p, json.dumps(d, indent=1, ensure_ascii=False))
# divergence register
p = S + '/DESIGN-DIVERGENCE-REGISTER.json'; d = json.load(open(p))
d['differences'] += [{'id': 'ST-V36-D1', 'kind': 'behaviour', 'prd_words': 'S10-R9 (v36): first 10 documents, then a blue "Show all"; documents the user can\'t edit first', 'design_words': 'The design is older and lists every document.', 'outcome': 'SETTLED', 'ruling': 'PRD v36, Chris Ward, 22 Dec 2026 15:43 UTC', 'prd_case': ', '.join(C('V36-%d' % i) for i in (1, 2, 3))},
    {'id': 'ST-V35-D1', 'kind': 'words', 'prd_words': 'Release-day list still says "the close X, "Cancel" or Escape"', 'design_words': 'No Cancel button in New Customer, Edit Customer, New Work Order', 'outcome': 'SETTLED', 'ruling': 'PRD S1-R11 names only the close X and Escape; the release-day line is a leftover, reported to the QA lead 23 Dec 2026', 'prd_case': 'C10005540, C10005542, C10005544'}]
wr(p, json.dumps(d, indent=1, ensure_ascii=False))
# ticket ledger
p = S + '/TICKET-LEDGER.json'; d = json.load(open(p)); d['swept'] = '2026-12-23'; d['prd_version_handled'] = 36
d['query'] += '; 23 Dec: every ticket of the query updated since 22 Dec read; status moves only, plus the developer\'s QA handoff on SV-14691 (20-minute walkthrough video, read in full from its subtitles: nothing new to test)'
for t in d['tickets']:
    if re.match(r'SV-136(2[7-9]|3\d|4[01])$', t['ticket']): t['updated'] = '2026-12-22T08:06-0500'; t['status'] = 'Code Review'
    if t['ticket'] == 'SV-14691': t['updated'] = '2026-12-22T08:52-0500'
    if t['ticket'] == 'SV-13430': t['updated'] = '2026-12-22T08:22-0500'
wr(p, json.dumps(d, indent=1, ensure_ascii=False))
# open PO questions
p = B + '/PO-QUESTIONS-OPEN.md'; out = []
for l in rd(p).split('\n'):
    if l.startswith('| Ship To (FM)'):
        l = '| Ship To (FM) (epic SV-13430; PRD Confluence 1044676610 v36) | claude.ai question page [https://claude.ai/artifact/6pyrhr97CW7oxBjhifnAiR](https://claude.ai/artifact/6pyrhr97CW7oxBjhifnAiR) (for Chris Ward) | **40-43** (added 23 Dec 2026): 40 Invoice-not-created messages, 41 refunded credit in QuickBooks, 42 the 500 limit in Edit Customer, 43 tax where the shop collects none. 1-39 answered | %s (question 40); 41, 42, 43 hold nothing | 23 Dec 2026 |' % C('V35-11')
    out.append(l)
wr(p, '\n'.join(out))
# handover + playbook
p = B + '/handoffs/SHIP-TO-FOR-BUILD-VERIFICATION-2026-12-22.md'; s = rd(p)
s = re.sub(r'\*\*Status: DRAFT\..*?\n', '**Status: READY, 23 Dec 2026.** The tests are in TMS and match PRD version 36.\n', s, count=1).replace(' (the change list of 22 Dec 2026 must be in TMS first).\n', '')
s = s.replace('so those five cases can only pass after a new build.', 'so those five cases (%s) can only pass after a new build.' % ', '.join(C('V36-%d' % i) for i in range(1, 6)))
wr(p, sub(s))
p = B + '/APP-ACTIONS-PLAYBOOK.md'; s = rd(p)
s = s.replace('US location being connected to "QA 1 US" (9341457601040853): see', '"ZZAUTOTEST Ship To US" (San Francisco) → "QA 1 US" (9341457601040853), connected and proven 22 Dec 2026: see'); wr(p, s)
print(json.dumps(ID, indent=0)); print(len(st['updated']), 'updated', st.get('retired'), 'retired')
