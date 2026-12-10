"""res9a.py — 10 Dec 2026, Bill To run 62 section 9 (Invoice email to the Bill To): 296741 296744 296746 296749 Passed — the "Sending invoice" window read by
s09a.mjs (closed without sending)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; DLG = [640, 84, 1600, 1616]; ROWS = [690, 444, 1500, 230]; FINV = [2200, 380, 600, 200]
def fin(title): return ('Screenshot-1-fin.png', 'fin', title, [(FINV, G, 'The invoice')])
def send(src, title, text): return (src, 'send', title, [(ROWS, G, text)])
R = {}
build(296741, [fin('Work order BT-S9-2 (S12289-20034) - Finance tab'), send('Screenshot-2-send-2.png', 'Sending invoice', 'Zack Young BT-S9-2 (not ticked), Bella Baker BT-S9-2 (ticked); no Adam Adams, no BT-S9-2 Own Contact')])
R[296741] = ['Passed (tested on the QA site qb1, 10 Dec 2026; the payer BT-S9-2 Payer has Adam Adams (no email), Bella Baker and Zack Young (emails), none in the Billing department).',
 'Title: with no Billing contact the first Bill To contact A to Z with an email is ticked → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)',
 'Step 2: the "Sending invoice" window lists "Bella Baker BT-S9-2" and "Zack Young BT-S9-2" → Verified/Passed (Screenshot 2)',
 'Step 2: "Bella Baker BT-S9-2" is ticked; "Zack Young BT-S9-2" is not; "Adam Adams BT-S9-2" (no email) is not ticked - it is not offered → Verified/Passed (Screenshot 2)',
 'Step 2: "BT-S9-2 Own Contact" is not listed → Verified/Passed (Screenshot 2)']
build(296744, [('Screenshot-1-card.png', 'card', 'Work order BT-S9-5 (S12289-20037, Invoiced) - Customer card', [([82, 268, 160, 42], G, 'Invoiced'), ([80, 1250, 420, 60], G, 'Bill To - This Customer')]), send('Screenshot-2-send-4.png', 'Finance tab - Sending invoice', 'Zack Young BT-S9-5 and Bella Baker BT-S9-5; no Adam Adams BT-S9-5')])
R[296744] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: a self-billed invoice\'s send window lists the customer\'s own contacts → Verified/Passed (Screenshot 2)',
 'Step 1: work order BT-S9-5 (S12289-20037) opens, Invoiced → Verified/Passed (Screenshot 1)', 'Step 2: the Customer card\'s "Bill To" reads "This Customer" → Verified/Passed (Screenshot 1)',
 'Step 3: the Finance tab shows the invoice (behind the window) → Verified/Passed (Screenshot 2)', 'Step 4: the window lists "Bella Baker BT-S9-5" and "Zack Young BT-S9-5", and not "Adam Adams BT-S9-5" (another customer\'s contact) → Verified/Passed (Screenshot 2)']
build(296746, [fin('Part sale BT-S9-8 (P12289-467) - Finance tab'), send('Screenshot-2-send-2.png', 'Sending invoice', 'Zack Young (not ticked), Bella Baker (ticked); no BT-S9-8 Own Contact')])
R[296746] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: a part sale invoice\'s send window ticks the Bill To\'s first contact A to Z → Verified/Passed (Screenshot 2)', 'Step 1: the part sale\'s Finance tab shows invoice INV-P12289-467 → Verified/Passed (Screenshot 1)',
 'Step 2: the window lists "Bella Baker BT-S9-8" and "Zack Young BT-S9-8"; Bella is ticked, Zack is not → Verified/Passed (Screenshot 2)', 'Step 2: "BT-S9-8 Own Contact" is not listed → Verified/Passed (Screenshot 2)']
build(296749, [fin('Work order BT-S9-6 (S12289-20041) - Finance tab'), ('Screenshot-2-send-2.png', 'send', 'Sending invoice (window 1440 px wide)', [(ROWS, G, 'All three contacts, each name and email inside its row'), ([740, 460, 420, 40], G, 'Cara O\'Neil <1> & Co BT-S9-6" - as typed'), ([1990, 1580, 200, 70], G, 'Send Email fully visible')])])
R[296749] = ['Passed (tested on the QA site qb1, 10 Dec 2026, window 1440 pixels wide).', 'Title: long and special-character contact names stay in their send window rows → Verified/Passed (Screenshot 2)', 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)',
 'Step 2: the window lists all three contacts, each with its name and email: "Cara O\'Neil <1> & Co BT-S9-6"", "Bartholomewjeremiahchristopher BT-S9-6", "Maximiliana Josephine Featherstonehaugh BT-S9-6" → Verified/Passed (Screenshot 2)',
 'Step 2: each name and email stays inside its own row; nothing covers the row below or a tick box, nothing runs past the window edge → Verified/Passed (Screenshot 2)',
 'Step 2: the third name shows &, \', <, > and the double quote exactly as typed → Verified/Passed (Screenshot 2)', 'Step 2: the "Send Email" button is fully visible → Verified/Passed (Screenshot 2)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')
