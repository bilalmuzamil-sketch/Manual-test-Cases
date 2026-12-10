"""q1_build.py — 10 Dec 2026, QA lead ruling Q1 (Chris Ward, question 36: an invoiced work order has no Change Customer; staff reverse the invoice
first): rebuild TITLE, STEPS and EXPECTED of ten tests around the reverse-first route, each expected line quoting PRD v29. Writes <item>.q1.json
(full new field values) for edit_case.py --set. Preconditions are kept (they describe the invoiced work order the test starts from)."""
import json, html
E_ = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;')
N1 = 'S6-N1: "An invoiced document has no Change Customer, as today; staff reverse the invoice first. An issued invoice never changes: it keeps its Bill To. Invoicing again after Reverse bills the work order\'s Bill To. A self-billed document stays self-billed, so invoicing again after Reverse bills the new customer, as today."'
Q36 = 'Chris Ward, Bill To question sheet, question 36, 10 Dec 2026: "No, as today. An invoiced work order has no Change Customer button; staff reverse the invoice first."'
R1 = 'S6-R1: "If the Bill To was the old customer or the old customer\'s saved default, it follows to the new customer\'s saved default, else the new customer."'
R2 = 'S6-R2: "A Bill To picked on purpose stays after Change Customer."'
S11 = 'S11-R1: "Reverse works exactly as today: the invoice is removed and the work order goes back to Complete." S11-R2: "After Reverse, the Bill To field unlocks and can be changed."'
S11R4 = 'S11-R4: "The re-issued invoice keeps the same invoice number."'
SRC = 'Bill To PRD v29 (Confluence page 1003585538)'
def core(wo, old, oldbill, new, newbill, newcust_block=True, extra_head=None):
    """steps + expected for: open, card, (extra), no Change Customer, reverse, change customer, invoice again, print."""
    S, E = [], []
    S.append(f'Open work order {wo} (type its number in the search box at the top of the page and click its row in the results).'); E.append([f'Work order {wo} opens for "{old}" with status Invoiced.'])
    S.append('Expand the Customer card and look at its top right corner.'); E.append([f'The "Bill To" field reads "{oldbill}" and is locked.', f'No "Change Customer" button (the two arrows) shows while the work order is invoiced. Source: {SRC}, {N1} {Q36}'])
    if extra_head: S += extra_head[0]; E += extra_head[1]
    S.append('Open the Finance tab, click the three dots on the invoice, then "Reverse".'); E.append(['A window asks you to confirm the reverse.'])
    S.append('Confirm the reverse.'); E.append([f'The invoice is removed and work order {wo} goes back to Complete. The "Bill To" field still reads "{oldbill}" and is no longer locked. Source: {SRC}, {S11}'])
    S.append('Click "Change Customer" (the two arrows at the top right of the Customer card).'); E.append(['The Change Customer window opens.'])
    S.append(f'In the Change Customer window, pick "{new}" in the Customer field (and its asset if asked), then click "Update Customer".'); E.append(None)
    S.append('Click "Create Invoice" on the Finance tab.'); E.append([f'A new invoice is created with the same invoice number as the reversed one. Source: {SRC}, {S11R4}'])
    S.append('Click the print icon ("Print") on the Finance tab; the invoice\'s PDF opens in a new tab.')
    E.append(None)
    return S, E
def build(item, title, wo, old, oldbill, new, newbill, why, cust_block, extra_head=None, tail=None):
    S, E = core(wo, old, oldbill, new, newbill, extra_head=extra_head)
    i_up = S.index(next(s for s in S if s.startswith('In the Change Customer window')))
    E[i_up] = [f'The Customer card shows "{new}" as the customer, and the "Bill To" field reads "{newbill}". Source: {SRC}, {why}']
    blk = f'The new invoice\'s "Bill To" block names "{newbill if newbill != "This customer" else new}"' + (f' and its "Customer" block names "{new}".' if cust_block else ', with no "Customer" block (it bills itself).')
    E[-1] = [blk + f' Source: {SRC}, {N1}']
    if tail: S += tail[0]; E += tail[1]
    st = '<ol>' + ''.join(f'<li>{E_(s)}</li>' for s in S) + '</ol>'
    ex = ''.join(f'<p><strong>Step {n}:</strong></p><ul>' + ''.join(f'<li>{E_(x)}</li>' for x in e) + '</ul>' for n, e in enumerate(E, 1))
    ex += '<p></p><p>Reworded on 12/10/2026 to the reverse-first route (QA lead decision, 10 Dec 2026: follow Chris Ward\'s answer to question 36).</p><p>Last checked against build v26.48.3-8cd0422 (QA site qb1) on 12/10/2026.</p><p>AUTOMATION: READY</p>'
    json.dump({'title': title, 'steps': st, 'expected': ex, 'n_steps': len(S)}, open(f'{item}.q1.json', 'w'), indent=1)
    return len(S)
