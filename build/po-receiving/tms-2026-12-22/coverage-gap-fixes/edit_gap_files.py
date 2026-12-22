"""22 Dec 2026, coverage audit (Rule 155): the non-case fixes. Local files only.
- questions 114 and 115 put back (seed + PO-QUESTIONS-ALL), not written to the live page;
- old Q18 quote corrected in QUESTION-FILTER-2026-12-21.json;
- text inventory rows reclassified (old Q23, Q59, Q141);
- divergence register row D-29 closed."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import add_question
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(H + '/../..')
PUT = 'Put back 22 Dec 2026 (coverage audit, Rule 155).'

add_question(114, 'Story 1 — Tasks', 'When Tasks fails to refresh, how are the parts already on screen shown as not refreshed?',
  'When a Tasks refresh fails, is the sentence "The parts below were not refreshed." in the error box enough, or must the parts themselves also be marked?',
  [{'k': 'a', 't': 'The sentence in the box is enough: the red box "Parts could not be loaded." says "The parts below were not refreshed." with Try Again, and the rows look as before.', 'rec': True,
    'why': 'The design already says it in one clear line right above the list, and S1-R8 asks only that the data is "identified as not refreshed". Marking every row adds work for no extra meaning.'},
   {'k': 'b', 't': 'The parts themselves are marked too (for example greyed out or with a label). Please say how, so the test can check it.', 'rec': False}],
  'The PRD says: S1-R8: "“Parts could not be loaded.” shows with a Try Again button. Keep the active location and filters; Try Again reloads the parts. Leave existing visible data identified as not refreshed." S1-R12: "A failed refresh retains the last known permitted data under the S1-R8 message, with Try Again, rather than replacing it with an empty or completed result." The design shows (master prototype, Tasks): a red box titled "Parts could not be loaded." whose text reads "The parts below were not refreshed." with a "Try Again" button; the parts under it look the same as before. The PRD doesn\'t say whether that sentence is how the data is "identified as not refreshed". Why it matters: a tester checks the parts under the box after a failed refresh and needs to know what to expect. Until you answer, the design test for this box is on hold; the story test (the box, Try Again, the parts staying) is not held.',
  'PRD v146 S1-R8, S1-R12; design master (Tasks, failed refresh)', ['PR-D-96'], PUT)

add_question(115, 'Story 1 — Tasks', 'What does a Tasks tab with no parts at all say?',
  'When a Tasks tab has no parts at all (not because of a search), what does it show?',
  [{'k': 'a', 't': 'A short line in the table. Please give the words for each tab (for example "No parts to order." on Auth To Order and "No parts to receive." on Receive).', 'rec': True,
    'why': 'S1-R12 asks that a genuinely empty list is told apart from one still loading; an empty table with no words can look like a page that hasn\'t finished loading.'},
   {'k': 'b', 't': 'Nothing: the table shows its headings and no rows, as the design draws it.', 'rec': False}],
  'The PRD says: S1-R12: "For each Parts working list, distinguish initial loading, a genuinely empty result and a refresh failure." The design shows words only for a search with no match: "No parts match your search." with "Clear Search". For a tab that is empty without a search, the design shows the table with no rows and no words. Why it matters: one test opens each Tasks tab at a location with no parts and checks what shows; today it can only check that no parts are listed and no error shows. When you answer, that test gets the words.',
  'PRD v146 S1-R12; design master (Tasks)', [], PUT)

# ---- old Q18 quote
f = S + '/QUESTION-FILTER-2026-12-21.json'; q = json.load(open(f))
r = [x for x in q['results'] if x['old_n'] == 18][0]
assert r['quote'].startswith('Design: "asgChipText" uses "asgFilter[0]"')
r['quote'] = ("Design (Main.dc.html 2884): \"asgChipText: S.asgFilter.length ? 'Assignee: ' + ((x) => (x.length > 18 ? x.slice(0, 18) + '...' : x))"
              "(S.asgFilter.map((v) => (v === 'none' ? 'Unassigned' : v))[0]) + (S.asgFilter.length > 1 ? ', +' + (S.asgFilter.length - 1) : '') : 'Assignee'\""
              " and the tick adds to the end (Main.dc.html 2883): \"setState({ asgFilter: cur.indexOf(o.value) >= 0 ? cur.filter((v) => v !== o.value) : cur.concat([o.value]) })\"")
r['quote_corrected'] = '22 Dec 2026 (coverage audit, Rule 155): the earlier quote "asgFilter[0]" was not verbatim; same meaning (the first ticked name shows first).'
json.dump(q, open(f, 'w'), indent=1, ensure_ascii=False)

# ---- text inventory
f = S + '/design-2026-12-21/TEXT-INVENTORY-CLASSIFIED.json'; t = json.load(open(f)); R = {x['i']: x for x in t['rows']}
NOTE = ' (reclassified 22 Dec 2026, coverage audit, Rule 155)'
UNREACH_BAR = 'never shown in the master: the bulk bar renders only while at least one part is ticked (hasSelection), and the BulkActionsBar tip shows only on a disabled button'
CH = {
 437: ('CASE-NEEDED', 'PR-D-95: the message after Add Part to a work order on Tasks'),
 2242: ('SPEC-CONFLICT', 'D-29: question 114 (is this sentence how S1-R8 "identified as not refreshed" is met?); design case PR-D-96 held on it'),
 2253: ('CASE-NEEDED', 'PR-D-88 (Tasks Add Part Destination search with no match)'),
 1788: ('COVERED', 'PR-S6-75 step 19 (History of the new work-order PO made by Quick Receive)'),
 1792: ('COVERED', 'PR-S6-75 step 15 (History of the new inventory PO made by Quick Receive)'),
 2404: ('COVERED', 'PR-S6-75 step 17 ("Added to PO by Quick Receive: [work order] ([user])"; no board draws the assembled sentence)'),
 2410: ('OUT-OF-SCOPE', '"Tick parts first." ' + UNREACH_BAR + ' (Main.dc.html 1934-1935; ds/shopview/components/index.d.ts: "tip says why a disabled one can\'t run")'),
 2418: ('COVERED', 'PR-S6-40 step 3 (bin choice row "Receive into bin", S6-R4)'),
 2473: ('OUT-OF-SCOPE', 'retired follow-up panel: uoActive/authLabel are computed but no template element renders them (Main.dc.html 2237, 3119-3121); Unowned Vendor Follow-up (S7-R15) is not in PRD v146'),
 2474: ('OUT-OF-SCOPE', 'retired follow-up panel: never rendered (Main.dc.html 2238); not in PRD v146'),
 2818: ('OUT-OF-SCOPE', 'retired follow-up panel: uoEmptyLabel is never rendered (Main.dc.html 3121); not in PRD v146'),
 2527: ('CASE-NEEDED', 'PR-D-94 (Look up a part at another location, unknown number)'),
 2540: ('CASE-NEEDED', 'PR-D-93 (Record Carrier Invoice, Carrier search with no match)'),
 2568: ('CASE-NEEDED', 'PR-D-90 (approve a line with no parts, Require Ordering Parts off)'),
 2569: ('CASE-NEEDED', 'PR-D-89 (approve a line with no parts, Require Ordering Parts on)'),
 2629: ('CASE-NEEDED', 'PR-D-92 (carrier invoice page, Delivery items empty)'),
 2700: ('OUT-OF-SCOPE', '"Tick Auth To Order parts." ' + UNREACH_BAR + '; on the Auth To Order tab every ticked part is an Auth To Order part (Main.dc.html 1790-1793, 2901-2902)'),
 2808: ('OUT-OF-SCOPE', 'never shown in the master: poMenuReceive is defined but no template element calls it (Main.dc.html 3106); Receive Selected is disabled with "Nothing to receive on the ticked POs." instead (S15-R26)'),
 2817: ('OUT-OF-SCOPE', 'never shown in the master: billsHint is computed but no template element renders it (Main.dc.html 3118)'),
 2919: ('CASE-NEEDED', 'PR-D-91 (bulk receive page opened for a PO received meanwhile in a second tab)'),
}
for i, (cl, why) in CH.items():
    x = R[i]; x['was'] = {'class': x['class'], 'why': x.get('why', '')}; x['class'] = cl; x['why'] = why + NOTE
cnt = {}
for x in t['rows']: cnt[x['class']] = cnt.get(x['class'], 0) + 1
t['counts'] = cnt
if 'COVERED' not in t['classes']: t['classes'] += ' / COVERED (an existing case checks the text; case key)'
t['reclassified_2026_12_22'] = sorted(CH)
json.dump(t, open(f, 'w'), indent=1, ensure_ascii=False)
open(S + '/design-2026-12-21/TEXT-INVENTORY-CLASSIFIED-SUMMARY.md', 'a').write(
 '\n\n## Reclassified 22 Dec 2026 (coverage audit, Rule 155)\n\n'
 + '20 rows changed (old Q23 / D-29, Q59, Q141). Counts now: ' + ', '.join('%s %d' % kv for kv in sorted(cnt.items())) + '. Unclassified: 0.\n\n'
 + '| Row | Text | Was | Now |\n|---|---|---|---|\n'
 + ''.join('| %d | %s | %s | %s: %s |\n' % (i, R[i]['text'][:70].replace('|', '/'), R[i]['was']['class'], R[i]['class'], R[i]['why'].replace(NOTE, '').replace('|', '/')) for i in sorted(CH)))

# ---- divergence register D-29
f = S + '/DESIGN-DIVERGENCE-REGISTER.json'; g = json.load(open(f))
d = [x for x in g['differences'] if x['id'] == 'D-29'][0]
d['outcome_before_2026_12_22'] = d['outcome']
d['outcome'] = ('CLOSED 22 Dec 2026 (coverage audit, Rule 155). Design cases: PR-D-88 "No work orders match.", PR-D-89 "No parts to order.", PR-D-90 "No parts to receive.", '
                'PR-D-91 "Nothing left to receive on the selected purchase orders.", PR-D-92 "This invoice has no delivery items yet.", PR-D-93 "No vendors match.", '
                'PR-D-94 "No part found for [n]. No link is created by searching.", PR-D-95 "Added [part] to [work order], line [n]. It is in Auth To Order."; '
                'question 114 for "The parts below were not refreshed." (S1-R8), design case PR-D-96 held on it; question 115 for an empty Tasks tab (S1-R12). '
                'Never shown in the master (proved, no case): "Tick Auth To Order parts.", "Tick the purchase orders to receive, then choose Receive.", '
                '"No vendor invoices yet. Save a receipt to create one."')
d['question'] = 'questions 114 and 115 (put back 22 Dec 2026); old question 23 withdrawn 21 Dec 2026'
d['held_case'] = 'PR-D-96'
d['prd_case'] = 'PR-D-88 … PR-D-95 (design cases); PR-S1-141 (empty tab behaviour); PR-S1-32 (failed refresh)'
g['updated'] = (g.get('updated', '') + ' · 22 Dec 2026: D-29 closed by design cases PR-D-88…96 and questions 114, 115 (coverage audit, Rule 155)').strip(' ·')
json.dump(g, open(f, 'w'), indent=1, ensure_ascii=False)
print('ok')
