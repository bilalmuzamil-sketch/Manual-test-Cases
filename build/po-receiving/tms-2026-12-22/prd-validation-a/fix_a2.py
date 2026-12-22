"""Rule 134 hand read of the part-A cases: one action per step, no unneeded step, labels as in sibling cases."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(H + '/../coverage-gap-fixes'))
from draftlib import Drafts, check, E
D = Drafts()
c = D.get('PR-INV-099')
assert c['steps'][5].startswith('Click "Purchase Orders"'); del c['steps'][5]; del c['expected'][5]
for i, b in enumerate(c['expected']): b['step'] = i + 1
c['preconditions'][0] = c['preconditions'][0].replace(' Note your own name as shown in ShopView.', '')
check(c)
c = D.get('PR-S16-38')
assert c['steps'][7] == 'As the test user, confirm in the open confirmation.'
c['steps'][7] = 'As the test user, click "Delete PO" in the open confirmation.'; check(c)
c = D.get('PR-S16-39')
c['steps'] = ['As the test user, open the PO for "PR-S16-39 Vendor" from Supply Chain › Purchase Orders.', 'In the admin browser, open Settings → Roles & Permissions.',
              'Click the pencil on "PR-S16-39 Role".', 'Untick "Delete" under "Vendor and order management".', 'Save the role.',
              'As the test user, without reloading the PO, click "Remove Item" on the "PR-S16-39 Relay" line.',
              'If a confirmation opens, confirm it (skip this step if none opens).']
c['expected'] = E(['PO detail opens with both lines and "Remove Item" on each.'], ['The Roles & Permissions list shows "PR-S16-39 Role".'], ['Edit Role opens for "PR-S16-39 Role".'],
                  ['"Delete" under "Vendor and order management" is unticked.'], ['The role saves.'], ['The removal starts, or a confirmation opens.'],
                  ['The message "You do not have permission to perform this action." shows.', 'After a reload, "PR-S16-39 Relay" is still on the PO.'])
check(c)
for k in ('PR-S5-65', 'PR-S5-66'):
    c = D.get(k); i = c['steps'].index('Delete the work order.')
    c['steps'][i:i + 1] = ['Open the work order\'s ⋮ menu.', 'Click "Delete".', 'Confirm the deletion with "Delete".']
    del_res = c['expected'][i]['results']
    ex = [b['results'] for b in c['expected']]
    ex[i:i + 1] = [['The menu opens and shows "Delete".'], ['A plain confirmation asks whether to delete the work order.'], del_res]
    c['expected'] = [{'step': n + 1, 'results': r} for n, r in enumerate(ex)]; check(c)
D.save(); print('ok')
