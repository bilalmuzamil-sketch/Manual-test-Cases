"""q16_build.py — 10 Dec 2026, Bill To run 62, Rule 114(d) (QA lead, 10 Dec: tests passed on a decision must be rewritten so a new tester passes them
from the steps alone): build ready-to-apply edit specs (old→new, exact stored text) for the eight tests in question Q16. NOT applied: seven change an
expected result, which needs the QA lead's word naming the tests (Rule 114(c)). Apply after his yes with: /usr/bin/python3 ../edit_case.py <case> <item>.spec.json
(write the decision date into DECISION first)."""
import json, html
R = json.load(open('/tmp/claude-0/q16raw.json')); E_ = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;')
DECISION = 'QA lead decision, 10 Dec 2026'
FIN = f' The Finance tab does not list credits, here or on production; credits are checked on the paying customer\'s Invoices tab ({DECISION}).'
S = {
 '296752': {'expected': [['The Finance tab shows an $80.00 credit for the returned part.', 'The $80.00 credit for the returned part is issued with no error.' + E_(FIN)]]},
 '296767': {'expected': [['The invoice and the $20.00 credit are listed.', 'The Finance tab shows the invoice; the $20.00 credit is listed on the Invoices tab of ' + E_('"BT-S11-6 Payer"') + '.' + E_(FIN)]]},
 '296770': {'expected': [['The Finance tab shows the invoice and the $20.00 credit.', 'The Finance tab shows the invoice; the $20.00 credit is the one listed in step 1.' + E_(FIN)]]},
 '296757': {'expected': [['The Finance tab shows a $40.00 credit for part 2.', 'The $40.00 credit for part 2 is issued with no error and is listed on the Invoices tab of ' + E_('"BT-S10-8 Payer"') + ' (Customers in the top menu, then the name, then the Invoices tab).' + E_(FIN)]]},
 '296763': {'expected': [['with the buttons &#34;OPEN PAYMENTS&#34; and &#34;CLOSE&#34; side by side, in capitals.', 'with the buttons ' + E_('"Open Payments" and "Close" side by side, written as on production today (QA lead decision, 11 Dec 2026: the PRD\'s "in capitals, as it does today" is met by today\'s look).')]]},
 '296764': {'expected': [['with the buttons &#34;OPEN PAYMENTS&#34; and &#34;CLOSE&#34; side by side, in capitals.', 'with the buttons ' + E_('"Open Payments" and "Close" side by side, written as on production today (QA lead decision, 11 Dec 2026: the PRD\'s "in capitals, as it does today" is met by today\'s look).')],
                        ['The payment is no longer listed.', E_('The payment row stays on the Payments tab marked "Reversed": the app reverses a payment rather than deleting it (QA lead decision, 11 Dec 2026).')]]},
 '296873': {'expected': [['A list opens under the field, over the fields below it.', E_('A list opens under the field, over the fields below it; when there is no room below, it opens above the field. Chris Ward, Bill To question sheet, question 40, 10 Dec 2026: "Point 5 is accepted as built: the taller New Customer list may open above the field when there is no room below."')]]},
 '296810': {'preconditions': [['The organization has no QuickBooks Online connection.', E_('Work at a location that has no QuickBooks Online link (for example "South Dallas Service Center": pick it in the location menu at the top right).')]]},
}
for it, spec in S.items():
    if it == '296810': continue  # applied 10 Dec (set-up line, not held)
    raw = R[it]; fld = {'expected': 'exp', 'preconditions': 'pre', 'steps': 'steps'}
    for f, pairs in spec.items():
        for old, new in pairs: assert raw[fld[f]].count(old) == 1, (it, f, raw[fld[f]].count(old), old[:60])
    json.dump(spec, open(f'{it}.spec.json', 'w'), indent=1)
print('ok', len(S), {it: R[it]['case'] for it in S})
