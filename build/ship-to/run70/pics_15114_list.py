"""pics_15114_list.py — which cuts go into which numbered picture of the SV-15114 comment (page pixels, 1600 wide); used by pics_15114.py"""
import os
def SHEETS(pair):
    S = os.environ.get('STG') == '1'   # Staging's pages are a little different in height
    w = 'window'; PG = (0, 40, 1130, 960); own = lambda label, n, y: pair(label, n, w, [w], [(514, y, 1086, y + 50)])
    msg = lambda y: [(0, y, 460, y + 270), (1070, 905, 1530, 1000)]; one = lambda label, n, c, b: pair(label, n, c, b, b)
    return [
      ('the asset windows, right after Save', [own('Edit Asset, the customer\'s own address added as Ship To', 'c01-add-2-after-save', 574), own('New Asset, the same', 'c02-add-2-after-save', 603)]),
      ('a new work order for that asset ships to the own address, with its 12% tax', [one('Customer card and Financial Info of the new work order', 'c01-job-tax', (0, 70, 560, 960), [(28, 820, 276, 900)])]),
      ('the customer windows, right after Save', [own('Edit Customer, a saved address changed to the own address', 'c04-edit-2-after-save', 537), own('New Customer, the address typed above added as Ship To', 'c05-add-2-after-save', 516 if S else 526), own('The customer page\'s "Ship To" window, a saved address changed to the own address', 'c06-edit-2-after-save', 498)]),
      ('a saved address changed from a document that has another Ship To, right after Save', [pair('Work order with a one-off Ship To and a 12% tax', 'c08-edit-2-after-save', PG, [w], [(28, 84, 276, 148) if S else (28, 166, 276, 232), (28, 852, 276, 908)]), pair('Part sale, the same', 'c10-edit-2-after-save', PG, [w], [(28, 452, 276, 514), (28, 846, 276, 914)])]),
      ('open documents and duplicates', [pair('A work order ships to the address that is changed to the own address', 'c11-edit-2-after-save', w, [w], [w]), one('Edit Customer: a work order, an estimate and a part sale use the address', 'c31-open-prompt', w, [w]), one('A second address with the same street is refused, as before', 'c33-edit-own', w, [])]),
      ('here the question still shows', [one('Work order, a one-off address added', 'c12-once-2-question', w, [w]), one('Estimate, its one-off address changed', 'c16-keep-2-question', w, [w]), one('Part sale, its one-off address changed', 'c17-keep-2-question', w, [w])]),
      ('closed No Charge and Internal work orders, pointing at the Ship To and clicking it', [one('No Charge', 'c18-click', msg(600), []), one('Internal', 'c19-click', msg(600), [])]),
      ('closed work order on a phone and closed in another tab', [one('Tap at phone width, No Charge', 'c20-no-charge.tap', (0, 90, 390, 844), []), one('Closed in another tab, then another Ship To picked in the first tab (No Charge)', 'c21-tab1-refused', msg(480), [])]),
      ('after Reopen Work Order the Ship To is changed and stays changed', [('No Charge work order', ('after', 'c18-reopened', (0, 60, 800, 960), [(28, 648, 276, 716)]), ('after', 'c18-changed-again', (0, 60, 800, 960), [(28, 648, 276, 716)])), ('Internal work order', ('after', 'c19-reopened', (0, 60, 800, 960), [(28, 666, 276, 724)]), ('after', 'c19-changed-again', (0, 60, 800, 960), [(28, 666, 276, 724)]))], ('Right after Reopen Work Order', 'Another Ship To picked, page opened again')),
      ('invoiced and paid documents keep their message', [one('Invoiced work order', 'c23-click', msg(600), []), one('Paid part sale', 'c26-click', msg(420), [])]),
    ]
