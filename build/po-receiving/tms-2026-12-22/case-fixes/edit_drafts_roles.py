"""Phase B drafts: correct the roles (ShopView develop 9bacf397: Parts tab = Order parts + See Financial Data, WorkOrderTabs.vue:30-36;
Finance tab = Invoicing and payments view + See Financial Data, :108-110; Pick = Pick parts, PartRequestActionButton.vue:74-81; Part History =
View History Logs) and move PR-S18-26 to the 21-character legacy number staging accepts. ALL-DRAFTS and the worker files kept identical."""
import json, os
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
R = {
 'PR-INV-003-2': [("'Vendor and order management → View' and 'Vendor and order management → Create & Edit'.",
                   "'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'View History Logs'.")],
 'PR-INV-040-3': [("'Work orders → Receive later' and 'Vendor and order management → View'.",
                   "'Work orders → Receive later', 'Vendor and order management → View' and 'See Financial Data'.")],
 'PR-INV-041-4': [("'Vendor and order management → View' and 'Invoicing and payments → Create & Edit', but not",
                   "'Vendor and order management → View', 'Invoicing and payments → View', 'Invoicing and payments → Create & Edit' and 'See Financial Data', but not"),
                  ('Have a work order created for this test for the customer "PR-INV-41d Customer", with',
                   'Have a work order created for this test for the customer "PR-INV-41d Customer" (the customer and its contact set on the work order), with')],
 'PR-INV-095': [("'Vendor and order management → View' and 'Vendor and order management → Create & Edit'.",
                 "'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.")],
 'PR-INV-094': [("'Work order lines → Create & Edit' and 'See Financial Data'.",
                 "'Work order lines → Create & Edit', 'Work orders → Pick parts' and 'See Financial Data'.")],
 'PR-S18-26': [("Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at this location.",
                "Sign in as Admin Shopview, the user who received the vendor invoice below before the release (a role with at least 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at this location)."),
               ('with "Vendor Invoice #" "PRS18-26-LEGACY-LONG-NUMBER-01", let it post',
                'with "Vendor Invoice #" "PRS18-26-LEGACY-LONG1" (21 characters, the longest number staging accepts before the release), let it post'),
               ('Open vendor invoice "PRS18-26-LEGACY-LONG-NUMBER-01".', 'Open vendor invoice "PRS18-26-LEGACY-LONG1".')],
}
def fix(c):
    k = c['key']
    for old, new in R[k]:
        hit = 0
        for f in ('preconditions', 'steps'):
            for i, x in enumerate(c[f]):
                if old in x: c[f][i] = x.replace(old, new); hit += 1
        assert hit == 1, (k, old[:50], hit)
    if k == 'PR-INV-040-3':
        assert c['steps'][0] == 'Open the work order.' and len(c['steps']) == 2
        c['steps'] = ['Open the work order.', 'Click the "Parts" tab.', 'Put the attached "before" screenshots side by side with the screen.']
        c['expected'] = [{'step': 1, 'results': ['The work order opens.']},
                         {'step': 2, 'results': ['The Parts tab opens and lists "PR-INV-40c Pump".']},
                         {'step': 3, 'results': ['The "Receive" control on the "PR-INV-40c Pump" row, with or without an arrow and "Receive Later", matches the "before" screenshot of the Parts tab.']}]
n = 0
for f in sorted(os.listdir(P + '/drafts')):
    if not (f.startswith('DRAFTS-W') or f.startswith('ALL-DRAFTS')) or not f.endswith('.json'): continue
    d = json.load(open(P + '/drafts/' + f)); L = d if isinstance(d, list) else d['cases']; m = 0
    for c in L:
        if c.get('key') in R: fix(c); m += 1
    if m: json.dump(d, open(P + '/drafts/' + f, 'w'), indent=1, ensure_ascii=False); print(f, m); n += m
assert n == 12, n
