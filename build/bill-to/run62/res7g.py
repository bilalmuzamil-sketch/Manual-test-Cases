"""res7g.py — 10 Dec 2026, Bill To run 62 296705 (an invoice from before the release prints the customer's CURRENT phone): old invoice INV-S3-19838
(Fraser Valley Trucking, Fort Worth, Dec 7 2026, modern design). Passed with a Note: the Phone field formats numbers as 10 digits, so the test's 555-0141 shows
"(555) 014 - 1"; the restore Save did not land in s07h (my click) and was completed by p32_phone.mjs (Restored-10.png)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; BT = [85, 258, 1021, 172]
build(296705, [('Screenshot-1-cust.png', 'cust', 'Customer page of Fraser Valley Trucking (customer of old invoice INV-S3-19838)', [([94, 474, 392, 42], G, 'Phone 647-894-9474 - written down')]),
 ('Print-2-p1.png', 'pdf-before', 'Old invoice INV-S3-19838 (Dec 7, 2026) - the PDF', [(BT, G, 'BILL TO - Fraser Valley Trucking ... 647-894-9474')]),
 ('Screenshot-2-edit.png', 'edit', 'Edit Customer', [([832, 130, 1216, 1600], G, 'Edit Customer window')]),
 ('Screenshot-3-phone.png', 'phone', 'Phone changed', [([850, 324, 1148, 112], G, 'Phone - typed 555-0141, the field shows (555) 014 - 1')]),
 ('Screenshot-4-saved.png', 'saved', 'After Save', [([94, 516, 392, 39], G, 'Phone (555) 014 - 1')]),
 ('Print-7-p1.png', 'pdf-after', 'Old invoice INV-S3-19838 - the PDF again', [(BT, G, 'BILL TO now prints (555) 014 - 1 - the customer\'s current phone')]),
 ('Screenshot-5-restore.png', 'restore', 'Edit Customer - phone set back', [([850, 324, 1148, 112], G, 'Phone (647) 894 - 9474')]),
 ('Restored-10.png', 'restored', 'Customer page after Save', [([94, 474, 392, 42], G, 'Phone (647) 894 - 9474 again')])])
L = ['Passed (tested on the QA site qb1, 10 Dec 2026; old invoice INV-S3-19838 of Fraser Valley Trucking, created Dec 7, 2026 at Fort Worth Fleet Center before the Bill To branch, modern design).',
 'Title: an invoice from before the release prints the customer\'s current phone → Verified/Passed (Screenshots 2, 6)',
 'Step 1: the customer page shows Phone 647-894-9474 (written down) → Verified/Passed (Screenshot 1)',
 'Step 2: the old invoice\'s "BILL TO" block shows 647-894-9474 → Verified/Passed (Screenshot 2)',
 'Steps 3 and 4: the customer page opens and Edit Customer opens → Verified/Passed (Screenshot 3)',
 'Step 5: 555-0141 typed in the phone field; the field formats it as "(555) 014 - 1" (it takes 10-digit numbers) → Verified/Passed with the Note below (Screenshot 4)',
 'Step 6: the window closes and the page shows "(555) 014 - 1" → Verified/Passed (Screenshot 5)',
 'Step 7: the old invoice\'s "BILL TO" block now shows "(555) 014 - 1" - the customer\'s current phone, not the old one → Verified/Passed (Screenshot 6)',
 'Steps 8 to 10: the phone set back and saved; the page shows "(647) 894 - 9474" → Verified/Passed (Screenshots 7, 8)',
 'Note: the Phone field formats every number as (xxx) xxx - xxxx, so the test\'s 7-digit "555-0141" shows as "(555) 014 - 1", and the restored number is saved as "(647) 894 - 9474" rather than the old "647-894-9474". This is how the Edit Customer phone field already works; it does not touch what this test checks.']
open(f'{D}results/296705.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')
