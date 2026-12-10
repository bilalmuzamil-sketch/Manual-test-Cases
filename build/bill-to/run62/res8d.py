"""res8d.py — 10 Dec 2026, Bill To run 62 section 8: 296732 (long and special-character names, modern then legacy, design switched on the Settings
screen and back). Pictures come from ev/296732 (modern), ev/296732-design (p25_design.mjs) and ev/296732-legacy (legacy)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
MCU = [85, 258, 332, 262]; MBT = [430, 258, 330, 262]; MRM = [774, 258, 332, 190]
LCU = [110, 268, 324, 276]; LBT = [438, 268, 316, 178]; LRM = [815, 268, 262, 140]
TOG = [611, 960, 2160, 140]; FIN = [996, 758, 1413, 33]
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'
build(296732, [('296732/Screenshot-1-finance-1.png', 'finance1', 'Work order BT-S8-12-1 - Finance tab', [(FIN, G, 'The invoice')]),
 ('296732/Print-2-p1.png', 'pdf1', 'Work order BT-S8-12-1 (modern) - the PDF the print icon opens', [(MCU, G, 'Long customer - name and every address line inside the box; P5H 7C4 on one line'), (MBT, G, 'Long payer - inside the Bill To box'), (MRM, G, 'Remit Payment To - not overlapped')]),
 ('296732/Screenshot-2-finance-3.png', 'finance2', 'Work order BT-S8-12-2 - Finance tab', [(FIN, G, 'The invoice')]),
 ('296732/Print-4-p1.png', 'pdf2', 'Work order BT-S8-12-2 (modern) - the PDF the print icon opens', [(MCU, G, "Customer - BT-S8-12 A&B O'Neil <1> & Sons\" exactly as saved")]),
 ('296732-design/1-after.png', 'legacy-on', 'Settings > Settings, Invoice tab - Legacy invoice layout switched on', [(TOG, G, 'Legacy invoice layout - on (toast: Invoice design updated.)')]),
 ('296732-legacy/Print-7-p1.png', 'pdf1-legacy', 'Work order BT-S8-12-1 (legacy) - the PDF', [(LCU, G, 'Long customer - inside the left block'), (LBT, G, 'Long payer - centered, inside the middle block'), (LRM, G, 'Remit Payment To - nothing overlaps it')]),
 ('296732-legacy/Print-9-p1.png', 'pdf2-legacy', 'Work order BT-S8-12-2 (legacy) - the PDF', [(LCU, G, "Customer - A&B O'Neil <1> & Sons\" exactly as saved")]),
 ('296732-design/2-after.png', 'modern-again', 'Settings > Settings, Invoice tab - Legacy invoice layout switched off again', [(TOG, G, 'Legacy invoice layout - off = modern (toast: Invoice design updated.)')])])
L = ['Passed (tested on the QA site qb1, 10 Dec 2026; Fort Worth Fleet Center has a Remit To - Custom Address "ZZ Remit Fort Worth").',
 'Title: long and special-character names stay inside their address blocks, on both designs → Verified/Passed (Screenshots 2, 4, 6, 7)',
 'Step 1: the Finance tab shows work order BT-S8-12-1\'s invoice → Verified/Passed (Screenshot 1)',
 'Step 2: the long customer\'s name wraps inside the Customer box with every address line (Apartment 463, Building 891 Rear Entrance, Walshhaven, British Columbia P5H 7C4 - postal code on one line); the long payer wraps inside the Bill To box; nothing runs into the next box or off the page → Verified/Passed (Screenshot 2)',
 'Step 3: the Finance tab shows work order BT-S8-12-2\'s invoice → Verified/Passed (Screenshot 3)',
 'Step 4: the Customer box prints BT-S8-12 A&B O\'Neil <1> & Sons" - the &, \', <, > and the double quote exactly as typed, no codes → Verified/Passed (Screenshot 4)',
 'Step 5: Settings > Settings, Invoice tab: "Legacy invoice layout" switched on; the app confirms "Invoice design updated." → Verified/Passed (Screenshot 5)',
 'Step 6: the legacy invoice keeps the long customer inside the left block and the long payer\'s centered text inside the middle block; neither overlaps the other or "Remit Payment To"; nothing past the page edge → Verified/Passed (Screenshot 6)',
 'Step 7: the legacy invoice prints the special-character name exactly as saved → Verified/Passed (Screenshot 7)',
 'Step 8: "Legacy invoice layout" switched off again, so the design is modern → Verified/Passed (Screenshot 8)',
 'Note: on the legacy invoice the long names do not overlap, but the gap between the customer\'s and the payer\'s wrapped lines is only about one letter wide, so "NorthernPlainsHeavyTruckandTr PrairieRoseOilfieldServicesandH" reads almost like one line (Screenshot 6). Not something this test fails on; reported to the QA lead, no ticket.']
open(f'{D}results/296732.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')
