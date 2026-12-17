"""Ship To currency check, 17 Dec 2026: bring 10 cases up to PRD v28 and design version 1797517748-0a6c, and add 1 new case.
QA lead, 17 Dec 2026: "Just the 11 (Recommended)"; state check "Requirements only (Recommended)".
PRD v27 S2-R2: "Change" on its own line under the address, on a computer and on a phone.
PRD v28 S1-N2: on Counter Sale, Edit Customer shows no Ship To field; Counter Sale keeps no saved addresses.
Every changed case is rewritten top to bottom (Rule 134); 10005628 and 10005850 were re-read top to bottom and need no change
(the suite carries no quotes block, the behaviour they check is unchanged, and their pictures are unchanged) so they are not written.
Dry run by default; APPLY=1 writes (Rule 142 snapshots before and after are taken outside this script)."""
import json, os, sys, html
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.environ.get('APPLY') == '1'
BLOBS = os.path.join(HERE, '..', 'design-2026-12-17', 'blobs')
PICS = {  # key: (local file, name in TMS)
 'CTR': ('d50e9940c1ed5e3bd8899e6b83bc7e5c.png', 'st-p02-customer-counter-1-new-2026-12-17.png'),
 'PAGE': ('415884240cdec4bbe42f05e8ae41a876.png', 'st-p02-customer-page-2-after-2026-12-17.png'),
 'CH1': ('8323abca09e03fc692bddec04f8c3621.png', 'st-p02-customer-change-1-new-2026-12-17.png'),
 'CH2': ('31f7ef817344141b0ae29107e8cc2409.png', 'st-p02-customer-change-2-new-2026-12-17.png'),
}
OLDPIC = {'6238': 'st-p02-customer-page-1-before.png', '6343': 'st-p11-dark-window-1-dark.png', '6344': 'st-p11-dark-window-2-dark.png'}

def e(s):  # text as TMS stores it
    return html.escape(s, quote=False).replace('"', '&#34;').replace("'", '&#039;')
def ul(items): return '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ol>'
def pics(keys, att):
    out = '<p><strong>Attached pictures</strong></p>'
    for k in keys:
        if k in PICS: name, aid = PICS[k][1], att[k]
        else: name, aid = OLDPIC[k], k
        out += f'<p>{name}</p><p><img src="/api/v1/attachments/{aid}" alt="{name}" /></p>'
    return out
def exp(results, auto):
    out = ''
    for n, items in enumerate(results, 1):
        out += f'<p><strong>Step {n}:</strong></p>' + ul(items)
    return out + '<p></p><p>' + e(auto) + '</p>'

AUTO_NA = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026'
AUTO_NEW = 'AUTOMATION: Not available on Build to test Yet - Not yet checked against a build'
SIGN = "Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'."
SIGN_LOC = "Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit', at the test location."
W1440 = 'Use a desktop browser window 1440 pixels wide, at 100% zoom.'
TAXES = 'Make sure the organization has the taxes "GST" at 5% and "HST BC" at 12%, and that the test location\'s own tax is "GST" (5%).'

