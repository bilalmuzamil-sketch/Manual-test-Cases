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

# 10000785 BT-REL-10
PRE[10000785] = [SIGN % "'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data', and it can open reports",
  'Customer for both work orders: the staging customer "%s". Work order BT-REL-10-1 is its work order %s and work order BT-REL-10-2 is its work order %s.' % (R['rel10Customer']['name'], b('rel10WO1', 'workOrder'), b('rel10WO2', 'workOrder')),
  'Written down %s: work order %s (invoice %s, %s) shows Total $%s, a payment "Dec 9, 2026 - Cash $50.00" and Balance $%s; work order %s (invoice %s, %s) is for one part, 1616-16-16, at $80.00, total $%s, and a store credit of $84.00 was issued from that invoice (credit CM2-4788, shown on the customer\'s Invoices tab as -$84.00, Unapplied).' % (WHEN, b('rel10WO1', 'workOrder'), b('rel10WO1', 'invoice'), b('rel10WO1', 'invoiceDate'), b('rel10WO1', 'total'), b('rel10WO1', 'balance'), b('rel10WO2', 'workOrder'), b('rel10WO2', 'invoice'), b('rel10WO2', 'invoiceDate'), b('rel10WO2', 'total')),
  'Sales By Customer (Reports → Sales By Customer, Date: Custom 12/09/2026 to 12/09/2026, Customer: "%s", Location: Staging Heavy Duty - 9919) read %s: the customer\'s line shows 2 sales, Parts Invoiced $280.00, Margin $277.12, Subtotal $280.00. In the steps, "the day work order BT-REL-10-2 was invoiced" is 12/9/2026.' % (R['rel10Customer']['name'], WHEN),
  'The screenshots taken before the release are in %s: "p16/01-rel10WO1-finance.png" (work order %s\'s Finance tab), "p16/02-rel10WO2-finance.png" (work order %s\'s Finance tab), "p22/03-rel10Customer-invoices-tab.png" (the credit) and "p17-sbc/07-sales-by-customer-today-rel10.png" (the report).' % (FOLDER, b('rel10WO1', 'workOrder'), b('rel10WO2', 'workOrder')),
  SAME, SIDE]
MARK[10000785] = STD

# 10000846 BT-REL-11 (QuickBooks side handed to ChatGPT)
PRE[10000846] = [SIGN % "'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data'",
  'Staging is connected to its QuickBooks Online company (Settings → QuickBooks), which you can sign in to in a second tab; use the company the QA lead names.',
  'Work order BT-REL-11 is work order %s of the staging customer "%s", invoiced %s: invoice %s, invoice date %s, total $%s. These were noted from its Finance tab with the same user and at the same location you use now.' % (b('rel11WO', 'workOrder'), R['rel11Customer']['name'], WHEN, b('rel11WO', 'invoice'), b('rel11WO', 'invoiceDate'), b('rel11WO', 'total')),
  '⚠ On 12/9/2026 this invoice had NOT reached QuickBooks: Reports → QB Unexported → Customers tab lists "Today Invoice Create S2-43583 Test-SV-12289 BT-REL-11 Customer" with the error "An application error has occurred while processing your request : System Failure Error: {0}." (the other invoices made that day show the same error). It must be in QuickBooks before Bill To reaches staging; ask the QA lead before running.',
  'Its QuickBooks customer and its QuickBooks copy (how many invoices have that number, amount, last-changed time) are written down before Bill To reaches staging by the ChatGPT check in %s, file "HANDOFF-CHATGPT-BILL-TO.md" (Part A); the QA lead keeps its result block.' % FOLDER,
  SAME, SIDE]
MARK[10000846] = STD + '; the invoice has not reached QuickBooks yet (QB Unexported error) - QA lead to decide; QuickBooks values: ChatGPT check, Part A'

# 10000857 BT-S19-4 (IBS)
PRE[10000857] = [SIGN % "'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data'",
  'The organization is connected to IBS. ⚠ On 12/9/2026 staging was NOT connected to IBS (Settings → IBS was not set up), so this precondition is not met on staging yet: ask the QA lead before running.',
  'Customer "BT-S19-4 Fleet" is the staging customer "%s". Its IBS account number in Edit Customer (field "IBS") is 1228904 (below: the old number). You need a second IBS account number to switch it to (below: the new number).' % R['s19Customer']['name'],
  'Work order BT-S19-4 is its work order %s, invoiced %s: invoice %s, invoice date %s, total $%s. Its invoice PDF was saved then: the file "BT-S19-4-invoice-before.pdf" in %s, and its "BILL TO" block reads "%s (IBS#: 1228904)". You use the same user and the same location as when that PDF was saved.' % (b('s19WO', 'workOrder'), WHEN, b('s19WO', 'invoice'), b('s19WO', 'invoiceDate'), b('s19WO', 'total'), FOLDER, R['s19Customer']['name']),
  SAME, SIDE]
