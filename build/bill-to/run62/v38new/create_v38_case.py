"""create_v38_case.py — 21 Dec 2026, Bill To PRD v38 (20 Dec 2026, Chris Ward): one new library test for the only new requirement, S11-R5b
(AccountingHub's blocked message shows instead of M6 or M7 on an Organization with AccountingHub live). Created in run 62's own section
"Reverse and invoice again" (10000036). NOT added to run 62 here: Rule 158 — the QA lead is asked first. Writes v38new/created.json.
Usage: python3 v38new/create_v38_case.py  (run from build/bill-to/run62)"""
import json, sys
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
A = lambda s: s.replace('&', '&amp;').replace("'", '&#039;').replace('"', '&#34;')
UL = lambda xs: '<ul>' + ''.join(f'<li>{A(x)}</li>' for x in xs) + '</ul>'
OL = lambda xs: '<ol>' + ''.join(f'<li>{A(x)}</li>' for x in xs) + '</ol>'
def EX(steps, tail):
    return ''.join(f'<p><strong>Step {i}:</strong></p>' + UL(e) for i, e in enumerate(steps, 1)) + '<p></p>' + ''.join(f'<p>{A(x)}</p>' for x in tail)
# Verbatim from PRD v38 (Confluence page 1003585538, version 38, 20 Dec 2026 14:39 UTC), read 21 Dec 2026.
SRC = 'Source: Bill To PRD v38 (Confluence page 1003585538, 20 Dec 2026), '
R5B = 'S11-R5b: "On an Organization with AccountingHub live, AccountingHub’s message "This action is blocked because this transaction is linked to other accounting activity." shows instead of M6 or M7, as it does for every paid invoice today."'
M6 = 'Messages table, M6: Reverse a paid or partly paid invoice billed to someone else — "This invoice has been paid by [Bill To]. Delete the payment before reversing." — "Warning" window with "Open Payments" and "Close".'
M7 = 'Messages table, M7: Reverse an invoice billed to someone else that has only deposits applied — "This invoice has a deposit from [Bill To] applied. Reverse the payment that applied it before reversing." — "Warning" window with "Open Payments" and "Close".'
MSG = '"This action is blocked because this transaction is linked to other accounting activity."'
FIN = 'Open work order {w}\'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).'
REV = 'On the Finance tab, click the three dots on the invoice, then "Reverse".'
case = {'section': 10000036, 'title': "AccountingHub live: Reverse on a paid invoice shows AccountingHub's message", 'refs': 'SV-12313 (S11-R5b S11-R5 S11-R5a M6 M7)', 'automation_type': 2,
 'pre': ["Sign in as a user whose role has 'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can reverse invoices.",
         'The organization has AccountingHub live: its invoices go to AccountingHub, and clicking "ShopHub" at the top left offers "AccountingHub". Work in a location whose invoices go to AccountingHub (for example "Lethbridge - 4310" on Staging).',
         'Five customers exist that no other test uses: "BT-S11-20 Branch", "BT-S11-20 Payer", "BT-S11-21 Branch", "BT-S11-21 Payer" and "BT-S11-22 Self".',
         'Work order BT-S11-20, for "BT-S11-20 Branch", has "BT-S11-20 Payer" picked as "Bill To" and was invoiced for $100.00. A $40.00 payment from "BT-S11-20 Payer" is applied to it, and nothing else.',
         'Work order BT-S11-21, for "BT-S11-21 Branch", has "BT-S11-21 Payer" picked as "Bill To". A $20.00 deposit was taken on its Finance tab ("Add Deposit", Payment Method Check, Deposit Amount 20.00, then "Record Deposit") and it was then invoiced for $100.00, so the deposit is applied to the invoice. No payment is applied.',
         'Work order BT-S11-22, for "BT-S11-22 Self", bills the customer itself (its "Bill To" reads "BT-S11-22 Self") and was invoiced for $100.00. A $40.00 payment from "BT-S11-22 Self" is applied to it, and nothing else.'],
 'steps': [FIN.format(w='BT-S11-20'), REV, FIN.format(w='BT-S11-21'), REV, FIN.format(w='BT-S11-22'), REV],
 'exp': [['The invoice shows Balance $60.00 ($100.00 − $40.00).'],
         [f'AccountingHub\'s message {MSG} shows instead of the "Warning" window reading "This invoice has been paid by BT-S11-20 Payer. Delete the payment before reversing." (M6).',
          'The invoice is still listed and work order BT-S11-20 is still Invoiced. ' + SRC + R5B + ' ' + M6],
         ['The invoice shows the $20.00 deposit applied and no payment.'],
         [f'AccountingHub\'s message {MSG} shows instead of the "Warning" window reading "This invoice has a deposit from BT-S11-21 Payer applied. Reverse the payment that applied it before reversing." (M7).',
          'The invoice is still listed and work order BT-S11-21 is still Invoiced. ' + SRC + R5B + ' ' + M7],
         ['The invoice shows Balance $60.00 ($100.00 − $40.00).'],
         [f'AccountingHub\'s message {MSG} shows, as it does for every paid invoice today (the invoice bills the customer itself).',
          'The invoice is still listed and work order BT-S11-22 is still Invoiced. ' + SRC + R5B]],
 'tail': ['Not yet checked against a build.', 'AUTOMATION: READY']}
if __name__ == '__main__':
    c = case
    body = {'title': c['title'], 'template': 1, 'priority': 2, 'type': 7, 'automation_status': 1, 'automation_type': c['automation_type'], 'test_layer': 1, 'refs': c['refs'],
            'preconditions': UL(c['pre']), 'steps': OL(c['steps']), 'expected': EX(c['exp'], c['tail'])}
    if '--dry' in sys.argv: print(json.dumps(body, ensure_ascii=False)[:3000]); sys.exit()
    r = t.c(f"/sections/{c['section']}/cases", 'POST', body); d = r.get('data', r)
    out = {'title': c['title'], 'reply': {k: d.get(k) for k in ('id', 'title', 'created_by', 'section_id', 'version_no')} if isinstance(d, dict) else d}
    print(json.dumps(out)[:400]); json.dump(out, open('v38new/created.json', 'w'), indent=1)
