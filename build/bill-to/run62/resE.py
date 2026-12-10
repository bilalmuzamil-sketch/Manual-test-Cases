"""resE.py — 10 Dec 2026, Bill To run 62 Design group E (printed documents): evidence sets (Finance tab picture + the PDF page the print icon opens,
boxes in the 1191-px render, same constants as res8a/296719) and marks.json per item. Usage: python3 resE.py <items>; then annotate.py <items>."""
import json, shutil, sys
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
CU = [85, 258, 332, 190]; BT = [430, 258, 330, 190]; RE = [774, 258, 332, 190]; ROW = [85, 258, 1021, 190]; STRIP = [80, 452, 1031, 80]; DOC = [600, 330, 1700, 140]; HEAD = [700, 40, 410, 90]
G, B = 'good', 'bad'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
S = json.load(open(D + 'seedE.json'))
def fin(src, k, what='invoice'): return (src, 'finance', f'Work order {S[k]["number"]} - Finance tab', [(DOC, G, f'The {what} on the Finance tab')])
def ps(src, what='invoice'): return (src, 'finance', 'Part sale - Finance tab', [(DOC, G, f'The {what} on the Finance tab')])
SETS = {
 296905: [fin('Screenshot-1-finance-1.png', 'D-34'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (modern)', [(CU, G, 'CUSTOMER - BT-D-34 Customer, address line by line, no phone, no unit/year/make/model'), (BT, G, 'BILL TO - BT-D-34 Payer, address and phone'), (RE, G, 'REMIT PAYMENT TO - rightmost, the location Remit To'), (STRIP, G, 'Asset strip right below the row')])],
 296909: [fin('Screenshot-1-finance-1.png', 'D-38', 'estimate'), ('Print-2-p1.png', 'pdf', 'The estimate PDF (modern)', [(HEAD, G, 'Estimate: EST-S12289-20188'), (CU, G, 'CUSTOMER - BT-D-38 Customer and its address'), (BT, G, 'BILL TO - BT-D-38 Payer'), (RE, G, 'REMIT PAYMENT TO - rightmost')])],
 296910: [ps('Screenshot-1-finance-1.png'), ('Print-2-p1.png', 'pdf', 'The part sale invoice PDF (modern)', [(CU, G, 'CUSTOMER - BT-D-39 Customer'), (BT, G, 'BILL TO - BT-D-39 Payer'), (RE, G, 'REMIT PAYMENT TO - rightmost'), ([85, 465, 1021, 75], G, 'No asset strip; the Terms pill and PARTS follow the row')])],
 296913: [fin('Screenshot-1-finance-1.png', 'D-41'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (modern, bills itself)', [([85, 258, 510, 210], G, 'One box: BILL TO - BT-D-41 Customer, address and phone'), ([596, 258, 510, 210], G, 'Divider, then REMIT PAYMENT TO; no CUSTOMER box')])],
 296917: [fin('Screenshot-1-finance-2.png', 'D-45-1'), ('Print-3-p1.png', 'pdf-long', 'The invoice PDF - long-name payer', [([430, 258, 330, 270], G, 'BILL TO - the long name wraps inside the box, then (IBS#: ZZ45LONG02), address and phone'), (CU, G, 'CUSTOMER box untouched'), (RE, G, 'REMIT PAYMENT TO box untouched')]),
          fin('Screenshot-2-finance-5.png', 'D-45-2'), ('Print-6-p1.png', 'pdf-symbols', 'The invoice PDF - symbols payer', [([430, 258, 330, 230], G, 'BILL TO - BT-D-45 A&B "Fleet" O\'Neil <Parts> & Sons (IBS#: ZZ45SYMB03), exactly as saved')])],
 370917: [fin('Screenshot-1-finance-1.png', 'D-87'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (modern)', [(CU, G, 'CUSTOMER - "Walshhaven," then "British Columbia P5H 7C4", no comma before the postal code'), (BT, G, 'BILL TO - "North Walterberg, Yukon E1P 1X4": province and postal code together, no comma between')])],
 396673: [ps('Screenshot-1-finance-1.png'), ('Print-2-p1.png', 'pdf', 'The part sale invoice PDF (modern)', [(CU, G, 'CUSTOMER - BT-D-89 Customer; "British Columbia P5H 7C4" together; wraps before British Columbia'), (BT, G, 'BILL TO - BT-D-89 Payer; "California 96150-1234" together')])],
}

LCU = [105, 270, 290, 170]; LBT = [440, 270, 320, 170]; LRE = [790, 270, 300, 170]
SETS.update({
 296906: [fin('Screenshot-1-finance-1.png', 'D-35'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (legacy)', [(LCU, G, 'Customer - left aligned, no phone; Calgary, Alberta, T2P 1J9'), (LBT, G, 'Bill To - centered, no phone; same address format'), (LRE, G, 'Remit Payment To - right aligned, the location Remit To')])],
 296911: [fin('Screenshot-1-finance-1.png', 'D-40', 'estimate'), ('Print-2-p1.png', 'pdf', 'The estimate PDF (legacy)', [(LCU, G, 'Customer - BT-D-40 Customer, left aligned, no phone'), (LBT, G, 'Bill To - BT-D-40 Payer, centered, no phone'), (LRE, 'bad', 'Remit Payment To - right aligned; prints "77 Remit Road" without "Suite R7" (see Note)')])],
 296912: [ps('Screenshot-1-finance-1.png'), ('Print-2-p1.png', 'pdf', 'The part sale invoice PDF (legacy)', [(LCU, G, 'Customer - BT-D-66 Customer, left aligned, no unit/year/make/model'), (LBT, G, 'Bill To - BT-D-66 Payer, centered'), (LRE, G, 'Remit Payment To - right aligned')])],
 296915: [fin('Screenshot-1-finance-1.png', 'D-43'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (legacy, bills itself)', [(LCU, G, 'Bill To - BT-D-43 Customer and address, no phone, left aligned; no Customer block'), (LRE, G, '"Remit Payment To" (capital P and T) - right aligned, the location Remit To')])],
 396672: [fin('Screenshot-1-finance-1.png', 'D-88', 'estimate'), ('Print-2-p1.png', 'pdf', 'The estimate PDF (legacy)', [(LCU, G, 'Customer - BT-D-88 Customer; "British Columbia, P5H 7C4" together; wraps before British Columbia'), (LBT, G, 'Bill To - BT-D-88 Payer; "California, 96150-1234" together')])],
 370916: [fin('Screenshot-1-finance-1.png', 'D-86'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (legacy)', [(LCU, G, 'Customer - "Walshhaven," then "British Columbia, P5H 7C4"'), (LBT, G, 'Bill To - "North Walterberg," then "Yukon, E1P 1X4"')])],
})

SETS.update({
 296907: [fin('Screenshot-1-finance-1.png', 'D-36'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (modern, South Dallas: Remit To "To this address")', [(CU, G, 'CUSTOMER - BT-D-36 Customer'), (BT, G, 'BILL TO - BT-D-36 Payer'), (RE, 'bad', 'REMIT PAYMENT TO prints the shop\'s own details: the location has a Remit To ("To this address"); the app has no "no Remit To" choice')])],
 296914: [fin('Screenshot-1-finance-1.png', 'D-42'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (modern, bills itself, South Dallas)', [([85, 258, 510, 210], G, 'BILL TO - BT-D-42 Customer, address and phone; no CUSTOMER box'), ([596, 258, 510, 210], 'bad', 'REMIT PAYMENT TO prints the shop\'s own details ("To this address" - no "no Remit To" choice exists)')])],
 296908: [fin('Screenshot-1-finance-1.png', 'D-37'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (legacy, South Dallas)', [(LCU, G, 'Customer - left aligned'), (LBT, G, 'Bill To - centered'), (LRE, G, 'Remit Payment To - right aligned: the shop\'s own name, address and phone')])],
 296916: [fin('Screenshot-1-finance-1.png', 'D-44'), ('Print-2-p1.png', 'pdf', 'The invoice PDF (legacy, bills itself, South Dallas)', [(LCU, G, 'Bill To - BT-D-44 Customer, left; no Customer block'), (LRE, G, 'Remit Payment To - the shop\'s own name, address and phone')])],
})
for it in sys.argv[1:]: build(int(it), SETS[int(it)]); print(it, len(SETS[int(it)]))
