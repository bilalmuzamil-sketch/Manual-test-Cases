"""r16_pics_final.py — 19 Dec 2026 copy of r16_pics.py for the FINAL Staging pass (pictures in /tmp/claude-0/final-relday-pics/post/<item>/; items in final-relday-pics/extra-pics.json replace the built-in list). Original header: 16 Dec 2026, Bill To release day on Staging: build the numbered, annotated result pictures for each run-62 item from the raw captures
in /tmp/claude-0/stg-relday-pics/<item>/ (relday.spec.ts) and the saved before-release files (stg/before-2026-12-09/, rendered PDFs in …/pics/before/).
Each picture: "Screenshot N · Step N · <what it shows>" banner (annotate_v2.py); a before-vs-after picture is composed side by side (r16_compose.py)
with each half labelled with its date. Run with /usr/bin/python3 (L0729). Usage: /usr/bin/python3 r16_pics.py <item> [<item> …]
Output: /tmp/claude-0/stg-relday-pics/<item>/post/Screenshot-<N>.png (never committed — too large)."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); P = '/tmp/claude-0/final-relday-pics/'; BF = os.path.join(HERE, 'before-2026-12-09') + '/'; RB = '/tmp/claude-0/stg-relday-pics/before/'
ANN = os.path.join(HERE, '..', '..', 'testing-tools', 'annotate_v2.py'); CMP = os.path.join(HERE, 'r16_compose_final.py')
def build(item):
    f = json.load(open(P + item + '/facts.json')); return f.get('version') or 'v26.50.2'
NOW = lambda item: f'NOW - Staging {build(item)}, 19 Dec 2026'
B9 = 'BEFORE the release - saved on Staging 9 Dec 2026'
# item -> list of (title, kind, args): kind 'one' = one capture (DPR 2), 'cmp' = side by side [(label, path), …]
def spec(item):
    i = P + item + '/'
    return {
     'i296731': [('Step 1 · Work order S2-43576 (BT-REL-9), Finance tab: invoice INV-S2-43576, Total $105.00', 'one', i + 's1-finance.png'),
                 ('Step 2 · The invoice PDF: before the release and now - one BILL TO block "Test-SV-12289 BT-REL-9 Payer", no CUSTOMER block', 'cmp', [(B9, RB + 'BT-REL-9-invoice-before-200.png'), (NOW(item), i + 's2-pdf-200.png')]),
                 ('Step 2 · The Finance tab address row now: one BILL TO block, no Customer block', 'one', i + 's2a-address-row.png')],
     'i296748': [('Step 1 · The saved picture from before the release: Zack Young ticked, Bella Baker not ticked', 'one1', BF + 'BT-S9-10-invoice-email-window-before.png'),
                 ('Step 3 · Work order S2-43600 (BT-S9-10), Finance tab: invoice INV-S2-43600', 'one', i + 's3-finance.png'),
                 ('Step 4 · "Sending invoice" now: Zack Young ticked, Bella Baker not ticked', 'one', i + 's4-window.png'),
                 ('Step 5 · Before and now side by side: the same contact ticked', 'cmp', [(B9, BF + 'BT-S9-10-invoice-email-window-before.png'), (NOW(item), i + 's4-window.png')]),
                 ('Step 6 · Window closed with the cross; nothing sent (no message shown)', 'one', i + 's6-closed.png')],
     'i296758': [('Step 1 · S2-43577 (BT-REL-10-1): before (9 Dec: Total $210.00, Cash $50.00, Balance $160.00) and now: the same, no warning', 'cmp', [(B9, BF + 'p16/01-rel10WO1-finance.png'), (NOW(item), i + 's1-wo1-summary.png')]),
                 ('Step 2 · The credit CM2-4788 from S2-43585: -$84.00 Unapplied before and now', 'cmp', [(B9, BF + 'p22/03-rel10Customer-invoices-tab.png'), (NOW(item), i + 's2b-customer-invoices-tab.png')]),
                 ('Step 2 · S2-43585 (BT-REL-10-2) Finance tab now: Total $84.00, as before', 'one', i + 's2a-wo2-summary.png'),
                 ('Step 3 · Sales By Customer, 12/09/2026: 2 sales, Parts Invoiced $280.00, Margin $277.12, Subtotal $280.00 before and now', 'cmp', [(B9, BF + 'p17-sbc/07-sales-by-customer-today-rel10.png'), (NOW(item), i + 's3-sales-by-customer.png')])],
     'i296850': [('Step 1 · Invoices tab of BT-REL-2 Fleet: S2-43586 Total $210.00, Balance $210.00, Unpaid; no "Customer" column', 'one', i + 's1-invoices-tab.png'),
                 ('Step 2 · A/R Aging Summary as of 12/09/2026, All locations: BT-REL-2 Fleet $210.00 (all Current)', 'one', i + 's2-ar-aging.png'),
                 ('Step 3 · Work order S2-43586 (BT-REL-2), Finance tab: invoice INV-S2-43586', 'one', i + 's3-finance.png'),
                 ('Step 4 · The invoice PDF before the release and now: one BILL TO block "Test-SV-12289 BT-REL-2 Fleet", same totals, no CUSTOMER block', 'cmp', [(B9, RB + 'BT-REL-2-invoice-before-200.png'), (NOW(item), i + 's4-pdf-200.png')])],
     'i296819': [('Step 1 · Work order S2-44222 (BT-S18-5, for the Fleet, Bill To the Payer), Finance tab: the $100.00 invoice', 'one', i + 's1-finance.png'),
                 ('Step 2 · "Issue Credit" from the invoice: $20.00, Issue Store Credit (no parts being returned)', 'one', i + 's2a-credit-window.png'),
                 ('Step 3 · AccountingHub, the Payer\'s account: Invoice #S-44222 $100.00 and Credit Memo #CM-4816 $20.00', 'one', i + 's3-ah-payer.png'),
                 ('Step 4 · AccountingHub, the Fleet\'s account: "No transactions yet." - neither the invoice nor the credit', 'one', i + 's4-ah-fleet.png')],
    }.get(item, []) if item not in EXTRA else EXTRA[item]
EXTRA = json.load(open(P + 'extra-pics.json')) if os.path.exists(P + 'extra-pics.json') else {}
for item in sys.argv[1:]:
    out = P + 'post/' + item.lstrip('i') + '/'; os.makedirs(out, exist_ok=True)
    for n, (title, kind, a) in enumerate(spec(item), 1):
        dst = f'{out}Screenshot-{n}.png'; t = f'Screenshot {n} · {title}'
        if kind == 'cmp':
            tmp = f'{out}cmp-{n}.png'; args = [x for lab, p in a for x in (lab, p)]
            subprocess.run(['/usr/bin/python3', CMP, tmp, *args, '--h', '1400'], check=True, capture_output=True); src, sc = tmp, '1'
        else: src, sc = a, ('1' if kind == 'one1' else '2')
        r = subprocess.run(['/usr/bin/python3', ANN, src, dst, '--title', t[:220], '--scale', sc], capture_output=True, text=True)
        print(item, n, os.path.exists(dst), r.stderr[-200:] if r.returncode else '')