MARK[10000857] = 'AUTOMATION: HOLD - needs the before values taken on staging before Bill To reaches staging; run on staging after it arrives; staging is not connected to IBS yet (QA lead to decide)'

# 10000860 BT-S19-2 (export before file)
PRE[10000860] = [SIGN % "'Invoicing & payments → View' and 'See Financial Data', and it can export invoices",
  'The before file was exported on staging on 12/9/2026, before the Bill To release reached staging, with Reports → Export Reports → Report Name "Customer Invoice" → Date range "Custom", Start 03/03/2022, End 03/03/2022 → Export. It is the file "BT-S19-2-before-03-03-2022.csv" in %s (below: the before file). Use the same Start and End dates.' % FOLDER,
  'That date range holds only two invoices, both made for this test for the staging customer "%s" with invoice date Mar 3, 2022: %s (work order %s, total $%s) and %s (work order %s, total $%s). The before file has 15 columns and 4 rows; its "Customer" column reads "%s" and its "Terms" column reads "COD" on every row. The range was empty before they were made.' % (R['s19xCustomer']['name'], b('s19x1', 'invoice'), b('s19x1', 'workOrder'), b('s19x1', 'total'), b('s19x2', 'invoice'), b('s19x2', 'workOrder'), b('s19x2', 'total'), R['s19xCustomer']['name']),
  'No invoice in that range was changed, paid, reversed or credited since, and "%s" was not renamed and did not have its credit term changed since the before file was taken.' % R['s19xCustomer']['name'],
  SAME, SIDE]
MARK[10000860] = STD

# 10000877 BT-REL-1
PRE[10000877] = [SIGN % "'Work orders → Create & Edit' and 'Part sales → Create & Edit'",
  'No setting for Bill To was changed on staging (Bill To has no feature flag).',
  'Customer "BT-REL-1 Fleet" is the staging customer "%s". Work order BT-REL-1 is its open work order %s, still an Estimate (estimate %s); part sale BT-REL-1 is its open part sale %s (Estimate, one part 1616-12-12 at $25.00).' % (R['rel1Customer']['name'], b('rel1WO', 'workOrder'), b('rel1WO', 'estimate'), R['rel1PartSale']['number']),
  'Totals written down %s, by the same user and at the same location you use now: work order %s Total $%s (estimate on its Finance tab); part sale %s Total $%s (Financial Info).' % (WHEN, b('rel1WO', 'workOrder'), b('rel1WO', 'total'), R['rel1PartSale']['number'], R['rel1PartSale']['total']),
  SAME, SIDE]
MARK[10000877] = STD

# 10000878 BT-REL-2
PRE[10000878] = [SIGN % "'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data', and it can open reports",
  'Customer "BT-REL-2 Fleet" is the staging customer "%s", phone %s. Work order BT-REL-2 is its work order %s, invoiced %s: invoice %s, invoice date %s.' % (R['rel2Customer']['name'], b('rel2WO', 'billToPhone'), b('rel2WO', 'workOrder'), WHEN, b('rel2WO', 'invoice'), b('rel2WO', 'invoiceDate')),
  'Written down then, by the same user, at the same location, with the same app time-zone setting and computer time zone: on the customer\'s Invoices tab the invoice shows Total $210.00 and Balance $210.00 (Unpaid); on A/R Aging Summary (As of: 12/09/2026, Customer: "%s", Location: All locations) the customer\'s Total is $210.00 (all Current). Use the same A/R Aging date, 12/09/2026.' % R['rel2Customer']['name'],
  'Its invoice PDF was saved then: the file "BT-REL-2-invoice-before.pdf" in %s (one "BILL TO" block naming "%s"). The customer\'s phone has not changed since.' % (FOLDER, R['rel2Customer']['name']),
  SAME, SIDE]
MARK[10000878] = STD

# 10005484 BT-REL-12
PRE[10005484] = [SIGN % "'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' (needed to take a payment) and 'See Financial Data'",
  'Customers "BT-REL-12 Original" and "BT-REL-12 New" are the staging customers "%s" and "%s", each billing itself. "%s" has Taxes set to "Exempt" in Edit Customer, so its invoice carries no tax.' % (R['rel12Original']['name'], R['rel12New']['name'], R['rel12Original']['name']),
  'Work order BT-REL-12 is work order %s for "%s", invoiced %s: invoice %s, total $%s, with nothing paid on it (its Invoices tab shows Balance $100.00, Unpaid).' % (b('rel12WO', 'workOrder'), R['rel12Original']['name'], WHEN, b('rel12WO', 'invoice'), b('rel12WO', 'total'))]
MARK[10005484] = STD
