"""compose_bt.py — 9 Dec 2026, Bill To run 62 tickets: one landscape picture, the QA site today (left, red box) beside the design (right, green box).
Reuses build/credit-terms/run66/tickets/compose2.py pair(). QA captures are 2x and are brought to the design's 1x scale first."""
import sys, json; sys.path.insert(0, '.')
from PIL import Image
from compose2 import pair
D = '/tmp/claude-0/-home-user-Manual-test-Cases/126e0959-4bca-54ed-8b95-71a191ca38d1/scratchpad/artifact-files/0ec78fd6-5cc5-4612-b427-b732bcc78ba6/project/shots/'
def one_x(src, dst): Image.open(src).resize((1440, 900), Image.LANCZOS).save(dst); return dst
# T1: Bill Invoices To line placement on the customer card
a = one_x('../ev/296610/Screenshot-1-branch-card.png', '/tmp/claude-0/t1-qa.png')
print(pair('T1-card-line-placement.png', 'Customer page card: where the "Bill Invoices To" line sits',
     a, (20, 70, 290, 560), [(18, 258, 200, 298), (18, 408, 120, 450)], 'QA site (9 Dec 2026): "Bill Invoices To" sits under Credit limit,\nabove Sales Representative, Website and IBS.',
     D + 'after-p1-buda-page.png', (20, 70, 290, 710), [(18, 470, 230, 540)], 'Design: "Bill Invoices To" sits under IBS, just\nabove the Contacts and Assets counters.', dlabel='The design (Bill To design file, page 1)'))
# T2: list order in the Bill Invoices To window
m = json.load(open('../ev/296598/marks.json')); s3 = [x for x in m if x['n'] == 3][0]['marks']; b1 = [v // 2 for v in s3[1]['b']]
b = one_x('../ev/296598/Screenshot-3-list-open.png', '/tmp/claude-0/t2-qa.png'); cx = b1[0] - 2
print(pair('T2-list-order.png', '"Bill Invoices To" list: where the current payer is listed',
     b, (cx, 0, cx + 570, 290), [(2, b1[1], b1[2] + 2, b1[1] + b1[3])], 'QA site (9 Dec 2026): the current payer "BT-S1-2 Payer" is pinned\nsecond, before "Abbey Custom Harvesting" - not in A to Z order.',
     D + 'after-p1-buda-change-dialog-open.png', (438, 0, 1002, 290), [(3, 146, 562, 194)], 'Design: the current payer "A & J Truck & Trailer Repair" stays\nin its A to Z place, highlighted.', dlabel='The design (Bill To design file, page 1)'))
