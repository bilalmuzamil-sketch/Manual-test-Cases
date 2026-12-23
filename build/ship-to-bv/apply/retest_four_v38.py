# QA lead, 23 Dec 2026: "Yes, move those four and mark them Retest". Four v38 tests wait for Dipesh's next version: folder 10000259, Retest in run 70. Text unchanged. Fence with tms_results_guard.py.
import sys, os; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); N = {i['case_id']: i for i in t.get_all('/runs/70/items')}
W = {10007910: 'the "Invoice not created" message when Create Invoice is clicked with no internet, on a work order', 10007911: 'the "Invoice not created" message when Create Invoice is clicked with no internet, on a part sale',
     10007914: 'the gray "Used before" line hiding while it names the tax that is picked now, in Add Address', 10007915: 'the gray "Used before" line hiding while it names the tax that is picked now, in Edit Address'}
for c, w in W.items():
    k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3, c; i = N[c]
    if i['current_status'] == 3: r = t.call('POST', f"/run-items/{i['id']}/results", {'status': 4, 'comment': f'Retest - waiting for the next build on QA site sv13430 (the site has v26.52.0-4188232).\nNeeds: {w} (requirements version 38, 12/23/2026).\nNot run yet. To do: run this test when that build arrives.'})[0]
    else: r = 'left alone, status %s' % i['current_status']
    m = t.move_case(c, 10000259)[0] if k['section_id'] != 10000259 else 'already there'; print(c, 'result', r, 'move', m, 'from', k['section_id'])
N = {i['case_id']: i for i in t.get_all('/runs/70/items')}
for c in W: print(c, 'now status', N[c]['current_status'], 'section', t.case(c)['section_id'], N[c]['section_name'])
