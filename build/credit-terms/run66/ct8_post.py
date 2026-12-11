"""ct8_post.py — 11 Dec 2026, Credit Terms run 66: the eight postponed post-release tests run on PRODUCTION (p172*/p174/p175).
Builds ev172/<item>/marks.json + annotated pictures (annotate_v2.py) and the plain result texts ev172/<item>/result.txt.
Usage: python3 ct8_post.py build            (pictures + texts only)
       python3 ct8_post.py post <item> …    (post with tms_plain_result.py)"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, '../../testing-tools/annotate_v2.py'); BUILD = 'v26.50.1-e47bfa5 (production)'
def row(y): return {'cust': [1128, y - 18, 84, 36], 'vend': [1262, y - 18, 84, 36]}
Y = {'COD': 257, 'Due on Receipt': 305, 'Net 30': 497, 'Net 45': 545, 'Net 60': 641}
HEAD = 'tested on the live site app.shopview.com (location Truck Hill 1, build v26.50.1-e47bfa5), 11 Dec 2026, with customers and vendors stored there before the Credit Terms release (made 7 Dec 2026 on the old code).'
P = {
 '334016': ([('p172/01-016-cod-row.png', 'Credit Terms page before: COD has 720 customers and 25 vendors', [(row(Y['COD'])['cust'], 'good', 'Customers on COD - 720 (number A)'), (row(Y['COD'])['vend'], 'good', 'Vendors on COD - 25 (number B)')]),
   ('p172/02-016-edit.png', 'Edit Customer for "ZZCTPRE Blank016 4090": its stored credit term is blank', []),
   ('p172/03-016-net30.png', 'Credit Terms set to Net 30 in the window', []),
   ('p172/04-016-saved.png', 'After Save the window closed; the card reads Credit term Net 30', []),
   ('p172/05-016-cod-after.png', 'Credit Terms page reloaded: COD now has 719 customers (720 - 1)', [(row(Y['COD'])['cust'], 'good', 'COD customers 719 = 720 - 1')])],
  ['Passed — ' + HEAD,
   '- The test\'s point holds: a customer stored with a blank credit term is counted under COD, and leaves the COD count when it gets a real term.',
   '- Step 1: the COD row reads 720 customers and 25 vendors → Verified/Passed (Screenshot 1)',
   '- Step 2: the Edit Customer window for "ZZCTPRE Blank016 4090" (blank credit term from before the release) opens → Verified/Passed (Screenshot 2)',
   '- Step 3: the Credit Terms dropdown shows Net 30 → Verified/Passed (Screenshot 3)',
   '- Step 4: the window closes and the customer card reads Net 30 → Verified/Passed (Screenshot 4)',
   '- Step 5: after reloading, COD reads 719 customers (720 - 1) → Verified/Passed (Screenshot 5)',
   '- Note: the organization\'s Counter Sale customer exists and is on COD (read from the customer list); the page gives no separate way to see whether it is inside the 720, so that sentence of the expected result was not separately checked.']),
 '334017': ([('p172d/01-017-net45-row.png', 'Credit Terms page before: Net 45 has 2 vendors, Net 60 has 0', [(row(Y['Net 45'])['vend'], 'good', 'Net 45 vendors - 2 ("NET 45" vendor + inactive vendor)'), (row(Y['Net 60'])['vend'], 'good', 'Net 60 vendors - 0')]),
   ('p172d/02-017-vendor.png', 'Vendor "ZZCTPRE VendNET45 4090" (stored as "NET 45" before the release) shows Credit term Net 45', []),
   ('p172d/03-017-edit.png', 'Edit Vendor window opens with Credit Terms Net 45', []),
   ('p172d/04-017-net60.png', 'Credit Terms set to Net 60', []),
   ('p172d/05-017-saved.png', 'After Save & Close the window closed; the vendor reads Net 60', []),
   ('p172d/06-017-after.png', 'Credit Terms page reloaded: Net 45 has 1 vendor, Net 60 has 1', [(row(Y['Net 45'])['vend'], 'good', 'Net 45 vendors 1 = 2 - 1'), (row(Y['Net 60'])['vend'], 'good', 'Net 60 vendors 1 = 0 + 1')])],
  ['Passed — ' + HEAD,
   '- The test\'s point holds: vendors are counted the same way as customers — the old "NET 45" spelling counts as Net 45 and an inactive vendor counts.',
   '- Step 1: the Net 45 row\'s Vendors cell reads 2 = vendor A ("NET 45", ZZCTPRE VendNET45 4090) + the inactive Net 45 vendor (ZZCTPRE VendNet45Inactive 4090) → Verified/Passed (Screenshots 1, 2)',
   '- Step 2: the Edit Vendor window for vendor A opens → Verified/Passed (Screenshot 3)',
   '- Step 3: the dropdown shows Net 60 → Verified/Passed (Screenshot 4)',
   '- Step 4: the window closes and the vendor is saved on Net 60 → Verified/Passed (Screenshot 5)',
   '- Step 5: Net 45 reads 1 (2 - 1) and Net 60\'s Vendors went from 0 to 1 → Verified/Passed (Screenshot 6)']),
 '333847': ([('p172/09-847-default.png', 'Credit Terms page: COD is the Default for new customers', []),
   ('p172/10-847-custA.png', 'Customer A "ZZCTPRE NewCod847 49452" made for this test on COD', []),
   ('p172/11-847-window.png', '"Move Customers from COD" window: Move To starts empty, no hint', [([441, 629, 558, 56], 'good', 'Move To is empty (COD is the default) and no hint shows')]),
   ('p172/12-847-search.png', 'Search "ZZCTPRE": customer A and the blank-term customer B (ZZCTPRE Blank847 4090) are listed', []),
   ('p172/13-847-counter.png', 'Search "Counter Sale": nothing is listed', [])],
  ['Passed — ' + HEAD,
   '- The test\'s point holds: the COD list in Move Customers includes a customer stored with a blank term, and never the Counter Sale customer.',
   '- Step 1: the COD row\'s menu opens (COD is the default for new customers) → Verified/Passed (Screenshots 1, 3)',
   '- Step 2: the window "Move Customers from COD" opens; Move To starts empty and no hint shows → Verified/Passed (Screenshot 3)',
   '- Step 3: typing "ZZCTPRE" lists customer A (ZZCTPRE NewCod847 49452, made for this test on COD) and customer B (ZZCTPRE Blank847 4090, blank term from before the release) → Verified/Passed (Screenshots 2, 4)',
   '- Step 4: typing "Counter Sale" lists nothing → Verified/Passed (Screenshot 5). The organization\'s customer "Counter Sale" exists and is on COD (read from the customer list), so the empty list is real.']),
 '333856': ([('p172e/01-856-default.png', 'Due on Receipt made the default for new customers', [([290, 290, 170, 32], 'good', 'Due on Receipt - Default')]),
   ('p172e/02-856-window.png', '"Move Customers from COD" window opens', []),
   ('p172e/03-856-ticked.png', 'Select None, search, tick: "1 selected"; Move To prefilled with Due on Receipt', []),
   ('p172e/04-856-moved.png', 'Toast "1 customer moved to Due on Receipt."', []),
   ('p172e/05-856-card.png', 'Customer A "ZZCTPRE Blank856 4090" now on Due on Receipt', []),
   ('p172e/06-856-notes.png', 'Notes tab: "Credit term changed from COD to Due on Receipt by Service Advisor No Reports (Admin) (Move Customers)."', [])],
  ['Passed — ' + HEAD,
   '- The test\'s point holds: a customer moved from a blank credit term gets the note "from COD".',
   '- Step 1: the COD row\'s menu opens → Verified/Passed (Screenshot 2)',
   '- Step 2: the window "Move Customers from COD" opens → Verified/Passed (Screenshot 2)',
   '- Step 3: after "Select None" the count reads 0 selected → Verified/Passed (Screenshot 3)',
   '- Step 4: searching "ZZCTPRE Blank856 4090" lists only customer A → Verified/Passed (Screenshot 3)',
   '- Step 5: after ticking it the count reads "1 selected" → Verified/Passed (Screenshot 3)',
   '- Step 6: "Move To" was prefilled with Due on Receipt (made the default first, Screenshot 1); the toast "1 customer moved to Due on Receipt." shows → Verified/Passed (Screenshots 3, 4)',
   '- Step 7: customer A\'s page opens on Due on Receipt → Verified/Passed (Screenshot 5)',
   '- Step 8: the note reads "Credit term changed from COD to Due on Receipt by Service Advisor No Reports (Admin) (Move Customers)." → Verified/Passed (Screenshot 6)']),
 '333940': ([('p172c/06-940-card.png', 'Customer A "ZZCTPRE Cod940 4090": COD with a $1,000.00 limit stored before the release', []),
   ('p172c/07-940-window.png', 'Create Work Order: the New Work Order window opens', []),
   ('p172c/08-940-picked.png', 'Customer A picked', []),
   ('p172c/09-940-saved.png', 'Save: no over-credit confirmation; the new work order S1-2007 opens straight away', []),
   ('p172c/10-940-wo.png', 'Work order S1-2007: no "Over limit" badge', [])],
  ['Passed — ' + HEAD,
   '- The test\'s point holds: a COD customer that still holds an old credit limit, and owes more than it, gets no over-credit warning and no "Over limit" badge.',
   '- Set-up: "ZZCTPRE Cod940 4090" is on COD with a $1,000.00 limit stored before the release and owes $1,234.00 in unpaid invoices (S1-1987 $191.75 from before the release, S1-2003 $1,042.25 made today) → over the old limit (Screenshot 1)',
   '- Step 1: the New Work Order window opens → Verified/Passed (Screenshot 2)',
   '- Step 2: the window shows customer A → Verified/Passed (Screenshot 3)',
   '- Step 3: after Save no over-credit confirmation opens; the work order S1-2007 opens like for any customer → Verified/Passed (Screenshot 4)',
   '- Step 4: work order S1-2007 shows no "Over limit" badge → Verified/Passed (Screenshot 5)',
   '- Note: the live site asks for an asset on a new work order ("Asset is a required field"), so an asset of customer A was picked before Save.']),
 '333943': ([('p172e/07-943-card.png', 'Customer A "ZZCTPRE Blank943 4090": blank credit term, $500.00 limit, stored before the release', []),
   ('p172e/08-943-window.png', 'Create Work Order: the New Work Order window opens', []),
   ('p172e/09-943-picked.png', 'Customer A picked', []),
   ('p172e/10-943-saved.png', 'Save: no over-credit confirmation; the new work order opens straight away', [])],
  ['Passed — ' + HEAD,
   '- The test\'s point holds: a customer with a blank credit term counts as COD and gets no over-credit warning, even when it owes more than its old limit.',
   '- Set-up: "ZZCTPRE Blank943 4090" has a blank credit term and a $500.00 limit stored before the release, and owes $667.00 in unpaid invoices (S1-2004 $475.25 and one more invoice made today) → over its limit (Screenshot 1)',
   '- Step 1: the New Work Order window opens → Verified/Passed (Screenshot 2)',
   '- Step 2: the window shows customer A → Verified/Passed (Screenshot 3)',
   '- Step 3: after Save no over-credit confirmation opens; the new work order opens like for any customer → Verified/Passed (Screenshot 4)',
   '- Note: the expected example amount is $600.00; the customer owes $667.00, which is over the $500.00 limit in the same way. An asset was picked before Save because the live site requires one.']),
 '333942': ([('p172e/11-942-card.png', 'Customer "ZZCTPRE Hold942 4090": Credit Hold with a $1,000.00 limit stored before the release', []),
   ('p172e/12-942-window.png', 'Create Work Order: the New Work Order window opens', []),
   ('p172e/13-942-picked.png', 'Customer picked', []),
   ('p172e/14-942-saved.png', 'Save: the Credit Hold message, not the over-credit question', [([430, 425, 580, 45], 'good', 'Credit Hold message: "This customer is on credit hold and the work order will not be able to be invoiced."')]),
   ('p172e/15-942-wo.png', 'Complete work order S1-2006 of the same customer: no "Over limit" badge', []),
   ('p172e/16-942-finance.png', 'Finance tab: the Credit Hold notice and Create Invoice disabled', [])],
  None),
 '334103': ([('p175/01-api-log.png', 'Public API requests on customer "ZZCTPRE Cod103 4090" (COD, old limit $1,000.00): answers read back', [([77, 493, 2724, 84], 'good', 'After the phone-only update the limit still reads 100000 cents = $1,000.00'), ([77, 661, 2724, 84], 'good', 'After sending the credit term COD the limit reads 0')]),
   ('p175/02-card.png', 'Customer "ZZCTPRE Cod103 4090" on screen after the requests: new phone, COD, Credit limit $0.00', [([94, 474, 392, 92], 'good', 'Phone is the new number'), ([94, 571, 392, 92], 'good', 'Credit term COD'), ([94, 668, 392, 92], 'good', 'Credit limit $0.00')])],
  ['Passed — ' + HEAD,
   '- The test\'s point holds: a Public API update that sends neither a term nor a limit keeps an old COD customer\'s stored limit; sending the term clears it to 0.',
   '- Set-up: "ZZCTPRE Cod103 4090" is on COD with a $1,000.00 limit stored before the release; Public API key made in Settings → Open API (credential "ZZAUTOTEST Credit Terms 334103").',
   '- Step 1: the request that updates only the phone number is accepted (200) → Verified/Passed (Screenshot 1)',
   '- Step 2: reading the customer back: the phone is the new one and the credit limit still reads 100000, which is $1,000.00 (the API gives amounts in cents) → Verified/Passed (Screenshot 1)',
   '- Step 3: the request that sends the credit term "COD" is accepted (200) → Verified/Passed (Screenshot 1)',
   '- Step 4: reading the customer back: the credit limit now reads 0; the customer page shows Credit limit $0.00 → Verified/Passed (Screenshots 1, 2)']),
}
P['333942'] = (P['333942'][0], ['Blocked at Step 3 (Screenshot 4) — ' + HEAD,
   '- **Step 3: the Credit Hold message "This customer is on credit hold and the work order will not be able to be invoiced." shows and the over-credit question does not open → seen (Screenshot 4), but it cannot be judged: the test needs the customer to owe MORE than its old $1,000.00 limit (the precondition says $1,500.00), and this customer owes only $191.75 — so the over-credit question would not open here anyway.**',
   '- Why the amount cannot be raised: on the released code a Credit Hold customer cannot be invoiced (Create Invoice is disabled), and changing its term to invoice it and back clears the old limit to $0. The only pre-release Credit Hold customer on the live site is this one (Credit Terms page: Credit Hold 1 customer).',
   '- Step 1: the New Work Order window opens → Verified/Passed (Screenshot 2)',
   '- Step 2: the window shows the customer → Verified/Passed (Screenshot 3)',
   '- Step 4: work order S1-2006 shows no "Over limit" badge (it shows "Credit Hold") → Verified/Passed (Screenshot 5)',
   '- Step 5: the Finance tab shows "This customer is on Credit Hold!" and Create Invoice is disabled → Verified/Passed (Screenshot 6)',
   '- What is needed: the QA lead decides whether to accept this as Passed (the Credit Hold message takes the place of the confirmation), or a developer gives this customer about $1,500.00 of unpaid invoices directly in the data. No ticket.'])
def build():
    for it, (pics, txt) in P.items():
        d = os.path.join(H, 'ev172', it); os.makedirs(d + '/out', exist_ok=True); outs = []
        for i, (f, title, marks) in enumerate(pics, 1):
            src = os.path.join(H, f); sc = 2 if f.startswith('p175') else 1; out = f'{d}/out/Screenshot-{i}.png'
            a = ['python3', A, src, out, '--title', f'Screenshot {i}: {title}', '--scale', str(sc)]
            for b, k, t in marks: a += ['--mark', '%d,%d,%d,%d:%s:%s' % (*b, k, t.replace(':', ' -'))]
            r = subprocess.run(a, capture_output=True, text=True, env={**os.environ, 'PYTHONPATH': '/tmp/pylib'})
            if r.returncode: print('ERR', it, i, r.stderr[-200:])
            outs.append(out)
        open(f'{d}/result.txt', 'w').write('\n'.join(txt) + '\n'); json.dump(outs, open(f'{d}/pics.json', 'w'))
        print(it, len(outs), 'pictures')
def post(items):
    for it in items:
        d = os.path.join(H, 'ev172', it); pics = json.load(open(f'{d}/pics.json')); st = 'blocked' if it == '333942' else 'passed'
        r = subprocess.run(['/usr/bin/python3', os.path.join(H, 'tms_plain_result.py'), it, st, f'{d}/result.txt', BUILD] + pics, capture_output=True, text=True); print(it, r.stdout.strip()[-200:], r.stderr[-200:])
if __name__ == '__main__':
    build() if sys.argv[1] == 'build' else post(sys.argv[2:])
