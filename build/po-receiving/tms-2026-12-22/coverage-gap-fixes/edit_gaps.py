"""PO and Receiving, 22 Dec 2026: draft fixes for the 13 GAP problems of COVERAGE-PROOF-2026-12-22 (Rule 155). Drafts only.
Run once from the committed drafts; every replacement is asserted. Then run drafts/merge_drafts.py."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draftlib import Drafts, E, check

D = Drafts()
SH = 'build/po-receiving/design-2026-12-21/shots/'
AUTO_NEW = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/22/2026'
LOG = []

def upd(key, why, src):
    c = D.get(key); D.mark_update(c); check(c); LOG.append({'key': key, 'tms_id': c['tms_id'], 'op': 'update', 'why': why, 'source': src}); return c

# ---------------------------------------------------------------- 1. old Q3: PR-S1-29 letter case
c = D.get('PR-S1-29')
assert c['steps'][2] == 'Type "HOSE7" in Search.'
c['title'] = 'Search finds a part by part of its number, in any letter case'
c['preconditions'].insert(5, 'Have a second work order for customer "PR-S1-29 Other" with one approved line holding part "PR-S1-29-BELT12" (quantity 1, vendor "PR-S1-29 Vendor", cost $10.00, sell price $20.00), not ordered, so the search has a group to hide.')
c['steps'] += ['Delete the text in Search.', 'Type "hose7" in Search, in lower case.']
c['expected'] = E(['Tasks opens on the "Requested" tab.'],
                  ['The Auth To Order tab opens with the groups for "PR-S1-29 Customer" and "PR-S1-29 Other".'],
                  ['The work order group for "PR-S1-29 Customer" is listed with "PR-S1-29-HOSE77".', 'The group for "PR-S1-29 Other" is not listed.'],
                  ['Both groups are listed again.'],
                  ['The work order group for "PR-S1-29 Customer" is listed with "PR-S1-29-HOSE77", although its part number is in capital letters.', 'The group for "PR-S1-29 Other" is not listed.'])
c['basis'] = ['S1-R4', 'Design master Tasks search: "const qq = S.tkQ.trim().toLowerCase();" and the row text is lowercased before matching (Main.dc.html 1787-1788)']
c['pictures'] = [SH + 'visual/main-tasks-auth-to-order-1440.png']
upd('PR-S1-29', 'old Q3: letter case not tested; lower-case search step added, a non-matching group added as a control', 'PRD v146 S1-R4; design master Main.dc.html 1787-1788')

# ---------------------------------------------------------------- 4. old Q36: PR-S3-46 A-number and never reused
c = D.get('PR-S3-46')
assert c['steps'][6] == 'Look at the PO number.'
c['steps'] = c['steps'][:6] + ['Click "Purchase Orders" in the breadcrumb.', 'Click "New PO".', 'Click "Save & Close".']
c['expected'] = E(['The Draft PO opens.'], ['The add-part row opens.'], ['The Destination box shows the work order.'],
                  ['The row shows "PR-S3-46 Radiator".'], ['Quantity reads 1.'],
                  ['"PR-S3-46 Radiator" is saved.',
                   'The PO number at the top has changed to a new number that starts with the letter "A", then the location\'s number as today\'s PO numbers show it (for example A2-3001 at a location whose numbers read S2-…).',
                   'It is not the Draft\'s written-down number and not the work order\'s number.'],
                  ['The Purchase Orders list opens.'],
                  ['The "New Purchase Order" window opens.'],
                  ['The confirmation "Save now and add the details later?" opens.',
                   'The PO number in its text is not the Draft\'s written-down number (that number is never given again).'])
c['refs'] = 'SV-6941 (S3-R17 S3-R2 S3-R12 S3-R5)'
c['basis'] = ['S3-R17', 'S3-R2', 'S3-R12', 'S3-R5']
upd('PR-S3-46', 'old Q36: result now expects A + location number; a new Draft proves the released number is not reused; the "look" step folded into step 6 (Rule 136)',
    'PRD v146 S3-R12 ("uses the letter A, the location\'s number … for example A2-3001"), S3-R17 ("released and never reused (S3-R5)")')

# ---------------------------------------------------------------- 5. old Q38: new PR-S3-53 Destination Missing
D.add({'key': 'PR-S3-53', 'folder_path': 'PO and Receiving > Obtain and share the PO reference',
       'title': 'A Draft with a line missing its destination shows Destination Missing',
       'preconditions': ["Sign in as a user whose role has 'Vendor and order management → Create & Edit'.",
                         'Work at one location for the whole test.',
                         'Have a vendor created for this test, "PR-S3-53 Vendor".',
                         'Have a Draft PO saved for this test for "PR-S3-53 Vendor" with one part line "PR-S3-53 Belt", quantity 1, whose Destination box was cleared before it was saved with "Save as Draft".'],
       'steps': ['Open "Tasks".', 'Click the "Drafts" button.'],
       'expected': E(['The toolbar shows the "Drafts" button with a count.'],
                     ['The Drafts window opens and the Draft PO\'s row shows "Destination Missing".',
                      'The row shows neither "Vendor Missing" nor "Parts Missing".']),
       'automation': AUTO_NEW, 'refs': 'SV-6941 (S3-R15 S3-R23)', 'basis': ['S3-R15', 'S3-R23'],
       'pictures': [SH + 'flow2-2-8-drafts-each-po-that-is-still-missing-something.png']})
LOG.append({'key': 'PR-S3-53', 'op': 'create', 'why': 'old Q38: no case expected "Destination Missing"', 'source': 'PRD v146 S3-R15 ("Vendor Missing, Parts Missing, Destination Missing, Freight Hold, or more than one"), S3-R23'})

# ---------------------------------------------------------------- 6. old Q59: PR-S6-75 History words (and fully received POs are found by search)
c = D.get('PR-S6-75')
assert c['steps'][13] == 'Open "Parts" and then "Purchase Orders".' and c['steps'][14] == "Open the new inventory PO's History."
c['preconditions'] = c['preconditions'][:1] + ["Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off."] + c['preconditions'][1:]
c['preconditions'][-1] = 'Have a second open work order created for this test for "PR-S6-75 Customer" with one line and no PO. Note both work orders\' numbers.'
c['steps'] = c['steps'][:13] + ['Type "PR-S6-75 Filter" in the search box at the top of the page.', 'Click the purchase order in the search results.',
                                'Type "PR-S6-75 Hose" in the search box at the top of the page.', 'Click the purchase order in the search results.',
                                'Type "PR-S6-75 Pad" in the search box at the top of the page.', 'Click the purchase order in the search results.']
ex = c['expected'][:13]
assert ex[12]['results'] == ['The receipt is saved.']
ex += [{'step': 14, 'results': ['The search results list a purchase order holding "PR-S6-75 Filter".']},
       {'step': 15, 'results': ['The PO page opens: a PO for "PR-S6-75 Napa" holding "PR-S6-75 Filter" and "PR-S6-75 Belt", both received, and no other part.',
                                'Its History, under the part lines, reads "Created inventory PO by Quick Receive ([your name])" and "Ordered with PR-S6-75 Napa ([your name])", followed by the receipt on vendor invoice "PR-S6-75-47".']},
       {'step': 16, 'results': ['The search results list a purchase order holding "PR-S6-75 Hose".']},
       {'step': 17, 'results': ['The PO page opens: the first work order\'s PO, holding "PR-S6-75 Wiper" and "PR-S6-75 Hose", both received.',
                                'Its History reads "Added to PO by Quick Receive: [the first work order\'s number] ([your name])" and "Ordered with PR-S6-75 Napa ([your name])".']},
       {'step': 18, 'results': ['The search results list a purchase order holding "PR-S6-75 Pad".']},
       {'step': 19, 'results': ['The PO page opens: its number is the second work order\'s number and it holds only "PR-S6-75 Pad", received.',
                                'Its History reads "Created PO by Quick Receive ([your name])" and "Ordered with PR-S6-75 Napa ([your name])".']}]
c['expected'] = ex
c['refs'] = 'SV-13719 (S6-R47 S6-R42) SV-13728 (S15-R1 S15-R28)'
c['basis'] = ['S6-R47', 'S6-R42', 'S15-R1', 'S15-R28', 'Design boards 20.7 and 20.8 History words; master Main.dc.html 1925']
upd('PR-S6-75', 'old Q59: History words from the design added for all three POs; the POs are fully received so they are opened from global search (S15-R28: a fully received PO leaves the Purchase Orders list), replacing the list steps that could not work',
    'PRD v146 S6-R47, S15-R1, S15-R28; design boards 20.7, 20.8; Main.dc.html 1925')

# ---------------------------------------------------------------- 7. old Q93: new staging PR-S14-48 duplicate message as before
D.add({'key': 'PR-S14-48', 'folder_path': 'PO and Receiving > To be Run On Staging',
       'title': 'The duplicate part number message reads as before the release',
       'preconditions': ["Sign in as the user \"PR-S14-48 Tester\" whose role has 'Part Library and Inventory → View' and 'Part Library and Inventory → Create & Edit'.",
                         'Use the staging site for both sides, at the same location and signed in as the same user ("PR-S14-48 Tester") as when the "before" screenshots were taken, with the same app time-zone setting and the same browser and computer time zone.',
                         'Have the "before" screenshots attached to this test: they were taken on staging before this feature was deployed there, with the same records and values named below.',
                         'Keep both screenshots (the attached "before" one and one you take of the same screen now) with the test result.',
                         'Have an inventory part created on staging for this test before the deployment, part number "PR-S14-48-AB12", description "PR-S14-48 Seal", at this location.'],
       'steps': ['Click "Inventory" in the Parts left navigation.', 'Click "New Inventory Part".', 'Type "pr-s14-48 ab*12" as the part number.',
                 'Type "PR-S14-48 Seal Copy" as the description.', 'Save the part.', 'Put the attached "before" screenshot side by side with the screen.'],
       'expected': E(['The Inventory list opens.'], ['The new part form opens.'], ['The part number field shows "pr-s14-48 ab*12".'],
                     ['The description field shows "PR-S14-48 Seal Copy".'],
                     ['A message ending "already exists at this location." shows and the part is not saved.'],
                     ['The message names the same part number as in the "before" screenshot, letter for letter and in the same letter case.',
                      'The rest of the message\'s words and its place on the page match the "before" screenshot.']),
       'automation': AUTO_NEW, 'refs': 'SV-13727 (S14-N3 S14-R11)', 'basis': ['S14-N3', 'S14-R11'],
       'pictures': []})
LOG.append({'key': 'PR-S14-48', 'op': 'create', 'why': 'old Q93: which number the duplicate message names was checked by no case; S14-N3 keeps "today\'s message", so a Rule 149 before/after comparison on staging takes today\'s words as the source. Needs staging "before" screenshots.',
            'source': 'PRD v146 S14-N3 ("still blocked, with today\'s message, for example \\"33234 already exists at this location.\\""), S14-R11'})

# ---------------------------------------------------------------- 8. old Q103: new staging PR-S15-S18 second vendor on newest PO
D.add({'key': 'PR-S15-S18', 'folder_path': 'PO and Receiving > To be Run On Staging',
       'title': "A second vendor's part goes on the newest PO of a work order with several",
       'preconditions': ['Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.',
                         "Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Create & Edit', 'Work orders → Order parts' and 'See Financial Data'.",
                         'Work at a location you can access.',
                         "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",
                         'Have two vendors created for this test, "PR-S15-S18 Napa" and "PR-S15-S18 Valley".',
                         'Before the feature is deployed to staging, have a work order created for this test with two POs for "PR-S15-S18 Napa": an older PO with part "PR-S15-S18-A" (quantity 1, cost $30.00) and a newer PO with part "PR-S15-S18-B" (quantity 1, cost $20.00), both ordered; note both PO numbers and the work order\'s number.'],
       'steps': ['Open the work order.', 'Add a new approved vendor part "PR-S15-S18-C", quantity 1, cost $15.00, vendor "PR-S15-S18 Valley".',
                 'Click "Order" on "PR-S15-S18-C".', 'Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.',
                 "Type the work order's number in the list's search.", 'Open the newer noted PO.', 'Click "Purchase Orders" in the breadcrumb.', 'Open the older noted PO.'],
       'expected': E(['The work order opens and both noted POs keep their numbers, vendor and lines.'],
                     ['"PR-S15-S18-C" is on the work order with vendor "PR-S15-S18 Valley".'],
                     ['"PR-S15-S18-C" shows Awaiting.'],
                     ['The Purchase Orders list opens.'],
                     ['Only the two noted POs are listed for the work order; no new PO was made for "PR-S15-S18 Valley".'],
                     ['It lists "PR-S15-S18-B" from "PR-S15-S18 Napa" and "PR-S15-S18-C" from "PR-S15-S18 Valley".',
                      'Its vendor line names both "PR-S15-S18 Napa" and "PR-S15-S18 Valley".'],
                     ['The Purchase Orders list opens.'],
                     ['It lists only "PR-S15-S18-A".']),
       'automation': AUTO_NEW, 'refs': 'SV-13728 (S15-R22 S15-R15) SV-6941 (S3-R11)', 'basis': ['S15-R22', 'S15-R15', 'S3-R11', 'Design board 20.7 vendor line'],
       'pictures': [SH + 'flow20-20-7-a-work-order-part-goes-on-that-work-order-s-po.png']})
LOG.append({'key': 'PR-S15-S18', 'op': 'create', 'why': 'old Q103: the new-vendor purchase on a work order with several pre-release POs was in no case',
            'source': 'PRD v146 S15-R22 ("Purchases recorded after release go on the work order\'s most recently created PO"), S15-R15, S3-R11 ("including purchases from another vendor")'})

# ---------------------------------------------------------------- 9. old Q104: PR-S1-34 Purchase Orders list has no Overdue flag
c = D.get('PR-S1-34')
assert len(c['steps']) == 5
c['title'] = 'Overdue 10 days shows on Tasks and PO detail, not on the PO list'
c['steps'] += ['Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.', "Type the PO number shown on PO detail in the list's search."]
c['expected'] += [{'step': 6, 'results': ['The Purchase Orders list opens.']},
                  {'step': 7, 'results': ['The PO holding "PR-S1-34-HOSE" is listed with no "Overdue" pill or flag on its row, although the same part shows "Overdue 10 days" on Tasks and PO detail.']}]
c['refs'] = 'SV-13715 (S1-R7 S1-R39) SV-13728 (S15-E2)'
c['basis'] = ['S1-R7', 'S1-R39', 'S15-E2']
upd('PR-S1-34', 'old Q104: the Purchase Orders list was never opened with an overdue part; two steps added with Tasks/PO detail as the control',
    'PRD v146 S1-R7 ("Overdue pill on its Tasks row and PO detail line"), S15-E2')

# ---------------------------------------------------------------- 10. old Q106: new PR-S15-59 vendor invoice from global search (held Q73)
D.add({'key': 'PR-S15-59', 'folder_path': 'PO and Receiving > Find POs and trace purchasing history',
       'title': 'A vendor invoice opened from global search shows its breadcrumbs',
       'preconditions': ["Sign in as a user whose role has 'Vendor and order management → Create & Edit' and 'See Financial Data'.",
                         'Work at a location you can access.', 'Have a vendor created for this test, "PR-S15-59 Vendor".',
                         'Have an inventory PO created for this test for "PR-S15-59 Vendor" with one line "PR-S15-59-A", quantity 1, cost $10.00, received on vendor invoice "PR-S15-59-INV".'],
       'steps': ['Type "PR-S15-59-INV" in the search box at the top of the page.', 'Click the vendor invoice "PR-S15-59-INV" in the search results.'],
       'expected': E(['The search results list the vendor invoice "PR-S15-59-INV" once.'],
                     ['The vendor invoice page opens and shows "Vendor Invoices › Delivery: [number]" at the top left, with the number the product owner names.',
                      'The breadcrumb does not start with "Receive Parts".']),
       'automation': 'AUTOMATION: HOLD - waiting on the PO (question 73)', 'refs': 'SV-13728 (S15-R27) SV-13726 (S13-R15)', 'basis': ['S15-R27', 'S13-R15'],
       'held': True, 'hold_reason': 'question 73',
       'pictures': [SH + 'flow16-16-9-delivery-page-vendor-invoice-88301-opened-from-the-vendor-in.png']})
LOG.append({'key': 'PR-S15-59', 'op': 'create', 'why': 'old Q106: no case opened a vendor invoice from global search; held on kept question 73 for the number only. PO History is not an entry point: the design\'s History entries are plain text with no link.',
            'source': 'PRD v146 S15-R27 ("The vendor invoice page shows Vendor Invoices › Delivery: [number] … or Receive Parts › Delivery: [number] when opened from Receive Parts"), S13-R15'})

# ---------------------------------------------------------------- 11. old Q122: new PR-S5-64 bulk page short receipt asks nothing
D.add({'key': 'PR-S5-64', 'folder_path': 'PO and Receiving > Correct preparation and resolve actual commitments',
       'title': 'The bulk receive page asks nothing after a short receipt',
       'preconditions': ["Sign in as a user whose role has 'Vendor and order management → Create & Edit' and 'See Financial Data'.",
                         'Work at one location for the whole test.',
                         'Have a work order created for this test for the customer "PR-S5-64 Customer", with the vendor part "PR-S5-64 Hose" (part number PR-S5-64-HOS, vendor "PR-S5-64 Vendor", quantity 3, cost $10.00) ordered on its PO and not received. Note the work order\'s number.'],
       'steps': ['Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.', "Type the work order's number in the list's search.",
                 "Tick the work order's PO.", 'Click "Receive Selected".', 'Set the quantity of "PR-S5-64 Hose" to 1.',
                 'Type "PR-S5-64-1" in "Vendor Invoice #".', "Type today's date in \"Invoice Date\" as MM/DD/YYYY.", 'Click "Receive This PO (1)".',
                 'Click "Purchase Orders" in the breadcrumb.', "Type the work order's number in the list's search."],
       'expected': E(['The Purchase Orders list opens.'], ["The work order's PO is listed."], ['The bar reads "1 selected".'],
                     ['The bulk receive page opens with "PR-S5-64 Hose", quantity 3.'], ['The quantity reads 1.'],
                     ['"Vendor Invoice #" reads "PR-S5-64-1".'], ['"Invoice Date" shows the date.'],
                     ['The PO is saved as received for 1 unit.', 'No question or window about the delivery status opens.'],
                     ['The Purchase Orders list opens.'],
                     ["The work order's PO is still listed, because 2 units are still to be received."]),
       'automation': AUTO_NEW, 'refs': 'SV-13718 (S5-R5) SV-13719 (S6-R25) SV-13728 (S15-R28)', 'basis': ['S5-R5', 'S6-R25', 'S15-R28'],
       'pictures': [SH + 'flow9-9-5-bulk-receive-page-as-updated-this-year-sv-14242-vendor-cards.png']})
LOG.append({'key': 'PR-S5-64', 'op': 'create', 'why': 'old Q122: the bulk receive page\'s short receipt was in no case (gap older than the filter)',
            'source': 'PRD v146 S5-R5 ("Neither Receive Parts nor the bulk receive page asks for today\'s Delivery status after a short receipt; the rest stays on the PO"), S15-R28'})

# ---------------------------------------------------------------- 12. old Q139: PR-D-34 no New pill beside Receive Parts
c = D.get('PR-D-34')
assert c['expected'][3]['results'][0].startswith('A window titled "Receive Parts" opens')
c['expected'][3]['results'].insert(1, 'No blue "New" pill shows beside the "Receive Parts" title.')
c['basis'] = c['basis'] + ['Review decisions OQ-34 (the New pill "only affects design files, not the product") and IT-125 (the only product New pill is on the Tasks left navigation item)']
upd('PR-D-34', 'old Q139: absence of the New pill beside a new window title checked, with the title itself as the control',
    'REVIEW-DECISIONS OQ-34, IT-125; design canvas note 12')

# ---------------------------------------------------------------- 13. old Q141: PR-S6-40 "Receive into bin" label
c = D.get('PR-S6-40')
assert c['expected'][2]['results'] == ['The "PR-S6-40 Filter" line has a bin choice reading "PR-S6-40 Bin A".']
c['expected'][2]['results'] = ['The "PR-S6-40 Filter" line has a second row labelled "Receive into bin" with a bin choice reading "PR-S6-40 Bin A".']
c['steps'][3] = 'Choose "PR-S6-40 Bin B" in "Receive into bin".'
c['basis'] = c['basis'] + ['Design master Receive Parts bin row "Receive into bin" (Main.dc.html 197)']
upd('PR-S6-40', 'old Q141: the bin choice\'s label "Receive into bin" from the design added (behaviour already covered by S6-R4)',
    'PRD v146 S6-R4; design Main.dc.html 197')

# ---------------------------------------------------------------- 3. old Q23: design cases PR-D-88 … PR-D-96
DROLE = 'Sign in as a user whose role has "Vendor and order management › Create & Edit", "Work orders › View" and "See Financial Data" at the location.'
ONE = 'Work at one location for every step of this test.'
W1440 = 'Use a desktop browser window 1440 pixels wide, at 100% browser zoom.'
DF = 'PO and Receiving > Design — how it looks'
new_d = [
 {'key': 'PR-D-88', 'title': 'Design: A Destination search with no match says No work orders match',
  'preconditions': [DROLE, ONE, W1440],
  'steps': ['Click "Tasks" under "Supply Chain" in the Parts left navigation.', 'Click the blue "Add Part" button in the toolbar.', 'Type "PR-D-88 no such job" in Destination.'],
  'expected': E(['Tasks opens on the "Requested" tab.'], ['The add-part row opens with the cursor in Destination.'],
                ['The list under Destination reads "No work orders match." in grey text.', 'No work order or part sale is listed.']),
  'refs': 'SV-13715 (S1-R48)', 'basis': ['S1-R48', 'Design master Main.dc.html 125 "No work orders match."'], 'pictures': [SH + 'flow1-1-16-add-part-one-row-destination-first-inventory-pinned-at-the-t.png']},
 {'key': 'PR-D-89', 'title': 'Design: Approving a line with no parts says No parts to order',
  'preconditions': ['Sign in as a user whose role has "Work orders › View" and "Work orders › Create & Edit" at the location.', ONE, W1440,
                    'Make sure Settings → Work Orders → "Require Ordering Parts" is on.',
                    'Have a work order created for this test for customer "PR-D-89 Customer" with one line, "PR-D-89 Labor", that has no parts and was saved with "Line Approved" unchecked.'],
  'steps': ['Open the work order for "PR-D-89 Customer".', 'Click "Approve" on the line "PR-D-89 Labor".'],
  'expected': E(['The line "PR-D-89 Labor" shows "Approve" and "Decline".'], ['A message on the work order reads "Line 1 approved. No parts to order."']),
  'refs': 'SV-13715 (S1-R15)', 'basis': ['S1-R15', 'Design master Main.dc.html 2527 (wrMoved: "No parts to order.")', 'Design board 10.5'], 'pictures': [SH + 'flow10-10-5-work-order-s2-1042-a-line-waiting-for-authorization-shows-ap.png']},
 {'key': 'PR-D-90', 'title': 'Design: With ordering off, approving a line says No parts to receive',
  'preconditions': ['Sign in as a user whose role has "Work orders › View" and "Work orders › Create & Edit" at the location.', ONE, W1440,
                    'Make sure Settings → Work Orders → "Require Ordering Parts" is off.',
                    'Have a work order created for this test for customer "PR-D-90 Customer" with one line, "PR-D-90 Labor", that has no parts and was saved with "Line Approved" unchecked.'],
  'steps': ['Open the work order for "PR-D-90 Customer".', 'Click "Approve" on the line "PR-D-90 Labor".'],
  'expected': E(['The line "PR-D-90 Labor" shows "Approve" and "Decline".'], ['A message on the work order reads "Line 1 approved. No parts to receive."']),
  'refs': 'SV-13715 (S1-R15)', 'basis': ['S1-R15', 'Design master Main.dc.html 2527 (wrMoved: "No parts to receive.")'], 'pictures': [SH + 'flow10-10-5-work-order-s2-1042-a-line-waiting-for-authorization-shows-ap.png']},
 {'key': 'PR-D-91', 'title': 'Design: A bulk receive page with nothing left to receive says so',
  'preconditions': ['Sign in as a user whose role has "Vendor and order management › Create & Edit" and "See Financial Data" at the location.', ONE, W1440,
                    'Have a vendor created for this test, "PR-D-91 Vendor".',
                    'Have an inventory PO created for this test for "PR-D-91 Vendor" with one line "PR-D-91 Filter" (part number PR-D-91-FLT, quantity 1, cost $10.00), placed and not received.'],
  'steps': ['Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.', 'Tick the PO holding "PR-D-91 Filter".',
            'In a second browser tab, open the same PO.', 'In the second tab, click "Receive".', 'In the second tab, type "PR-D-91-INV" in "Vendor Invoice #".',
            'In the second tab, click "Receive Parts (1)".', 'Go back to the first tab.', 'Click "Receive Selected".'],
  'expected': E(['The Purchase Orders list opens with the PO listed.'], ['The bar reads "1 selected" and "Receive Selected" shows.'],
                ['The PO page opens in the second tab.'], ['The receive window opens with "PR-D-91 Filter" ticked.'],
                ['"Vendor Invoice #" reads "PR-D-91-INV".'], ['The receipt is saved.'],
                ['The first tab still shows the Purchase Orders list with the PO ticked.'],
                ['The bulk receive page opens and reads "Nothing left to receive on the selected purchase orders." where the parts would be.']),
  'refs': 'SV-13728 (S15-R26) SV-13719 (S6-R25)', 'basis': ['S15-R26', 'S6-R25', 'Design master Main.dc.html 405'], 'pictures': [SH + 'flow9-9-5-bulk-receive-page-as-updated-this-year-sv-14242-vendor-cards.png']},
 {'key': 'PR-D-92', 'title': "Design: A carrier invoice's page says it has no delivery items yet",
  'preconditions': ['Sign in as a user whose role has "Vendor and order management › Create & Edit" and "See Financial Data" at the location.', ONE, W1440,
                    'Have a vendor created for this test, "PR-D-92 Freight Co".'],
  'steps': ['Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.', 'Click "Record Carrier Invoice".', 'Choose "PR-D-92 Freight Co" in "Carrier".',
            'Type "PR-D-92-CI" in the invoice number box.', 'Type 25.00 in the subtotal box.', 'Click "Save Carrier Invoice".', 'Open "PR-D-92-CI" from the list.'],
  'expected': E(['The Vendor Invoices list opens.'], ['The "Record Carrier Invoice" box opens with "Carrier" empty.'], ['"Carrier" reads "PR-D-92 Freight Co".'],
                ['The invoice number reads "PR-D-92-CI".'], ['The subtotal reads 25.00.'], ['The box closes and "PR-D-92-CI" is listed for "PR-D-92 Freight Co".'],
                ['The vendor invoice page opens and its "Delivery items" table reads "This invoice has no delivery items yet."']),
  'refs': 'SV-13723 (S10-R3 S10-R26)', 'basis': ['S10-R3', 'S10-R26', 'Design master Main.dc.html 2726'], 'pictures': [SH + 'flow18-18-9-after-save-carrier-invoice-an-ordinary-vendor-invoice-for-th.png']},
 {'key': 'PR-D-93', 'title': 'Design: The Carrier box with no match says No vendors match',
  'preconditions': ['Sign in as a user whose role has "Vendor and order management › Create & Edit" and "See Financial Data" at the location.', ONE, W1440],
  'steps': ['Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.', 'Click "Record Carrier Invoice".', 'Type "PR-D-93 no such vendor" in "Carrier".'],
  'expected': E(['The Vendor Invoices list opens.'], ['The "Record Carrier Invoice" box opens with the cursor in "Carrier".'],
                ['The list under "Carrier" reads "No vendors match." in grey text.', 'No vendor is listed.']),
  'refs': 'SV-13723 (S10-R26)', 'basis': ['S10-R26', 'Design master Main.dc.html 238'], 'pictures': [SH + 'flow18-18-7-the-carrier-box-searches-the-whole-vendor-list.png']},
 {'key': 'PR-D-94', 'title': 'Design: Looking up an unknown number at another location says No part found',
  'preconditions': ['Sign in as a user who works at two locations and whose role has "Part Library and Inventory › Create & Edit" at both.', 'Work at the first location.', W1440],
  'steps': ['Click "Inventory" in the Parts left navigation.', 'Open "Look up a part at another location".', 'Type "PR-D-94-NONE" in its part number box.'],
  'expected': E(['The Inventory list shows.'], ['"Look up a part at another location" opens with a part number box and a location choice.'],
                ['Under the box it reads "No part found for PR-D-94-NONE. No link is created by searching."', 'No result table shows.']),
  'refs': 'SV-13727 (S14-R7 S14-E2)', 'basis': ['S14-R7', 'S14-E2', 'Design master Main.dc.html 2356', 'Design board 12.6'], 'pictures': [SH + 'flow12-12-6-look-up-at-another-location-found-by-either-number-stock-sta.png']},
 {'key': 'PR-D-95', 'title': 'Design: Adding a part to a work order on Tasks says where it went',
  'preconditions': [DROLE, ONE, W1440, 'Make sure Settings → Work Orders → "Require Ordering Parts" is on.', 'Have a vendor created for this test, "PR-D-95 Vendor".',
                    'Have a work order created for this test for customer "PR-D-95 Customer" with one approved line and no parts. Note its number.'],
  'steps': ['Click "Tasks" under "Supply Chain" in the Parts left navigation.', 'Click the blue "Add Part" button in the toolbar.', 'Type "PR-D-95 Customer" in Destination.',
            'Click the work order for "PR-D-95 Customer" in the list.', 'Type "PR-D-95-WB" in Part number.', 'Type "PR-D-95 Wiper blade" in Description.',
            'Type 1 in Quantity.', 'Choose "PR-D-95 Vendor" in Vendor.', 'Click "Add Part" on the row.'],
  'expected': E(['Tasks opens on the "Requested" tab.'], ['The add-part row opens with the cursor in Destination.'], ['The work order for "PR-D-95 Customer" is listed.'],
                ['Destination shows the noted work order.'], ['Part number reads "PR-D-95-WB".'], ['Description reads "PR-D-95 Wiper blade".'], ['Quantity reads 1.'],
                ['Vendor reads "PR-D-95 Vendor".'],
                ['A message reads "Added PR-D-95 Wiper blade to [the noted work order number], line 1. It is in Auth To Order."',
                 'The "Auth To Order" tab is selected and "PR-D-95 Wiper blade" shows under the work order.']),
  'refs': 'SV-13715 (S1-R48 S1-R20)', 'basis': ['S1-R48', 'S1-R20', 'Design board 1.10 message; master Main.dc.html (notice "Added … It is in …")'], 'pictures': [SH + 'flow1-1-10-after-the-sell-price-is-entered-and-saved-the-part-moves-to-.png']},
 {'key': 'PR-D-96', 'title': 'Design: A failed Tasks refresh says the parts below were not refreshed',
  'preconditions': ['Sign in as a user whose role has "Vendor and order management › View" at the location.', ONE, W1440,
                    'Have a work order created for this test for customer "PR-D-96 Customer" with one line, not approved, holding the vendor part "PR-D-96 Hose" with no sell price, so it shows on the "Requested" tab.'],
  'steps': ['Click "Tasks" under "Supply Chain" in the Parts left navigation.', 'Make the parts refresh fail.'],
  'expected': E(['Tasks opens on the "Requested" tab with "PR-D-96 Hose" listed.'],
                ['A red box titled "Parts could not be loaded." shows, with the text "The parts below were not refreshed." and a "Try Again" button.',
                 '"PR-D-96 Hose" stays on screen under the box, shown the way the product owner decides (question 114).']),
  'automation': 'AUTOMATION: HOLD - waiting on the PO (question 114); a loading failure cannot be caused from the screens', 'held': True, 'hold_reason': 'question 114',
  'refs': 'SV-13715 (S1-R8 S1-R12)', 'basis': ['S1-R8', 'S1-R12', 'Design master Main.dc.html 122'], 'pictures': []},
]
for d in new_d:
    d['folder_path'] = DF; d.setdefault('automation', AUTO_NEW)
    D.add(d); LOG.append({'key': d['key'], 'op': 'create', 'why': 'old Q23 / register row D-29: design text with no case', 'source': '; '.join(d['basis'])})

D.save()
json.dump(LOG, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'GAP-FIX-LOG.json'), 'w'), indent=1, ensure_ascii=False)
print('done', len(LOG), 'entries;', sum(1 for x in LOG if x['op'] == 'create'), 'new;', sum(1 for x in LOG if x['op'] == 'update'), 'updated')
