# Plain-words precondition items for the Bill To release-day tests, built from the values read back on staging on 9 Dec 2026
# (records.json + records-p16.json readback + records-p17.json reports). Used by tms_write.py. Vladimir's three are not here.
import json, os
H = os.path.dirname(os.path.abspath(__file__))
def rd(f):
    p = os.path.join(H, f); return json.load(open(p)) if os.path.exists(p) else {}
R = rd('records.json'); B = rd('records-p16.json'); S = rd('records-p17.json')
MARKER = 'v26.48.3-a6f7622'
WHEN = 'on staging on 12/9/2026, before the Bill To release reached staging (staging build %s)' % MARKER
FOLDER = 'the QA team\'s Bill To before-values folder (build/bill-to-bv/staging-before in the test-case repository)'
SIGN = 'Sign in to staging (app.staging.shopview.com) as the shared Admin user, the user the before values were taken with (its role includes %s), at the location "Staging Heavy Duty - 9919". Run this on staging after the Bill To release has reached staging.'
SAME = 'Use the same user and the same location, and make sure the app\'s time-zone setting and your computer\'s time zone are both the same as when the before-release copy above was made (America/Edmonton, Mountain time) (and the same as-of date, where one applies).'
SIDE = 'In this same sitting, keep the before-release copy open side by side with the screen, and take a screenshot of both sides for each result.'
STD = 'AUTOMATION: HOLD - needs the before values taken on staging before Bill To reaches staging; run on staging after it arrives'
def b(k, f): return (B.get(k) or {}).get(f)
PRE, MARK = {}, {}

# 10000767 BT-REL-9
PRE[10000767] = [SIGN % "'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data'",
  'Customer "BT-REL-9 Payer" is the staging customer "%s", phone %s, billing itself. Work order BT-REL-9 is its work order %s, invoiced %s: invoice %s, invoice date %s, total $%s.' % (R['rel9Customer']['name'], b('rel9WO', 'billToPhone'), b('rel9WO', 'workOrder'), WHEN, b('rel9WO', 'invoice'), b('rel9WO', 'invoiceDate'), b('rel9WO', 'total')),
  'Its invoice PDF was saved %s: the file "BT-REL-9-invoice-before.pdf" in %s. It shows one "BILL TO" block naming "%s" and no "Customer" block.' % (WHEN, FOLDER, R['rel9Customer']['name']),
  SAME, SIDE]
MARK[10000767] = STD

# 10000880 BT-REL-3
PRE[10000880] = [SIGN % "'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data', and it can issue credits and open reports",
  'Make sure the app\'s time-zone setting matches your computer\'s time zone, and run the test around midday, so the credit issued today cannot fall on another day.',
  'Customer "BT-REL-3 Fleet" is the staging customer "%s". Work order BT-REL-3 is its work order %s, invoiced %s and not paid: invoice %s, invoice date %s, parts $%s before tax (GST $%s, total $%s).' % (R['rel3Customer']['name'], b('rel3WO', 'workOrder'), WHEN, b('rel3WO', 'invoice'), b('rel3WO', 'invoiceDate'), b('rel3WO', 'subtotal'), b('rel3WO', 'tax'), b('rel3WO', 'total')),
  'Its two parts are stock parts, so on screen they show by part number and description: "BT-REL-3 Part One" is part 1616-16-16, "1" MALE NPT X 1" MALE NPT STRAIGHT", at $260.00; "BT-REL-3 Part Two" is part 1616-20-20, "1-1/4" MALE NPT X 1-1/4" MALE NPT STRAIGHT", at $40.00. The invoice PDF saved %s is "BT-REL-3-invoice-before.pdf" in %s.' % (WHEN, FOLDER),
  '"%s" has no other sales on the day you run the test, so its sales figure for that day comes only from this credit (its only invoice is dated %s).' % (R['rel3Customer']['name'], b('rel3WO', 'invoiceDate'))]
MARK[10000880] = STD
