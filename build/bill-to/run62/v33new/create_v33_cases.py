"""create_v33_cases.py — 14 Dec 2026, QA lead "Yes, make sure new tests are added in the bill to folder and in the Run too": six new Bill To tests for
PRD v33 (Chris's answers to Dipesh's portal/deposit points + the pricing-tier question, Confluence comment 1078034436): S16-R3 no-contact Bill To,
S16-R2a for everyone, S16-E2 (card reader) with S16-E1's emails/fee, S16-E1 in-person-only refund, S16-E3 + G4, S7-R3 pricing tier. Created in run 62's
own sections, then ADDED to run 62 with the add-only call, between run62_snapshot.py before/after (Rule 158). Writes v33new/created.json.
Usage: python3 v33new/create_v33_cases.py  (run from build/bill-to/run62)"""
import json, sys
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
A = lambda s: s.replace('&', '&amp;').replace("'", '&#039;').replace('"', '&#34;')
UL = lambda xs: '<ul>' + ''.join(f'<li>{A(x)}</li>' for x in xs) + '</ul>'
OL = lambda xs: '<ol>' + ''.join(f'<li>{A(x)}</li>' for x in xs) + '</ol>'
def EX(steps, tail):
    return ''.join(f'<p><strong>Step {i}:</strong></p>' + UL(e) for i, e in enumerate(steps, 1)) + '<p></p>' + ''.join(f'<p>{A(x)}</p>' for x in tail)
