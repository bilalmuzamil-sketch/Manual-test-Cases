"""fixmarksA.py — 10 Dec 2026, Bill To run 62 Design group A: set the marks on each picture to the verdict (good = matches, bad = differs),
from the measured boxes (2x pixels). Then: python3 annotate.py <items>."""
import json
R = '/home/user/Manual-test-Cases/build/bill-to/run62/ev/'
def put(item, n, marks, title=None):
    p = R + f'{item}/marks.json'; M = json.load(open(p)); m = [x for x in M if x['n'] == n][0]
    m['marks'] = [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]
    if title: m['title'] = title
    json.dump(M, open(p, 'w'), indent=1)
def new(item, shots):
    json.dump([{'n': n, 'file': R + f'{item}/{f}', 'tag': f.split('-', 2)[2][:-4], 'title': t, 'marks': [{'b': b, 'kind': k, 'text': x} for b, k, x in mk]} for n, f, t, mk in shots], open(R + f'{item}/marks.json', 'w'), indent=1)
put(296872, 1, [([882, 916, 1116, 80], 'good', 'Bill Invoices To: This Customer, full width, down arrow'), ([882, 790, 1116, 112], 'good', 'Credit Terms and Credit Limit directly above'), ([882, 1028, 1020, 80], 'good', 'Sales Representative directly below; no help line'), ([850, 436, 1148, 112], 'good', 'Address 1 with +, no Address 2')])
put(296873, 3, [([881, 16, 1116, 96], 'good', 'First: ZZ Lone Star Fleet Services (this customer), blue on light blue'), ([881, 112, 1116, 384], 'good', 'Then other customers A to Z, black on white'), ([883, 916, 1114, 80], 'bad', 'The list opens ABOVE this field, over the fields above it (test and design picture - under the field)')])
put(296875, 1, [([882, 1060, 1116, 80], 'good', 'Bill Invoices To: BT-D-4 Payer, under Credit Limit, above Sales Representative'), ([882, 1148, 1116, 40], 'bad', 'Help line text is right, but it is black (design picture - small grey text)'), ([882, 580, 1116, 112], 'good', 'Address 2: Apt. 891 with x')])
put(296875, 2, [([978, 1060, 1116, 80], 'good', 'Field and x in place, nothing overlaps'), ([978, 1148, 1116, 40], 'good', 'Help line on one line, nothing wraps')])
put(296876, 2, [([882, 16, 1116, 96], 'good', 'First: BT-D-5 Branch (this customer)'), ([882, 112, 1116, 96], 'good', 'BT-D-5 Payer highlighted blue on light blue; listed second because it is outside the first 50 A to Z (PRD v28 S3-R3), not at the top')], 'Bill Invoices To list opened')
put(296876, 3, [([882, 16, 1116, 96], 'good', '(this customer) stays first'), ([882, 112, 1116, 784], 'good', 'Then the BT-D customers A to Z')], 'After typing BT-D')
put(296878, 1, [([94, 655, 392, 42], 'bad', 'Bold label Bill Invoices To - sits under Credit limit, above Sales Representative (design - under IBS), SV-14072'), ([94, 697, 163, 39], 'good', 'BT-D-7 Payer under the label'), ([275, 697, 92, 39], 'good', 'Blue Change beside the name (PRD S1-R2 - beside the name)'), ([94, 962, 392, 84], 'bad', 'IBS - the design puts Bill Invoices To here')])
put(296878, 2, [([94, 655, 424, 84], 'good', 'Same layout as at 1440, nothing overlaps')])
put(296880, 1, [([850, 761, 1148, 110], 'bad', 'Help line text is right, but it is black (design picture - grey)'), ([850, 872, 1148, 112], 'good', 'One full-width field: Bill Invoices To, BT-D-9 Payer, down arrow'), ([1876, 1032, 122, 71], 'good', 'Blue Save, bottom right')])
put(296881, 1, [([100, 1000, 380, 80], 'good', 'Three counters on one row: Contacts, Assets, Pays for'), ([364, 1012, 96, 38], 'bad', 'Pays for reads 1 but it is black like the others (design picture - blue)')])
put(296883, 1, [([882, 730, 700, 56], 'good', 'Title BT-D-12 Payer pays for, x at top right'), ([882, 830, 1100, 44], 'bad', 'Line text is right, but it is black (design picture - grey)'), ([914, 904, 1052, 39], 'bad', 'BT-D-12 Branch is an underlined blue link, but not in a bulleted list (design - bullet)'), ([1857, 1004, 131, 71], 'bad', 'Close is blue (design picture - grey)')])
new(296884, [(1, 'Screenshot-1-new-customer.png', 'New Customer as a user without AP/AR access', [([882, 786, 1116, 192], 'good', 'No Bill Invoices To - the Country row is followed directly by Sales Representative, no gap')])])
new(296885, [(1, 'Screenshot-1-card.png', 'BT-D-14 Branch card, user without AP/AR access', [([94, 462, 220, 38], 'bad', 'Bill Invoices To sits above Sales Representative (design - under IBS), SV-14072'), ([94, 502, 240, 40], 'good', 'BT-D-14 Payer, with no Change'), ([94, 770, 200, 60], 'bad', 'IBS - the design puts Bill Invoices To here')]),
             (2, 'Screenshot-2-edit.png', 'Edit Customer, user without AP/AR access', [([850, 668, 1148, 224], 'good', 'No Bill Invoices To field and no help line - Country row, then Sales Representative')])])
put(296886, 1, [([54, 604, 672, 42], 'bad', 'Bold Bill Invoices To - sits above Sales Representative (design - under IBS), SV-14072'), ([54, 646, 178, 39], 'good', 'BT-D-15 Payer and blue Change on one line'), ([54, 918, 672, 80], 'bad', 'IBS - the design puts Bill Invoices To here')])
put(296887, 1, [([54, 604, 672, 42], 'bad', 'Bill Invoices To - sits above Sales Representative (design - under IBS), SV-14072'), ([54, 646, 251, 39], 'good', 'BT-D-16 Head Office and Change on one line'), ([54, 918, 672, 80], 'bad', 'IBS - the design puts Bill Invoices To here'), ([557, 1057, 96, 39], 'bad', 'Pays for reads 1 but it is black (design picture - blue)')])
print('ok')