M4 = '"Invoiced. Reverse the invoice to change who\'s billed."'
print(build('296672', 'An invoiced self-billed work order has no Change Customer; after Reverse it moves and bills the new customer', 'BT-S5-21', 'BT-S5-21 Old', 'This customer', 'BT-S5-21 New', 'This customer', R1, False,
  extra_head=([ 'Hover over the "Bill To" field.'], [[f'The tooltip reads {M4} Source: {SRC}, message M4.']])))
print(build('296675', 'Invoiced work order: reverse first, then Change Customer moves the default Bill To and the new invoice bills it', 'BT-S6-7', 'BT-S6-7 Old', 'BT-S6-7 Old Payer', 'BT-S6-7 New', 'BT-S6-7 New Payer', R1, True))
print(build('296678', 'Self-billed invoiced work order: reverse, Change Customer, invoice again bills the new customer', 'BT-S6-16', 'BT-S6-16 Old', 'This customer', 'BT-S6-16 New', 'This customer', R1, False))
print(build('296679', 'Invoiced work order with a picked Bill To: after Reverse and Change Customer the payer stays on the new invoice', 'BT-S6-6', 'BT-S6-6 Old', 'BT-S6-6 Picked Payer', 'BT-S6-6 New', 'BT-S6-6 Picked Payer', R2, True))
print(build('296717', 'Invoiced work order: the Over Limit badge describes its payer; after Reverse and Change Customer it describes the new payer', 'BT-S7-29', 'BT-S7-29 Old', 'BT-S7-29 Old Payer', 'BT-S7-29 New', 'BT-S7-29 New Payer', R1 + ' S7-R11: "The Credit Hold and Over Limit badges of a work order or part sale describe the Bill To." The "Over limit" badge is gone: "BT-S7-29 New Payer" owes nothing against its $5,000.00 limit.', True,
  extra_head=(['Look at the badges in the work order header.'], [['The header shows an "Over limit" badge: "BT-S7-29 Old Payer" owes $400.00 against its $100.00 limit. Source: ' + SRC + ', S7-R11: "The Credit Hold and Over Limit badges of a work order or part sale describe the Bill To."']])))
print(build('296760', 'Self-billed invoiced work order: after Reverse and Change Customer, a payment lands on the new customer', 'BT-S10-10', 'BT-S10-10 Original', 'This customer', 'BT-S10-10 New', 'This customer', R1, False,
  tail=(['On the Finance tab, record a payment of $100.00 on the invoice, the way a payment is recorded from the invoice today.', 'Open the Payments tab of "BT-S10-10 New".', 'Open the Payments tab of "BT-S10-10 Original".'],
        [['The payment is recorded with no error, and the invoice shows Balance $0.00 ($100.00 - $100.00).'], ['The $100.00 payment for work order BT-S10-10\'s invoice is listed. Source: ' + SRC + ', S10-R1: "The invoice\'s receivable posts to the Bill To\'s account, on its Invoices tab, AR Aging and statements."'], ['No payment for work order BT-S10-10\'s invoice is listed.']])))
print(build('396670', 'Invoiced bill-to work order: after Reverse and Change Customer, a payment lands on the new payer', 'BT-S10-11', 'BT-S10-11 Branch One', 'BT-S10-11 Payer One', 'BT-S10-11 Branch Two', 'BT-S10-11 Payer Two', R1, True,
  tail=(['On the Finance tab, record a payment of $100.00 on the invoice, the way a payment is recorded from the invoice today.', 'Open the Payments tab of "BT-S10-11 Payer Two".', 'Open the Payments tab of "BT-S10-11 Payer One".'],
        [['The payment is recorded with no error, and the invoice shows Balance $0.00 ($100.00 - $100.00).'], ['The $100.00 payment for work order BT-S10-11\'s invoice is listed. Source: ' + SRC + ', S10-R1: "The invoice\'s receivable posts to the Bill To\'s account, on its Invoices tab, AR Aging and statements."'], ['No payment for work order BT-S10-11\'s invoice is listed.']])))
print(build('296789', 'Invoiced bill-to work order: after Reverse, Change Customer logs its Bill To change', 'BT-S13-9', 'BT-S13-9 Branch One', 'BT-S13-9 Payer One', 'BT-S13-9 Branch Two', 'BT-S13-9 Payer Two', R1, True,
  tail=(['Click the three dots at the top right of the work order, then "Audit Log" (the "Work Order Log" window opens).'],
        [['The log shows the customer change from "BT-S13-9 Branch One" to "BT-S13-9 Branch Two", and a "Bill To changed" entry from "BT-S13-9 Payer One" to "BT-S13-9 Payer Two", each a link. Source: ' + SRC + ', S13-R2: "The entry shows "Bill To" with the old and new customer, each as a link." S13-R3: "A Change Customer that moves the Bill To other than simply with the customer adds the same entry."']])))