def bodies(att):
    B = {}
    B[10005549] = dict(
        title="Counter Sale's Edit Customer shows no Ship To field",
        pre=ul([SIGN, "Know which customer is the organization's Counter Sale customer."]) + pics(['CTR'], att),
        steps=ol(["Open the customer page of the Counter Sale customer.",
                  "Click the edit icon at the top right of the customer card.",
                  "Scroll to the bottom of the \"Edit Customer\" window."]),
        exp=exp([["The customer page opens."],
                 ["The \"Edit Customer\" window opens."],
                 ["No \"Ship To\" field shows anywhere in the window, neither greyed out nor reading \"This customer\"."]], AUTO_NA))
    B[10005809] = dict(
        title="Design: Counter Sale's Edit Customer has no Ship To field",
        pre=ul([SIGN_LOC, W1440, "Use the organization's Counter Sale customer.",
                "Open the attached picture " + PICS['CTR'][1] + " at 100% zoom beside the screen."]) + pics(['CTR'], att),
        steps=ol(["Open the customer page of the Counter Sale customer.",
                  "Click the edit icon at the top right of the customer card.",
                  "Scroll to the bottom of the \"Edit Customer\" window."]),
        exp=exp([["The customer page opens."],
                 ["The \"Edit Customer\" window opens with the fields in the same order as the attached picture: Name, Phone, Address 1, Address 2, City and ZIP/Postal Code, State/Province and Country, Credit Terms and Credit Limit, Sales Representative, Default Labor Rate, Default Shop Supplies with Min and Max, Notes, Website.",
                  "No \"Ship To\" field shows between any of these fields."],
                 ["No \"Ship To\" field shows below Website either, greyed out or otherwise."]], AUTO_NA))
    B[10005550] = dict(
        title="Saving a Ship To address on Counter Sale is refused",
        pre=ul([SIGN, "Know which customer is the organization's Counter Sale customer.",
                "This check needs a save request that the screens never send (Counter Sale's Edit Customer has no Ship To field)."]) + pics(['CTR'], att),
        steps=ol(["Send a request that saves a Ship To address on the Counter Sale customer."]),
        exp=exp([["The save is refused with \"Counter Sale has no saved Ship To addresses. Type a one-off Ship To on the document instead.\"",
                  "Counter Sale still has no saved Ship To addresses."]],
                'AUTOMATION: HOLD - the screen never sends this; only a request from outside the app reaches the refusal'))
    B[10005552] = dict(
        title="Customer page shows the default Ship To as one line with Change under it",
        pre=ul([SIGN, "Have a customer created for this test, \"ST-S2-1 Shop\", with a saved Ship To address \"ST-S2-1 Yard\" at 201 Lakeshore Road, Address 2 \"Gate 4\", Kelowna, British Columbia V1Y 3A1, set as its default Ship To."]) + pics(['PAGE'], att),
        steps=ol(["Open the customer page of \"ST-S2-1 Shop\"."]),
        exp=exp([["The left card shows \"Ship To\" with the address as one joined line, in this order: \"ST-S2-1 Yard\" · \"201 Lakeshore Road Gate 4\" · \"Kelowna\", the province and \"V1Y 3A1\".",
                  "If the line is longer than the card it wraps inside the card: nothing is cut off and no \"…\" appears.",
                  "\"Change\" shows on its own line under the address, not on the same line as any part of the address."]], AUTO_NA))
    B[10005801] = dict(
        title="Design: Customer page shows the default Ship To with Change on its own line",
        pre=ul([SIGN_LOC, W1440, "Have a customer created for this test, \"ST-D-1 Marine\", with a full Canadian address on file.",
                "Give \"ST-D-1 Marine\" this saved Ship To address (Edit Customer → Ship To → Add Address, then Save): \"ST-D-1 Penticton job site\" (2150 Dartmouth Drive, Penticton, British Columbia V2A 7W6, Taxes \"HST BC (12%)\"). Pick \"ST-D-1 Penticton job site\" in Edit Customer's Ship To field and save, so it is the default.",
                "Open the attached pictures st-p02-customer-page-1-before.png and " + PICS['PAGE'][1] + " at 100% zoom beside the screen."]) + pics(['6238', 'PAGE'], att),
        steps=ol(["Open the customer page of \"ST-D-1 Marine\".", "Resize the browser window to 1536 pixels wide."]),
        exp=exp([["After the IBS line the left card shows a bold label \"Ship To\", the same size and weight as the bold \"IBS\" label above it.",
                  "Under it the address reads \"ST-D-1 Penticton job site · 2150 Dartmouth Drive · Penticton, British Columbia V2A 7W6\", in that order, with \" · \" between the name, the street and the city part.",
                  "A blue \"Change\" link shows on its own line under the address, lined up with the left edge of the address, as in the attached picture.",
                  "The text stays inside the card: nothing runs over the Contacts and Assets counts below it."],
                 ["The address and \"Change\" keep the same order, \"Change\" is still on its own line under the address, and nothing in the card overlaps or is cut off."]], AUTO_NA))
    B[10005804] = dict(
        title="Design: Change opens the Ship To window with the help line above the field",
        pre=ul([SIGN_LOC, W1440, "Have a customer created for this test, \"ST-D-4 Marine\", with a full Canadian address on file.",
                "Give \"ST-D-4 Marine\" these saved Ship To addresses (Edit Customer → Ship To → Add Address, then Save): \"ST-D-4 Penticton job site\" (2150 Dartmouth Drive, Penticton, British Columbia V2A 7W6, Taxes \"HST BC (12%)\"); \"ST-D-4 Calgary Yard\" (7220 Fisher Street SE, Calgary, Alberta T2H 2H8, Taxes \"GST (5%)\"); \"ST-D-4 Kelowna Yard\" (1855 Kirschner Road, Kelowna, British Columbia V1Y 4N7, Contact Phone (250) 555-0142, Taxes \"HST BC (12%)\"). Pick \"ST-D-4 Penticton job site\" in Edit Customer's Ship To field and save, so it is the default.",
                TAXES,
                "Open the attached pictures " + PICS['CH1'][1] + " and " + PICS['CH2'][1] + " at 100% zoom beside the screen."]) + pics(['CH1', 'CH2'], att),
        steps=ol(["Open the customer page of \"ST-D-4 Marine\".", "Click \"Change\" under the Ship To address.", "Click the \"Ship To\" field in the window."]),
        exp=exp([["The card shows the Ship To address with \"Change\" on its own line under it."],
                 ["A window titled \"Ship To\" opens with a blue X at its top right.",
                  "Above the field a grey line reads \"New work orders and part sales for ST-D-4 Marine will ship to this address. Existing ones don't change.\"",
                  "The field is labelled \"Ship To\" and reads \"ST-D-4 Penticton job site\", with a down arrow at its right.",
                  "At the bottom right are a grey \"Cancel\" button and a blue \"Save\" button."],
                 ["A list opens under the field: first \"ST-D-4 Marine\" with grey \"This customer\" under it.",
                  "Then the saved addresses A to Z, each with a pencil icon at its right: \"ST-D-4 Calgary Yard\" with grey \"Calgary, AB · GST (5%)\", \"ST-D-4 Kelowna Yard\" with grey \"Kelowna, BC · HST BC (12%)\" and \"ST-D-4 Penticton job site\" with grey \"Penticton, BC · HST BC (12%)\".",
                  "\"ST-D-4 Penticton job site\" has a blue check mark at its left, blue text and a light-blue background.",
                  "A thin divider line, then \"+ Add Address\" as the last row."]], AUTO_NA))
    B[10005554] = dict(
        title="Change opens the Ship To window with its help line and Save",
        pre=ul([SIGN, "Have a customer created for this test, \"ST-S2-3 Shop\", with a saved Ship To address \"ST-S2-3 Yard\" at 203 Lakeshore Road, Kelowna, British Columbia V1Y 3A3, set as its default Ship To."]) + pics(['PAGE', 'CH1'], att),
        steps=ol(["Open the customer page of \"ST-S2-3 Shop\".", "Click \"Change\" under the Ship To address.", "Click the \"Ship To\" field."]),
        exp=exp([["The left card shows the \"Ship To\" address with \"Change\" on its own line under it."],
                 ["A window titled \"Ship To\" opens.",
                  "Above the field it reads \"New work orders and part sales for ST-S2-3 Shop will ship to this address. Existing ones don't change.\"",
                  "It has a \"Ship To\" field reading \"ST-S2-3 Yard\" and a \"Save\" button."],
                 ["The list is the same as in Edit Customer: \"ST-S2-3 Shop\" with \"This customer\", \"ST-S2-3 Yard\" with a check mark, then \"Add Address\"."]], AUTO_NA))
    B[10005872] = dict(
        title="Design: Add Address and the customer card are readable in dark mode",
        pre=ul(["Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit', at the test location.",
                W1440, TAXES, "Make sure the app is set to dark mode for your user.",
                "Have a customer created for this test, \"ST-D-72 Marine\", with a full Canadian address on file.",
                "Give \"ST-D-72 Marine\" this saved Ship To address (Edit Customer → Ship To → Add Address, then Save): \"ST-D-72 Penticton job site\" (2150 Dartmouth Drive, Penticton, British Columbia V2A 7W6, Taxes \"HST BC (12%)\"). Pick \"ST-D-72 Penticton job site\" in Edit Customer's Ship To field and save, so it is the default.",
                "Have a second customer created for this test, \"ST-D-72 Abbeyfield Harvesting\", with one saved Ship To address \"ST-D-72 Drop Ship Location\" (422 Macaw Avenue, Vancouver, British Columbia V6B 1A1, Taxes \"HST BC (12%)\").",
                "Open the attached pictures st-p11-dark-window-1-dark.png and st-p11-dark-window-2-dark.png at 100% zoom beside the screen. Use them for the dark colours only: st-p11-dark-window-2-dark.png still shows \"Change\" right after the address, and this test expects it on its own line under the address (Step 1)."]) + pics(['6343', '6344'], att),
        steps=ol(["Open the customer page of \"ST-D-72 Marine\".", "Click the edit icon at the top right of the customer card.",
                  "Click the \"Ship To\" field.", "Click \"Add Address\".", "Type \"abbeyfield\" in Name.",
                  "Click the row \"ST-D-72 Abbeyfield Harvesting · ST-D-72 Drop Ship Location\"."]),
        exp=exp([["The card shows \"Ship To\" and \"ST-D-72 Penticton job site · 2150 Dartmouth Drive · Penticton, British Columbia V2A 7W6\" in light text, with a blue \"Change\" on its own line under it."],
                 ["\"Edit Customer\" opens with dark fields."],
                 ["The Ship To list opens."],
                 ["\"Add Address\" opens."],
                 ["The \"FROM OTHER CUSTOMERS\" list opens, readable on its dark background."],
                 ["The grey line \"Copied from ST-D-72 Abbeyfield Harvesting. Edit anything; ST-D-72 Abbeyfield Harvesting won't change.\" shows under Name, with the first customer name in bold light grey, readable against the dark window.",
                  "Field labels and values are light and readable; \"Cancel\" grey, \"Save\" blue."]], AUTO_NA))
    return B

