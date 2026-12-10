"""res8e.py — 10 Dec 2026, Bill To run 62 section 8: 296739 (legacy, Location B = South Dallas, Remit To "To this address" = no Remit To saved on
the invoice) — Remit Payment To prints ", ," instead of the shop's details on both invoices → Failed under SV-14079 (filed 10 Dec for Fort Worth)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
LCU = [110, 268, 324, 150]; LBT = [438, 268, 316, 150]; LRM = [815, 268, 262, 70]; LSOLO = [110, 268, 330, 150]; FIN = [996, 758, 1413, 33]
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G, B = 'good', 'bad'
build(296739, [('Screenshot-2-finance-1.png', 'finance1', 'Work order BT-S8-21-1 (South Dallas) - Finance tab, legacy design on', [(FIN, G, 'The invoice')]),
 ('Print-2-p1.png', 'pdf1', 'Work order BT-S8-21-1 (legacy) - the PDF the print icon opens', [(LCU, G, 'Customer - BT-S8-21 Customer, left'), (LBT, G, 'Bill To - BT-S8-21 Payer, centered'), (LRM, B, 'Remit Payment To - only ", ," - no shop name or address')]),
 ('Screenshot-3-finance-3.png', 'finance2', 'Work order BT-S8-21-2 (South Dallas, bills itself) - Finance tab', [(FIN, G, 'The invoice')]),
 ('Print-4-p1.png', 'pdf2', 'Work order BT-S8-21-2 (legacy, bills itself) - the PDF', [(LSOLO, G, 'Bill To - BT-S8-21 Solo, left; no Customer block'), (LRM, B, 'Remit Payment To - only ", ,"')]),
 ('Screenshot-1-design-Legacy.png', 'design', 'Settings > Settings, Invoice tab - Legacy invoice layout on', [([611, 960, 2160, 140], G, 'Legacy invoice layout - on')])])
L = ['**Failed at Step 2 (Screenshot 2) and Step 4 (Screenshot 4).** Tested on the QA site qb1, 10 Dec 2026; "Location B" = South Dallas Service Center, Remit To "To this address" (the app has no "none" choice); legacy design on (Screenshot 5).',
 'Title: legacy fills Remit Payment To with the shop\'s details when no Remit To is set → Failed (Screenshots 2, 4)',
 'Step 1: the Finance tab shows work order BT-S8-21-1\'s invoice → Verified/Passed (Screenshot 1)',
 '**Step 2: "Customer" (BT-S8-21 Customer, left) and "Bill To" (BT-S8-21 Payer, centered) print as expected, but "Remit Payment To" on the right holds only ", ," - not South Dallas Service Center\'s name and address → Failed (Screenshot 2)**',
 'Step 3: the Finance tab shows work order BT-S8-21-2\'s invoice → Verified/Passed (Screenshot 3)',
 '**Step 4: "Bill To" (BT-S8-21 Solo) is on the left with no Customer block, but "Remit Payment To" again holds only ", ," → Failed (Screenshot 4)**',
 'Fails against: PRD Bill To v28, S8-R6: "Legacy design: the Customer block prints top left, the Bill To in the middle and Remit Payment To on the right. Remit Payment To always prints, filled with the shop\'s own details when no Remit To is set, as today."',
 'Same fault as ticket SV-14079 (found at Fort Worth): https://shopview.atlassian.net/browse/SV-14079, status Open. Follow its status before re-testing.']
open(f'{D}results/296739.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')
