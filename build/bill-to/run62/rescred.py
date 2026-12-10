"""rescred.py — 10 Dec 2026, Bill To credit tests 296752 / 296767 / 296770 (QA lead chose A: Finance-tab line judged on the paying customer's Invoices
tab): write ev/<item>/marks.json from the run's pictures + the precondition pictures (zz-crfix, zz-crapply) + the production control (prod/pr08)."""
import json, os, shutil
R = os.path.abspath('.') + '/'; P = os.path.abspath('../prod/pr08') + '/'
PROD = [(P + '4-finance-after-credit.png', 'prod-finance', 'PRODUCTION today (no Bill To) - work order S1-1990 Finance tab after a $52.50 credit', [[912, 320, 1588, 1420, 'good', 'Invoice only - the Finance tab does not list credits, also on production']]),
        (P + '6-customer-invoices.png', 'prod-credit', 'PRODUCTION today - the customer\'s Invoices tab', [[620, 600, 2200, 80, 'good', 'The credit CM1-4417 is listed here, on the Invoices tab']])]
S = {
 296752: [('ev/296752/Screenshot-1-finance.png', 'finance', 'Part sale P12289-469 - Finance tab', [[2060, 460, 360, 70, 'good', 'Invoice INV-P12289-469 - $80.00'], [1480, 830, 450, 180, 'good', 'Bill To BT-S10-3 Payer']]),
          ('ev/296752/Screenshot-2-credit-window.png', 'credit-window', 'Finance tab - invoice menu - Issue Credit', [[1240, 768, 1540, 64, 'good', 'Part returned - $80.00'], [2560, 880, 190, 50, 'good', 'Total $80.00']]),
          ('ev/296752/Screenshot-4-payer.png', 'payer', 'BT-S10-3 Payer - Invoices tab', [[620, 610, 2200, 100, 'good', 'Credit CM12289-4400 for P12289-469: -$80.00']]),
          ('ev/296752/Screenshot-5-branch.png', 'branch', 'BT-S10-3 Branch - Invoices tab', [[640, 540, 2180, 120, 'good', 'No credit for P12289-469']]),
          ('ev/296752/Screenshot-3-credit.png', 'finance-after', 'Part sale P12289-469 - Finance tab after Issue Credit', [[900, 380, 1520, 1320, 'good', 'Invoice only - the app never lists credits on the Finance tab (see production)']])],
 296767: [('ev/zz-crfix/Screenshot-2-credit-ticked.png', 'credit', 'BT-S11-6 Payer - Invoices tab: the credit issued from S12289-20072 (before it was used)', [[620, 688, 2200, 132, 'good', 'Credit CM12289-4399 from S12289-20072: -$20.00']]),
          ('ev/zz-crapply/Screenshot-2-window.png', 'used', 'The credit used toward BT-S11-6 Payer\'s second invoice S12289-20068', [[860, 908, 1740, 80, 'good', 'CM12289-4399 - Fully consumed -$20.00']]),
          ('ev/296767/Screenshot-1-finance.png', 'finance', 'Work order S12289-20072 - Finance tab', [[2010, 400, 400, 110, 'good', 'Invoice INV-S12289-20072 - $100.00']]),
          ('ev/296767/Screenshot-2-reverse-menu.png', 'reverse-menu', 'Finance tab - the invoice menu', [[798, 269, 1772, 102, 'good', 'Reverse refused: "Credit CM-4399 ($20.00) has been applied. Remove the payment that used it on the customer\'s Payments tab before reversing this invoice."']]),
          ('ev/296767/Screenshot-4-after-reload.png', 'after-reload', 'Work order S12289-20072 reloaded', [[80, 270, 150, 50, 'good', 'Still Invoiced'], [2010, 410, 400, 110, 'good', 'Invoice still listed']])],
 296770: [('ev/296770/Screenshot-1-credit-available.png', 'credit-available', 'BT-S11-10 Payer - Invoices tab', [[620, 592, 2200, 128, 'good', 'Credit CM12289-4398 from S12289-20070: -$20.00, Unapplied']]),
          ('ev/296770/Screenshot-2-finance.png', 'finance', 'Work order S12289-20070 - Finance tab', [[2010, 400, 400, 110, 'good', 'Invoice INV-S12289-20070 - $100.00']]),
          ('ev/296770/Screenshot-3-reverse-dialog.png', 'reverse-dialog', 'Reverse - the Warning window', [[822, 662, 1236, 460, 'good', '"... It will also cancel credit CM-4398 for $20.00 ..." - Reverse']]),
          ('ev/296770/Screenshot-4-reversed.png', 'reversed', 'Work order S12289-20070 after Reverse', [[80, 256, 160, 60, 'good', 'Complete - invoice removed']]),
          ('ev/296770/Screenshot-5-credits-after.png', 'credits-after', 'BT-S11-10 Payer - Invoices tab after Reverse', [[640, 540, 2180, 120, 'good', 'The $20.00 credit is no longer listed'], [1180, 300, 260, 60, 'good', 'Balance $0.00']])]}
for item, L in S.items():
    d = f'ev/{item}/'; M = []
    for i, (f, tag, title, mk) in enumerate(L + PROD, 1):
        src = f if f.startswith('/') else R + f; dst = R + d + f'Screenshot-{i}-{tag}.png' if not os.path.basename(f).startswith(f'Screenshot-{i}-') else src
        if os.path.abspath(src) != os.path.abspath(dst): shutil.copy(src, dst + '.tmp'); os.replace(dst + '.tmp', dst)
        M.append({'n': i, 'file': dst, 'tag': tag, 'title': title, 'marks': [{'b': m[:4], 'kind': m[4], 'text': m[5]} for m in mk]})
    json.dump(M, open(d + 'marks.json', 'w'), indent=1); print(item, len(M))