NEW = dict(
    section=10000172, refs='SV-13628 (S2-R2)',
    title="On a phone, Change shows on its own line under the Ship To address",
    pre=lambda att: ul([SIGN, "Use a phone, or a browser window 390 pixels wide.",
                        "Have a customer created for this test, \"ST-S2-12 Shop\", with a saved Ship To address \"ST-S2-12 Yard\" at 212 Lakeshore Road, Kelowna, British Columbia V1Y 3A4, set as its default Ship To."]) + pics(['PAGE'], att),
    steps=ol(["Open the customer page of \"ST-S2-12 Shop\".", "Tap \"Change\"."]),
    exp=exp([["The customer card shows \"Ship To\" with \"ST-S2-12 Yard · 212 Lakeshore Road · Kelowna, British Columbia V1Y 3A4\".",
              "\"Change\" shows on its own line under the address, not on the same line as any part of the address."],
             ["A window titled \"Ship To\" opens."]], AUTO_NEW))

live = {c['id']: c for c in json.load(open(os.path.join(HERE, 'tms-live-2026-12-17.json')))}
t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-17.jsonl'))
IDS = [10005549, 10005809, 10005550, 10005552, 10005801, 10005804, 10005554, 10005872]
stop = []
for cid in IDS:
    g = t.case(cid); g = g.get('data', g)
    if (g['version_no'], g['updated_by'], g['updated_at']) != (live[cid]['version_no'], live[cid]['updated_by'], live[cid]['updated_at']) or g['automation_status'] == 3 or g['created_by'] != 4:
        stop.append(cid)
