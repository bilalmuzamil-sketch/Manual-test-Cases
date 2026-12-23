# QA lead, 23 Dec 2026: "Yes to all, go with your recommendations". Results of the on-hold tests we ran for the tester (run 70), the retirement of C10005574, C10007815 to the dated "Not Available" folder (Retest), C10005595 back to its story's folder. Fence with tms_results_guard.py. Usage: results_sixteen.py <record.json>
import json, sys, re, os; REC = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); rec = json.load(open(REC)) if os.path.exists(REC) else {}; save = lambda: json.dump(rec, open(REC, 'w'), indent=1); H = 'Run for the tester in the test browser on QA site sv13430, v26.50.4-8e20e02, 12/23/2026, on our own test records.\nSeen: '
PASS = {
 10005550: 'saving an address on Counter Sale is refused with "Counter Sale has no saved Ship To addresses. Type a one-off Ship To on the document instead." and it still has none.',
 10005596: 'each incomplete address is refused with its own message, word for word.',
 10005605: 'a person with the Sales Representative role is refused with "You need permission to change a work order\'s tax to set the tax on a Ship To."',
 10005678: 'refused with "Access denied" and no address added. The role we used had neither "Customers → Create & Edit" nor "Schedule → Create & Edit". With "Schedule → Create & Edit" in the role the address IS accepted (that right carries customer editing in this app).',
 10005551: 'when the save fails an error message shows, Edit Customer stays open and the new address is not kept.',
 10005564: 'when the save fails an error message shows, the Ship To window stays open and the document is unchanged.',
 10005635: 'when the save fails an error message shows and the Ship To field keeps its earlier value.',
 10005676: 'when the save fails an error message shows, the asset window stays open and the new address is not kept.',
 10005658: 'with the suggestions failing to load nothing shows under Name, the typed text stays and the address can be saved. The same three letters list five addresses when the suggestions load.',
 10007825: 'Continue waited until the Ship To change had saved (48.2 seconds); one invoice was asked for only after that (48.8 seconds) and carries the new Ship To and its tax.',
 10007826: 'save failed: "Invoice not created. The Ship To change could not be saved." No connection: "Invoice not created. The Ship To change is waiting for a connection." No invoice was made in either case.',
 10005677: 'pointing the asset at another customer\'s address is refused with "Choose one of this customer\'s saved Ship To addresses, or This customer."',
 10005771: 'the invoice with a Ship To that QuickBooks refused is listed in Reports → QB Unexported with its reason, and the invoice itself keeps its Ship To.',
 10005779: 'the invoice data the customer portal reads holds the Ship To: name, address, city, province, postal code, country and phone.'}
items = {i['case_id']: i for i in t.get_all('/runs/70/items')}
def result(c, st, com):
    r = rec.setdefault(str(c), {}); case = t.case(c); assert case['created_by'] == 4 and case['automation_status'] != 3
    if 'result' not in r: code, d = t.call('POST', f"/run-items/{items[c]['id']}/results", {'status': st, 'comment': com}); assert code in (200, 201), (code, d); r['result'] = [st, code]; save()
def move(c, sec):
    r = rec.setdefault(str(c), {}); f = t.case(c)['section_id']
    if f != sec: r['from'] = f; code, d = t.move_case(c, sec); r['move'] = [sec, code]; save()
for c, s in PASS.items(): result(c, 1, H + s)
result(10007815, 4, 'Retest - not available on the build yet (QA site sv13430, v26.50.4-8e20e02, checked 12/23/2026).\nMissing: the gray hint under Taxes when a document already used the tax on the same street too (it shows only for another street). Waiting for the version Dipesh pushed on 12/23/2026.\nTo do: run this test again when it arrives.'); move(10007815, 10000259)
result(10005574, 6, "Retired (Skipped) on the QA lead's decision, 23 Dec 2026: every country in the app's list has a State/Province list, so this test can never run as written."); move(10005574, 10000260)
e = t.case(10005574)['expected']
if 'retired' not in e: x, n = re.subn(r'<p>AUTOMATION: [^<]*</p>\s*$', '<p>AUTOMATION: HOLD - retired on 12/23/2026 (QA lead): every country in the app&#039;s list has a State/Province list, so this can never show</p>', e); assert n == 1; print('marker', t.update_case(10005574, {'expected': x})[0])
move(10005595, 10000173)
now = {i['case_id']: i for i in t.get_all('/runs/70/items')}; print(len(now), {c: (now[int(c)]['current_status'], now[int(c)]['section_id'], t.case(int(c))['section_id']) for c in rec})
