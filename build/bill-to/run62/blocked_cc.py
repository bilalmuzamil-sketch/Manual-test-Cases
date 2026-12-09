"""blocked_cc.py — 9 Dec 2026: Blocked results for tests that need Change Customer on an INVOICED work order. qb1 offers it nowhere on an invoiced
work order (card + every menu, p15/out.json), and production today does the same (prod/pr01: invoiced S1-764 no button, Complete S1-1787 has it).
PRD v28 reads both ways — a question for the QA lead (Rule 149), not a defect. Builds ev/<item>/marks.json (own pictures 1-2 + production 3-4)."""
import json, shutil, sys, os
P = '../prod/pr01/'
CASES = {296675: (3, 'S6-7', 'BT-S6-7 Old'), 296678: (2, 'S6-16', 'BT-S6-16 Old'), 296679: (3, 'S6-6', 'BT-S6-6 Old'), 296686: (2, 'S6-14', 'BT-S6-14 Old'), 296672: (3, 'S5-21', 'BT-S5-21 Old'), 296717: (2, 'S7-29', 'BT-S7-29 Old')}
for it in map(int, sys.argv[1:]):
    step, k, cust = CASES[it]; d = f'ev/{it}/'; M = json.load(open(d + 'marks.json'))
    card = next((m for m in M if m['tag'] in ('card', 'open')), None); first = next((m for m in M if m['tag'] == 'open'), M[0])
    keep = [first] + ([card] if card and card is not first else [])
    for m in keep:
        if m['tag'] == 'card' or len(keep) == 1: m['marks'] = [x for x in m['marks'] if x.get('b')][:1]; m['marks'].append({'b': [40, 820, 480, 560], 'kind': 'bad', 'text': 'Invoiced - no Change Customer button (two arrows) on the card'})
    shutil.copy(P + '1-invoiced-card.png', d + 'Screenshot-8-prod-invoiced.png'); shutil.copy(P + '2-complete-card.png', d + 'Screenshot-9-prod-complete.png')
    keep.append({'file': d + 'Screenshot-8-prod-invoiced.png', 'tag': 'prod-invoiced', 'title': 'Production today (v26.48.3-f182ef9) - invoiced work order S1-764', 'marks': [{'b': [48, 824, 464, 404], 'kind': 'good', 'text': 'Invoiced - no Change Customer button here either'}]})
    keep.append({'file': d + 'Screenshot-9-prod-complete.png', 'tag': 'prod-complete', 'title': 'Production today - Complete work order S1-1787', 'marks': [{'b': [48, 824, 464, 404], 'kind': 'good', 'text': 'Complete - the Change Customer button (two arrows) is there'}]})
    for i, m in enumerate(keep, 1):
        nf = f'{d}Screenshot-{i}-{m["tag"]}.png'
        if os.path.abspath(m['file']) != os.path.abspath(nf): shutil.copy(m['file'], nf); m['file'] = nf
        m['n'] = i
    json.dump(keep, open(d + 'marks.json', 'w'), indent=1); shutil.rmtree(d + 'out', ignore_errors=True)
    ns = [m['n'] for m in keep]; card_n = ns[1] if len(ns) == 4 else ns[0]
    t = f'''Blocked at Step {step} (Screenshot {card_n}) — tested on the QA site qb1, 9 Dec 2026.
- **Step {step}: the test needs Change Customer (the two arrows on the Customer card) on work order {k.replace("S", "BT-S")}, which is Invoiced. The app does not offer Change Customer on an invoiced work order: the button is not on the card and no menu has it → Blocked (Screenshot {card_n})**
- Production today behaves the same: invoiced work order S1-764 has no Change Customer button, while Complete work order S1-1787 has it (Screenshots {ns[-2]}, {ns[-1]})
- The PRD (v28) reads both ways: its summary table says Change Customer on an invoiced document is "As today; the invoice keeps its Bill To", and Story 6 says "Change Customer is available, as today" — but S6-N1 says "Story 6's rules apply in every status, Invoiced included" and S5-R1a speaks of an invoice whose Bill To stays "even if Change Customer has since moved the work order's Bill To".
- Waiting for the QA lead's decision (asked 9 Dec 2026): if Change Customer is meant to stay unavailable on invoiced documents, this test's preconditions need to start from a Complete work order; if it is meant to be available, this becomes a finding. No ticket raised.
- Steps 1 to {step - 1} were done: the work order opens for "{cust}" with status Invoiced (Screenshot 1).'''
    open(f'results/{it}.txt', 'w').write(t + '\n'); print(it, ns)
