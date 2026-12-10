"""res8b.py — 10 Dec 2026, Bill To run 62 section 8 at Fort Worth Fleet Center (Remit To = Custom Address "ZZ Remit Fort Worth" since 00:44 UTC, invoices
re-issued after it): modern 296719 296720 296721 296722 296723 296725, legacy 296733 296734 296736 296737 296738 (design switched to legacy for these
and back; the on-screen switch is pictured in 296732). Pictures = the Finance tab + the PDF the print icon opens (pdflib)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'; DOC = [600, 330, 1700, 140]
MCU, MBT, MRM, MJOIN, MASSET = [85, 258, 332, 190], [430, 258, 330, 190], [774, 258, 332, 190], [85, 258, 1021, 165], [85, 465, 1021, 45]
LCU, LBT, LRM = [110, 268, 320, 190], [455, 268, 285, 130], [805, 268, 275, 130]
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G, N = 'good', 'note'
fin = lambda f, what: (f, 'finance', f'{what} - Finance tab', [(DOC, G, 'The document on the Finance tab')])
pdf = lambda f, what, marks: (f, 'pdf', f'{what} - the PDF the print icon opens', marks)
build(296719, [fin('Screenshot-1-finance-1.png', 'Work order BT-S8-1'), pdf('Print-2-p1.png', 'Work order BT-S8-1 (modern)', [(MCU, G, 'CUSTOMER - name, street, Apt. 891, city/province/postal; no phone'), (MBT, G, 'BILL TO - BT-S8-1 Payer with phone 555-0182'), (MRM, G, 'REMIT PAYMENT TO - rightmost, ZZ Remit Fort Worth'), (MASSET, G, 'Unit, year, make and model only in the asset table')])])
build(296720, [fin('Screenshot-1-finance-1.png', 'Work order BT-S8-5 (estimate)'), pdf('Print-2-p1.png', 'Work order BT-S8-5 estimate (modern)', [(MCU, G, 'CUSTOMER - BT-S8-5 Customer and address'), (MBT, G, 'BILL TO - BT-S8-5 Payer and address'), (MRM, G, 'REMIT PAYMENT TO - rightmost')])])
seq = []
for i, (n, what) in enumerate([('No Street', 'city line directly under the name'), ('No City', 'street, then Yukon Y5P 3K3 - no leading comma'), ('No Postal', 'nothing after Yukon'), ('No Address', 'the name alone')], 1):
    seq += [(f'Screenshot-{i}-finance-{2*i-1}.png', f'finance{i}', f'Work order BT-S8-3-{i} (estimate) - Finance tab', [(DOC, G, 'The estimate')]),
            (f'Print-{2*i}-p1.png', f'pdf{i}', f'Work order BT-S8-3-{i} - the estimate PDF', [(MCU, G, f'BT-S8-3 {n} - {what}'), (MBT, G, 'BILL TO - BT-S8-3 Payer and its address')])]
build(296721, seq)
build(296722, [fin('Screenshot-1-finance-1.png', 'Part sale BT-S8-6'), pdf('Print-2-p1.png', 'Part sale BT-S8-6 invoice (modern)', [(MCU, G, 'CUSTOMER - no unit, 2011, Hyundai or Santa Fe'), (MBT, G, 'BILL TO - BT-S8-6 Payer'), (MRM, G, 'REMIT PAYMENT TO - rightmost')])])
build(296723, [fin('Screenshot-1-finance-1.png', 'Part sale BT-S8-7'), pdf('Print-2-p1.png', 'Part sale BT-S8-7 invoice (modern)', [(MCU, G, 'CUSTOMER - BT-S8-7 Customer and address'), (MBT, G, 'BILL TO - BT-S8-7 Payer and address'), (MRM, G, 'REMIT PAYMENT TO - rightmost')])])
build(296725, [fin('Screenshot-1-finance-1.png', 'Work order BT-S8-9-1 (bills itself)'), pdf('Print-2-p1.png', 'Work order BT-S8-9-1 (modern)', [(MJOIN, G, 'One box: BILL TO | REMIT PAYMENT TO joined with a divider; no CUSTOMER box')]),
 fin('Screenshot-2-finance-3.png', 'Work order BT-S8-9-2 (billed to BT-S8-9 Payer)'), pdf('Print-4-p1.png', 'Work order BT-S8-9-2 (modern)', [(MCU, G, 'CUSTOMER - BT-S8-9 Customer'), (MBT, G, 'BILL TO - BT-S8-9 Payer'), (MRM, G, 'REMIT PAYMENT TO - same details as step 2')])])
build(296733, [fin('Screenshot-2-finance-1.png', 'Work order BT-S8-15'), pdf('Print-2-p1.png', 'Work order BT-S8-15 (legacy)', [(LCU, G, 'Customer - left aligned, line by line; no phone, no unit'), (LBT, G, 'Bill To - centered, no phone'), (LRM, G, 'Remit Payment To - right aligned, heading as written')])])
build(296734, [fin('Screenshot-1-finance-1.png', 'Work order BT-S8-16 (estimate)'), pdf('Print-2-p1.png', 'Work order BT-S8-16 estimate (legacy)', [(LCU, G, 'Customer - left aligned'), (LBT, G, 'Bill To - centered'), (LRM, N, 'Remit Payment To - right aligned; "Suite R7" (Address 2) missing')])])
build(296736, [fin('Screenshot-1-finance-1.png', 'Part sale BT-S8-18'), pdf('Print-2-p1.png', 'Part sale BT-S8-18 invoice (legacy)', [(LCU, G, 'Customer - left; no unit, 2011, Hyundai or Santa Fe'), (LBT, G, 'Bill To - middle, centered'), (LRM, G, 'Remit Payment To - right aligned')])])
build(296737, [fin('Screenshot-1-finance-1.png', 'Part sale BT-S8-19'), pdf('Print-2-p1.png', 'Part sale BT-S8-19 invoice (legacy)', [(LCU, G, 'Customer - left aligned'), (LBT, G, 'Bill To - middle, centered'), (LRM, G, 'Remit Payment To - right aligned')])])
build(296738, [fin('Screenshot-1-finance-1.png', 'Work order BT-S8-20-1 (bills itself)'), pdf('Print-2-p1.png', 'Work order BT-S8-20-1 (legacy)', [([110, 268, 320, 120], G, 'Bill To - BT-S8-20 Payer on the left; no Customer block'), (LRM, G, 'Remit Payment To - right')]),
 fin('Screenshot-2-finance-3.png', 'Work order BT-S8-20-2 (billed to BT-S8-20 Payer)'), pdf('Print-4-p1.png', 'Work order BT-S8-20-2 (legacy)', [(LCU, G, 'Customer - left'), (LBT, G, 'Bill To - middle, centered'), (LRM, G, 'Remit Payment To - same place, same details and heading'), ([85, 520, 1021, 700], G, 'Everything below the address row in the same place with the same headings as step 2')])])
H = 'Passed (tested on the QA site qb1, 10 Dec 2026; Fort Worth Fleet Center has a Remit To - Custom Address "ZZ Remit Fort Worth").'
R = {296719: [H, 'Title: an invoice billed to someone else prints Customer, Bill To and Remit boxes → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)',
  'Step 2: the address row holds three separate white boxes with rounded corners and a thin gray border, left to right: "CUSTOMER", "BILL TO", "REMIT PAYMENT TO" → Verified/Passed (Screenshot 2)',
  'Step 2: the Customer box prints "BT-S8-1 Customer", "8237 Brittney Divide", "Apt. 891", then Walshhaven, British Columbia "P5H 7C4" in the Bill To box\'s format (the long line wraps before the province) → Verified/Passed (Screenshot 2)',
  'Step 2: the Bill To box prints "BT-S8-1 Payer" with its address and phone 555-0182; 555-0181 is not in the Customer box → Verified/Passed (Screenshot 2)',
  'Step 2: "BT-S8-1 Unit", 2024, International and Cv515 are not in the Customer box; the asset table prints them → Verified/Passed (Screenshot 2)',
  'Step 2: Remit Payment To is the rightmost box with Fort Worth\'s Remit To details; no Ship To block and no banner → Verified/Passed (Screenshot 2)'],
 296720: [H, 'Title: an estimate billed to someone else prints Customer, Bill To and Remit boxes → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the estimate → Verified/Passed (Screenshot 1)',
  'Step 2: three separate boxes, left to right: "CUSTOMER" with "BT-S8-5 Customer" and its address, "BILL TO" with "BT-S8-5 Payer" and its address, "REMIT PAYMENT TO" rightmost with Fort Worth\'s Remit To details → Verified/Passed (Screenshot 2)'],
 296721: [H, 'Title: the Customer block drops missing address parts and prints the name alone → Verified/Passed (Screenshots 2, 4, 6, 8)',
  'Steps 1 and 2: BT-S8-3-1 - "BT-S8-3 No Street" with Port Peterchester, Yukon "Y5P 3K3" directly under it, no empty line or stray comma, in the Bill To block\'s format → Verified/Passed (Screenshots 1, 2)',
  'Steps 3 and 4: BT-S8-3-2 - "965 Smith Course", then Yukon "Y5P 3K3", no leading comma → Verified/Passed (Screenshots 3, 4)',
  'Steps 5 and 6: BT-S8-3-3 - "965 Smith Course", then Port Peterchester, Yukon, nothing after Yukon → Verified/Passed (Screenshots 5, 6)',
  'Steps 7 and 8: BT-S8-3-4 - "BT-S8-3 No Address" alone with no empty lines; the Bill To block still prints "BT-S8-3 Payer" and its address → Verified/Passed (Screenshots 7, 8)'],
 296722: [H, 'Title: a part sale invoice with a vehicle prints no unit or model in the Customer box → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)',
  'Step 2: three separate boxes: "CUSTOMER" with "BT-S8-6 Customer" and its address, "BILL TO" with "BT-S8-6 Payer", "REMIT PAYMENT TO" rightmost → Verified/Passed (Screenshot 2)',
  'Step 2: the Customer box does not print "BT-S8-6 Unit", 2011, Hyundai or Santa Fe → Verified/Passed (Screenshot 2)'],
 296723: [H, 'Title: a part sale invoice without a vehicle prints Customer, Bill To and Remit boxes → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)',
  'Step 2: three separate boxes: "CUSTOMER" with "BT-S8-7 Customer" and its address, "BILL TO" with "BT-S8-7 Payer" and its address, "REMIT PAYMENT TO" rightmost → Verified/Passed (Screenshot 2)'],
 296725: [H, 'Title: a self-billed invoice keeps one joined Bill To and Remit box → Verified/Passed (Screenshot 2)', "Step 1: the Finance tab shows work order BT-S8-9-1's invoice → Verified/Passed (Screenshot 1)",
  'Step 2: one box holds the Bill To ("BT-S8-9 Payer" and its address) and Remit Payment To (Fort Worth\'s Remit To details) joined with a divider; no "CUSTOMER" box → Verified/Passed (Screenshot 2)',
  "Step 3: the Finance tab shows work order BT-S8-9-2's invoice → Verified/Passed (Screenshot 3)",
  'Step 4: three separate boxes, "CUSTOMER" with "BT-S8-9 Customer", "BILL TO" with "BT-S8-9 Payer", "REMIT PAYMENT TO" rightmost with the same details as step 2 → Verified/Passed (Screenshot 4)'],
 296733: [H + ' Legacy design.', 'Title: a legacy invoice billed to someone else prints Customer, centered Bill To, Remit → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)',
  'Step 2: left to right - "Customer" left aligned; "Bill To" with "BT-S8-15 Payer" and its address, centered; "Remit Payment To" with Fort Worth\'s Remit To details, right aligned → Verified/Passed (Screenshot 2)',
  'Step 2: the Customer block prints "BT-S8-15 Customer", "8237 Brittney Divide", "Apt. 891", then Walshhaven, British Columbia, "P5H 7C4" in the Bill To block\'s format (wrapping before the province) → Verified/Passed (Screenshot 2)',
  'Step 2: the right-hand heading reads "Remit Payment To" → Verified/Passed (Screenshot 2)', 'Step 2: 555-0151 and 555-0152 are not in the address row → Verified/Passed (Screenshot 2)',
  'Step 2: "BT-S8-15 Unit" is not in the Customer block (the table below prints it); no Ship To block or banner → Verified/Passed (Screenshot 2)'],
 296734: [H + ' Legacy design.', 'Title: a legacy estimate billed to someone else prints Customer, centered Bill To, Remit → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the estimate → Verified/Passed (Screenshot 1)',
  'Step 2: "Customer" with "BT-S8-16 Customer" and its address, left aligned; "Bill To" with "BT-S8-16 Payer", centered; "Remit Payment To" with Fort Worth\'s Remit To details, right aligned → Verified/Passed (Screenshot 2)',
  'Step 2: the right-hand heading reads "Remit Payment To" → Verified/Passed (Screenshot 2)',
  'Note: the legacy estimate\'s Remit Payment To prints "77 Remit Road" without the Remit To\'s second address line "Suite R7"; the legacy invoices and the modern estimate print "77 Remit Road, Suite R7". Not something this test asks for; reported to the QA lead, no ticket.'],
 296736: [H + ' Legacy design.', 'Title: a legacy part sale invoice with a vehicle prints the Customer block without unit → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)',
  'Step 2: "Customer" with "BT-S8-18 Customer" on the left, "Bill To" with "BT-S8-18 Payer" in the middle, centered, "Remit Payment To" on the right, right aligned → Verified/Passed (Screenshot 2)',
  'Step 2: the Customer block does not print "BT-S8-18 Unit", 2011, Hyundai or Santa Fe → Verified/Passed (Screenshot 2)'],
 296737: [H + ' Legacy design.', 'Title: a legacy part sale invoice without a vehicle prints the three address blocks → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)',
  'Step 2: "Customer" with "BT-S8-19 Customer" on the left, left aligned, "Bill To" with "BT-S8-19 Payer" in the middle, centered, "Remit Payment To" on the right, right aligned → Verified/Passed (Screenshot 2)'],
 296738: [H + ' Legacy design.', 'Title: on legacy a Customer block moves no existing block and Remit stays in place → Verified/Passed (Screenshots 2, 4)', "Step 1: the Finance tab shows work order BT-S8-20-1's invoice → Verified/Passed (Screenshot 1)",
  'Step 2: the "Bill To" block naming "BT-S8-20 Payer" is on the left and "Remit Payment To" on the right; no Customer block → Verified/Passed (Screenshot 2)', "Step 3: the Finance tab shows work order BT-S8-20-2's invoice → Verified/Passed (Screenshot 3)",
  'Step 4: "Customer" with "BT-S8-20 Customer" on the left, "Bill To" naming "BT-S8-20 Payer" in the middle, centered, "Remit Payment To" in the same right-hand place, right aligned, with the same details and heading → Verified/Passed (Screenshot 4)',
  'Step 4: the shop header, invoice number and dates, the asset and order tables, the line table, totals and signature lines sit in the same place with the same headings as on step 2; no heading is missing → Verified/Passed (Screenshots 2, 4)']}
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')