if stop: sys.exit(f'STOP: changed since the 17 Dec read, automated or not ours: {stop}')
fake = {k: 'NEW-' + k for k in PICS}
drafts = {str(cid): {'fields': {'title': b['title'], 'custom_preconds': b['pre'], 'custom_steps': b['steps'], 'custom_expected': b['exp']}} for cid, b in bodies(fake).items()}
drafts['NEW-S2-R2-phone'] = {'fields': {'title': NEW['title'], 'custom_preconds': NEW['pre'](fake), 'custom_steps': NEW['steps'], 'custom_expected': NEW['exp']}}
os.makedirs(os.path.join(HERE, 'authoring'), exist_ok=True)
json.dump(drafts, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
for k, v in drafts.items(): assert len(v['fields']['title']) <= 80, (k, len(v['fields']['title']))
print('drafts written:', list(drafts))
if not APPLY: sys.exit('dry run: nothing written')
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools'); import tester_readiness_check as R; R.require(HERE)
att = {}
for k, (f, name) in PICS.items():
    with open(os.path.join(BLOBS, f), 'rb') as fh:
        rr = t.s.post(t.base + '/projects/1/case-images', files={'file': (name, fh, 'image/png')}, timeout=120)
    d = rr.json() if rr.content else {}; d = d.get('data', d); t.log('upload_case_image', name, rr.status_code, str(d.get('id')))
    if rr.status_code >= 300 or not d.get('id'): sys.exit(f'upload failed {name} {rr.status_code} {rr.text[:300]}')
    att[k] = d['id']
B = bodies(att); res = {'attachments': att, 'cases': {}}
U = lambda s: html.unescape(s or '')
for cid in IDS:
    c = live[cid]; b = B[cid]
    pay = case_payload(**{k: c[k] for k in ('template','steps_separated','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')},
                       title=b['title'], preconditions=b['pre'], steps=b['steps'], expected=b['exp'])
    code, _ = t.update_case(cid, pay)
    g = t.case(cid); g = g.get('data', g)
    diff = [f for f, want in (('title', b['title']), ('preconditions', b['pre']), ('steps', b['steps']), ('expected', b['exp']), ('refs', c['refs'])) if U(g.get(f)) != U(want)]
    t.log('verify', cid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff)); res['cases'][cid] = {'code': code, 'diff': diff, 'version': g['version_no']}
    print(cid, code, diff or 'OK', 'v', g['version_no'])
tpl = live[10005552]
pay = case_payload(**{k: tpl[k] for k in ('template','steps_separated','priority','is_deferred','type','automation_status','automation_type','test_layer')},
                   title=NEW['title'], preconditions=NEW['pre'](att), steps=NEW['steps'], expected=NEW['exp'], refs=NEW['refs'])
code, d = t.create_case(NEW['section'], pay); d = (d or {}).get('data', d) or {}
nid = d.get('id'); print('new case', code, nid); res['new'] = {'code': code, 'id': nid}
if nid:
    g = t.case(nid); g = g.get('data', g)
    diff = [f for f, want in (('title', NEW['title']), ('preconditions', NEW['pre'](att)), ('steps', NEW['steps']), ('expected', NEW['exp']), ('refs', NEW['refs'])) if U(g.get(f)) != U(want)]
    res['new']['diff'] = diff; t.log('verify', nid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff)); print('new verify', diff or 'OK')
json.dump(res, open(os.path.join(HERE, 'apply-result-2026-12-17.json'), 'w'), indent=1)