SRC = 'Source: Bill To PRD v33 (Confluence page 1003585538, 14 Dec 2026), '
Q = {
 'S16-R3': 'S16-R3: "The "invoice created" email goes to the Bill To\'s portal contacts only. A Bill To with no portal contacts gets no invoice email, as for any customer today."',
 'S16-R2a': 'S16-R2a: "On a deposit, the customer\'s portal contacts see the amount, date, method and status. On the portal invoice no one sees a deposit\'s reference number or memo; portal admins see both on the deposit\'s own page."',
 'S16-E1': 'S16-E1: "If the Bill To changes in the few seconds between that check and the charge, the card is charged, ShopView refuses to record the deposit with G3, and the portal refunds the charge automatically. This window is accepted for this release. The usual refund emails go to the customer and the shop; no "payment received" email is sent. The platform fee is kept, as on every refund. A card that can only be refunded in person (such as a Canadian Interac card on the reader) leaves the deposit shown as refundable in the shop\'s Payments list."',
 'S16-E2': 'S16-E2: "A deposit taken on a card reader is charged first and refunded as in S16-E1 if the Bill To changed. A check before the charge is captured is a follow-up."',
 'S16-E3': 'S16-E3: "If the portal cannot reach ShopView for the check in S16-R7, the deposit is refused with G4 and no card is charged." Messages table, G4: Customer portal: ShopView cannot be reached for the deposit check — "Something went wrong, try again" — Portal payment error; no card is charged.',
 'S7-R3': 'S7-R3: "Pricing, tax, discounts, fees and shop supplies are the customer\'s; changing the Bill To never changes the total."',
}
CHRIS = 'Product owner (Chris Ward, PRD comment 1078034436, 14 Dec 2026): "On the Slack question: the work order uses the customer\'s pricing tier, never the Bill To\'s (S7-R3)."'
PORTAL_TAIL = ['Not yet checked against a build: the customer portal release with Bill To support has not shipped (SV-14101, SV-14102, SV-14105).', 'AUTOMATION: HOLD - customer portal Bill To release not built yet; portal labels to be confirmed when it ships']
ROLE = "Sign in as a user whose role has 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can create invoices and take deposits."
FIN = 'Open work order {w}\'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).'
cases = [
 {'section': 10000040, 'title': 'A Bill To with no portal contacts gets no invoice created email', 'refs': 'SV-12318 (S16-R3)', 'automation_type': 1,
  'pre': ['The customer portal release with Bill To support is live, and the shop uses the customer portal.', ROLE,
          'Two customers exist that no other test uses: "BT-S16-10 Fleet", the customer the work is for, with a contact "BT-S16-10 Fleet Contact" who can sign in to the customer portal and whose mailbox you can read; and "BT-S16-10 Payer", which has no contact who can sign in to the customer portal.',
          'Work order BT-S16-10, for "BT-S16-10 Fleet", is Complete and ready to invoice, billed to "BT-S16-10 Payer" (its Customer card\'s "Bill To" reads "BT-S16-10 Payer").'],
  'steps': [FIN.format(w='BT-S16-10'), 'Click "Create Invoice".', 'Wait two minutes, then open the mailbox of "BT-S16-10 Fleet Contact".'],
  'exp': [['The Finance tab shows "Create Invoice".'], ['The invoice is created.'],
          ['The mailbox has no customer portal "invoice created" email for work order BT-S16-10\'s invoice: the email goes to the Bill To\'s portal contacts only, and "BT-S16-10 Payer" has none. ' + SRC + Q['S16-R3']]],
  'tail': PORTAL_TAIL},
 {'section': 10000040, 'title': "Portal invoice hides deposit reference and memo from all; admins see them", 'refs': 'SV-12318 (S16-R2a)', 'automation_type': 1,
  'pre': ['The customer portal release with Bill To support is live, and the shop uses the customer portal.', ROLE,
          'Two customers exist that no other test uses: "BT-S16-11 Fleet", the customer the work is for, with a contact "BT-S16-11 Fleet Contact" who can sign in to the customer portal; and "BT-S16-11 Payer", with a contact "BT-S16-11 Payer Contact" who can sign in to the customer portal, and a contact "BT-S16-11 Payer Admin" who is a portal admin.',
          'Work order BT-S16-11, for "BT-S16-11 Fleet", is billed to "BT-S16-11 Payer", holds one deposit taken on its Finance tab ("Add Deposit", Payment Method Check, Deposit Amount 20.00, Reference Number "CHK-1611", Memo "ZZ deposit memo 1611", then "Record Deposit"), and has been invoiced.'],
  'steps': ['Sign in to the customer portal as "BT-S16-11 Payer Contact" and open work order BT-S16-11\'s invoice.',
            'Sign out, sign in to the customer portal as "BT-S16-11 Fleet Contact" and open work order BT-S16-11\'s invoice.',
            'Sign out, sign in to the customer portal as "BT-S16-11 Payer Admin" and open the $20.00 deposit\'s own page.'],
  'exp': [['The invoice shows the $20.00 deposit, but its reference number "CHK-1611" and memo "ZZ deposit memo 1611" are not shown anywhere on the invoice.'],
          ['The invoice is shown read-only, and the reference number "CHK-1611" and memo "ZZ deposit memo 1611" are not shown anywhere on it.'],
          ['The deposit\'s own page shows both the reference number "CHK-1611" and the memo "ZZ deposit memo 1611". ' + SRC + Q['S16-R2a']]],
  'tail': PORTAL_TAIL},
 {'section': 10000040, 'title': 'A card reader deposit after the Bill To changed is charged, then refunded', 'refs': 'SV-12318 (S16-E2 S16-E1)', 'automation_type': 1,
  'pre': ['The customer portal release with Bill To support is live, and the shop uses the customer portal.', ROLE,
          'The location has a card reader connected for taking deposits, and a test card that can be refunded online (not an Interac card) is at hand.',
          'Three customers exist that no other test uses: "BT-S16-12 Fleet", the customer the work is for, with a contact "BT-S16-12 Fleet Contact" whose mailbox you can read; "BT-S16-12 Payer"; and "BT-S16-12 New Payer". You can also read the shop\'s own email (the location\'s email address).',
          'Work order BT-S16-12, for "BT-S16-12 Fleet", is Approved, billed to "BT-S16-12 Payer", with no deposit taken.'],
  'steps': [FIN.format(w='BT-S16-12'), 'Start a $25.00 deposit on the card reader (the existing deposit action that sends it to the reader). Do not tap the card yet.',
            'In a second browser tab, open work order BT-S16-12, click the Customer card\'s "Bill To" field and pick "BT-S16-12 New Payer".',
            'Tap the test card on the reader.', 'Reload work order BT-S16-12\'s Finance tab and open the shop\'s Payments list.',
            'Open the mailbox of "BT-S16-12 Fleet Contact" and the shop\'s mailbox.'],
  'exp': [['The Finance tab shows no deposit.'], ['The reader waits for the card for $25.00.'], ['The "Bill To" field reads "BT-S16-12 New Payer".'],
          ['The card is charged $25.00 and then refunded automatically, because the Bill To changed after the deposit was started. ' + SRC + Q['S16-E2']],
          ['No deposit is recorded on work order BT-S16-12; the $25.00 charge shows as refunded, and the platform fee is kept, as on every refund.'],
          ['Both mailboxes have the usual refund email; neither has a "payment received" email. ' + SRC + Q['S16-E1']]],
  'tail': PORTAL_TAIL},
 {'section': 10000040, 'title': 'A deposit that can only be refunded in person stays refundable in Payments', 'refs': 'SV-12318 (S16-E1)', 'automation_type': 1,
  'pre': ['The customer portal release with Bill To support is live, and the shop uses the customer portal.', ROLE,
          'The location has a card reader connected for taking deposits, and a Canadian Interac test card is at hand (a card the reader can only refund in person).',
          'Three customers exist that no other test uses: "BT-S16-13 Fleet", the customer the work is for; "BT-S16-13 Payer"; and "BT-S16-13 New Payer".',
          'Work order BT-S16-13, for "BT-S16-13 Fleet", is Approved, billed to "BT-S16-13 Payer", with no deposit taken.'],
  'steps': [FIN.format(w='BT-S16-13'), 'Start a $25.00 deposit on the card reader (the existing deposit action that sends it to the reader). Do not tap the card yet.',
            'In a second browser tab, open work order BT-S16-13, click the Customer card\'s "Bill To" field and pick "BT-S16-13 New Payer".',
            'Tap the Interac test card on the reader.', 'Open the shop\'s Payments list and find the $25.00 deposit.'],
  'exp': [['The Finance tab shows no deposit.'], ['The reader waits for the card for $25.00.'], ['The "Bill To" field reads "BT-S16-13 New Payer".'],
          ['The card is charged $25.00; the automatic refund cannot complete, because this card can only be refunded in person.'],
          ['The $25.00 deposit is shown as refundable in the shop\'s Payments list. ' + SRC + Q['S16-E1']]],
  'tail': PORTAL_TAIL},
 {'section': 10000040, 'title': 'ShopView unreachable: deposit refused with "Something went wrong, try again"', 'refs': 'SV-12318 (S16-E3 G4)', 'automation_type': 1,
  'pre': ['The customer portal release with Bill To support is live, and the shop uses the customer portal.', ROLE,
          'A developer on the test site has made the customer portal unable to reach ShopView for the deposit check (this cannot be done from the screens; ask the developer to do it, and to undo it after the test).',
          'Two customers exist that no other test uses: "BT-S16-14 Fleet", the customer the work is for, and "BT-S16-14 Payer".',
          'Work order BT-S16-14, for "BT-S16-14 Fleet", is Approved, billed to "BT-S16-14 Payer", with no deposit taken, and a $25.00 customer portal deposit link was made on its Finance tab (the existing deposit link action) before the developer made ShopView unreachable. A test card is at hand.'],
  'steps': ['In a second browser (or a private window), open the deposit link.', 'Pay the $25.00 with the test card.',
            'After the developer has made ShopView reachable again, reload work order BT-S16-14\'s Finance tab.'],
  'exp': [['The portal payment page for $25.00 opens.'], ['The payment is refused with the message "Something went wrong, try again", and no card is charged. ' + SRC + Q['S16-E3']],
          ['The Finance tab shows no deposit.']],
  'tail': PORTAL_TAIL},
 {'section': 10000032, 'title': "The work order is priced on the customer's tier, never the Bill To's", 'refs': 'SV-12309 (S7-R3)', 'automation_type': 2,
  'pre': ["Sign in as a user whose role has 'Work orders → Create & Edit', 'See Financial Data' and can edit pricing (Settings → Pricing).",
          'Have a second pricing tier whose General Matrix gives a different price from the Default tier: click your location name and initials at the top right, then Settings, then the Pricing tab; on Tiers click "New Tier", type a name such as "BT-S7-3 Tier ZZAUTOTEST" and click "Create Tier"; in its General Matrix row click the edit icon, change the new tier\'s column from "Previous tier" to "Markup %", type 10 in every cost range, click "Save" and "Save" again. For example, the test site has "BT-S7-3 Tier ZZAUTOTEST" (10% markup), while the Default tier\'s General Matrix gives 300% markup for a cost of $0.00 to $10.00.',
          'Have two customers created for this test: "BT-S7-3 Work", left on the Default tier, and "BT-S7-3 Payer", put on the second tier (open it, click the edit icon, set "Work Order Tier" to the second tier, Save; its page then reads "Work Order Tier 2 · BT-S7-3 Tier ZZAUTOTEST"). For example, the test site has "BT-S7-3 Work 4661" and "BT-S7-3 Payer 4661".',
          'Have an open work order for "BT-S7-3 Work" whose Customer card "Bill To" reads "This Customer" (work order BT-S7-3; for example S12289-20328), and an open work order for "BT-S7-3 Payer" itself (for example S12289-20329).'],
  'steps': ['Open work order BT-S7-3 (type its number in the search box at the top of the page and click its row in the results) and look at the Customer card.',
            'Click "New Line", type the Title "ZZ tier check 1", click "Save & Add Part"; in the New Part Request window type Part Number "ZZ-TIER-1", Quantity 1 and Cost 5.00, read the Sell Price, then click "Save & Close" and open the Parts tab.',
            'On the Lines tab, click the Customer card\'s "Bill To" field and pick "BT-S7-3 Payer".',
            'Open the Parts tab and look at part ZZ-TIER-1.',
            'On the Lines tab click "New Line", type the Title "ZZ tier check 2", click "Save & Add Part"; type Part Number "ZZ-TIER-2", Quantity 1 and Cost 5.00, read the Sell Price, then click "Save & Close" and open the Parts tab.',
            'Open the work order of "BT-S7-3 Payer" itself and add the same part (New Line, Title "ZZ tier check control", "Save & Add Part", Part Number "ZZ-TIER-C", Quantity 1, Cost 5.00), and read the Sell Price.'],
  'exp': [['The work order is for "BT-S7-3 Work" and the "Bill To" reads "This Customer".'],
          ['The Sell Price is $20.00 (the Default tier\'s 300% markup on $5.00), and on the Parts tab ZZ-TIER-1 shows Sell Price $20.00, Priced by "Default".'],
          ['The "Bill To" reads "BT-S7-3 Payer".'],
          ['ZZ-TIER-1 still shows Sell Price $20.00, Priced by "Default": changing the Bill To did not change its price.'],
          ['The Sell Price is $20.00 and ZZ-TIER-2 shows Priced by "Default": the part is priced on the customer\'s tier, not the Bill To\'s ($5.50). ' + SRC + Q['S7-R3'] + ' ' + CHRIS],
          ['The Sell Price is $5.50: the second tier really prices differently, so the $20.00 above comes from the customer\'s tier.']],
  'tail': ['Last checked against build v26.50.1-3fedf87 (QA site qb1) on 12/14/2026.', 'AUTOMATION: READY']}]
if __name__ == '__main__':
    out = []
    for c in cases:
        body = {'title': c['title'], 'template': 1, 'priority': 2, 'type': 7, 'automation_status': 1, 'automation_type': c['automation_type'], 'test_layer': 1, 'refs': c['refs'],
                'preconditions': UL(c['pre']), 'steps': OL(c['steps']), 'expected': EX(c['exp'], c['tail'])}
        r = t.c(f"/sections/{c['section']}/cases", 'POST', body); d = r.get('data', r)
        out.append({'title': c['title'], 'reply': {k: d.get(k) for k in ('id', 'title', 'created_by', 'section_id', 'version_no')} if isinstance(d, dict) else d})
        print(json.dumps(out[-1])[:300])
    json.dump({'cases': out}, open('v33new/created.json', 'w'), indent=1)
