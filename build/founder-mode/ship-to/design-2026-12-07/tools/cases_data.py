# Ship To "Design: " case drafts (worker B, 7 Dec 2026). Expected results come from PRD v21 where it speaks; where it is
# silent the design picture is the source (Rule 126.5). Each case names the design pictures to compare against.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE)
SM = json.load(open(os.path.join(BASE, 'work', 'shot-map.json')))
REL = 'build/founder-mode/ship-to/design-2026-12-07/'
FOLDER = 'Founder Mode (September 2026) > Ship To > Design — how it looks'
AUTO = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026'
HOLD = 'AUTOMATION: HOLD - waiting on the PO (design question)'
def T(s): return 'SV-%d' % (13626 + s)
def refs(*groups):  # groups: (story, 'S1-R1 S1-N3')
    return ', '.join('%s (%s)' % (T(s), c) for s, c in groups)
def pics(*figs): return [REL + SM[f - 1]['shot'] for f in figs]
DESK = 'Use a desktop browser window 1440 pixels wide, at 100% zoom.'
TAXES = 'Make sure the organization has the taxes "GST" at 5% and "HST BC" at 12%, and that the test location\'s own tax is "GST" (5%).'
def sign(p): return 'Sign in as a user whose role has %s, at the test location.' % p
CCE = "'Customers → View' and 'Customers → Create & Edit'"
WCE = "'Work orders → Create & Edit'"
BOTH = "'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'"
DOCS = "'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data'"
LT = '[less-than sign]'; GT = '[greater-than sign]'
LTNOTE = 'Where this test writes [less-than sign] or [greater-than sign], type, or look for, the less-than or greater-than character itself; the test case tool cannot display those two characters.'
DESIGNSET = "the organization's document design setting (the setting that switches invoices and estimates between the modern and legacy layouts)"
C = []
def case(n, title, pre, steps, exp, rf, figs, held=False, hold_reason=None):
    assert len(steps) == len(exp), (n, len(steps), len(exp))
    ps = pics(*figs)
    pre = list(pre) + ['Open the attached picture%s %s at 100%% zoom beside the screen.' % ('s' if len(ps) > 1 else '', ', '.join(os.path.basename(p) for p in ps))]
    C.append(dict(key='ST-D-%02d' % n, action='create', tms_id=None, folder_path=FOLDER, title=title, preconditions=pre,
                  steps=steps, expected=[dict(step=i + 1, results=r) for i, r in enumerate(exp)],
                  automation=HOLD if held else AUTO, refs=rf, pictures=ps, held=held, hold_reason=hold_reason))

def cust(n, extra=''):
    return 'Have a customer created for this test, "ST-D-%d Marine", with a full Canadian address on file%s.' % (n, extra)
def saved(n, rows, default=None):
    s = 'Give "ST-D-%d Marine" these saved Ship To addresses (Edit Customer > Ship To > Add Address, then Save): %s.' % (n, '; '.join(rows))
    if default: s += ' Pick "%s" in Edit Customer\'s Ship To field and save, so it is the default.' % default
    return s
KEL = lambda n: '"ST-D-%d Kelowna Yard" (1855 Kirschner Road, Kelowna, British Columbia V1Y 4N7, Contact Phone (250) 555-0142, Taxes "HST BC (12%%)")' % n
CAL = lambda n: '"ST-D-%d Calgary Yard" (7220 Fisher Street SE, Calgary, Alberta T2H 2H8, Taxes "GST (5%%)")' % n
PEN = lambda n: '"ST-D-%d Penticton job site" (2150 Dartmouth Drive, Penticton, British Columbia V2A 7W6, Taxes "HST BC (12%%)")' % n
VER = lambda n: '"ST-D-%d Vernon Yard" (3400 30 Avenue, Vernon, British Columbia V1T 2C8, Taxes "HST BC (12%%)")' % n
WO = lambda n, extra='': 'Have an open work order created for this test for "ST-D-%d Marine", "ST-D-%d-1"%s.' % (n, n, extra)

# ---------------- Page 2: customer ----------------
case(1, 'Design: Customer page shows the default Ship To line with a Change link',
 [sign(CCE), DESK, cust(1), saved(1, [PEN(1)], 'ST-D-1 Penticton job site')],
 ['Open the customer page of "ST-D-1 Marine".', 'Resize the browser window to 1536 pixels wide.'],
 [['After the IBS line the left card shows a bold label "Ship To", the same size and weight as the bold "IBS" label above it.',
   'Under it the address reads "ST-D-1 Penticton job site · 2150 Dartmouth Drive · Penticton, British Columbia V2A 7W6", in that order, with " · " between the name, the street and the city part.',
   'A blue "Change" link follows the last word of the address.',
   'The text stays inside the card: nothing runs over the Contacts and Assets counts below it.'],
  ['The Ship To line and "Change" keep the same order and nothing in the card overlaps or is cut off.']],
 refs((2, 'S2-R1 S2-R2')), [1, 2, 120])
case(2, 'Design: Customer with no default Ship To shows no Ship To line',
 [sign(CCE), DESK, cust(2, ' and no saved Ship To addresses')],
 ['Open the customer page of "ST-D-2 Marine".'],
 [['The left card shows Address, Phone, Credit term, Credit limit, Sales Representative, Website and IBS, then the Contacts and Assets counts.',
   'No "Ship To" label and no "Change" link appear anywhere on the card.']],
 refs((2, 'S2-N1')), [107, 108])
case(3, 'Design: Without Customers Create & Edit the Ship To line shows with no Change',
 [sign("'Customers → View' but not 'Customers → Create & Edit'"), DESK, cust(3), saved(3, [PEN(3)], 'ST-D-3 Penticton job site') + ' (an admin does this setup).'],
 ['Open the customer page of "ST-D-3 Marine".'],
 [['The card shows the bold label "Ship To" and "ST-D-3 Penticton job site · 2150 Dartmouth Drive · Penticton, British Columbia V2A 7W6".',
   'No "Change" link shows after the address.',
   'No edit icon shows at the top right of the card.']],
 refs((2, 'S2-N2')), [14])
case(4, 'Design: Change opens the Ship To window with the help line above the field',
 [sign(CCE), DESK, cust(4), saved(4, [PEN(4), CAL(4), KEL(4)], 'ST-D-4 Penticton job site'), TAXES],
 ['Open the customer page of "ST-D-4 Marine".', 'Click "Change" beside the Ship To address.', 'Click the "Ship To" field in the window.'],
 [['The card shows the Ship To line with "Change".'],
  ['A window titled "Ship To" opens with a blue X at its top right.',
   'Above the field a grey line reads "New work orders and part sales for ST-D-4 Marine will ship to this address. Existing ones don\'t change."',
   'The field is labelled "Ship To" and reads "ST-D-4 Penticton job site", with a down arrow at its right.',
   'At the bottom right are a grey "Cancel" button and a blue "Save" button.'],
  ['A list opens under the field: first "ST-D-4 Marine" with grey "This customer" under it.',
   'Then the saved addresses: "ST-D-4 Calgary Yard" with grey "Calgary, AB · GST (5%)", "ST-D-4 Kelowna Yard" with grey "Kelowna, BC · HST BC (12%)" and "ST-D-4 Penticton job site" with grey "Penticton, BC · HST BC (12%)", each with a pencil icon at its right.',
   '"ST-D-4 Penticton job site" has a blue check mark at its left, blue text and a light-blue background.',
   'A thin divider line, then "+ Add Address" as the last row.']],
 refs((2, 'S2-R2 S2-R3 S2-R4'), (6, 'S6-R1 S6-R2 S6-R3')), [12, 13])
case(5, 'Design: Ship To window asks before closing after a new pick',
 [sign(CCE), DESK, cust(5), saved(5, [PEN(5), CAL(5)], 'ST-D-5 Penticton job site')],
 ['Open the customer page of "ST-D-5 Marine".', 'Click "Change" beside the Ship To address.', 'Click the "Ship To" field.', 'Click "ST-D-5 Calgary Yard".', 'Click the X at the top right of the "Ship To" window.'],
 [['The card shows the Ship To line with "Change".'], ['The "Ship To" window opens.'], ['The Ship To list opens.'], ['The field reads "ST-D-5 Calgary Yard" and the window stays open.'],
  ['A second window titled "Confirmation" opens on top, with a blue X at its top right.',
   'It reads "Are you sure you want to close this dialog?"',
   'At its bottom right are a grey "Cancel" button and a blue "Close" button.']],
 refs((2, 'S2-R7')), [12, 28])
case(6, 'Design: New Customer shows Ship To after Bill Invoices To',
 [sign(CCE), DESK, 'Start on the Customers page.'],
 ['Click "New Customer".', 'Resize the browser window to 1536 pixels wide.'],
 [['The "New Customer" window shows, in order: Name *, Phone, Address 1 (with a + at its right), City beside ZIP/Postal Code, State/Province beside Country, "Bill Invoices To", "Ship To", then Notes.',
   'The "Ship To" field is full width, reads "This customer" and has a down arrow at its right, like "Bill Invoices To".',
   'No help line shows under the "Ship To" field.',
   'If a Sales Representative field shows in the window, it sits directly below "Ship To".'],
  ['The fields keep the same order and nothing in the window wraps, overlaps or is cut off.']],
 refs((1, 'S1-R1 S1-N3')), [3, 4])
case(7, 'Design: Edit Customer shows Ship To with its help line',
 [sign(CCE), DESK, cust(7), saved(7, [PEN(7)], 'ST-D-7 Penticton job site')],
 ['Open the customer page of "ST-D-7 Marine".', 'Click the edit icon at the top right of the customer card.'],
 [['The card shows the Ship To line.'],
  ['In "Edit Customer", "Ship To" sits directly under "Bill Invoices To" and its help line, and directly above "Sales Representative".',
   'The field reads "ST-D-7 Penticton job site".',
   'Under it a grey line reads "New work orders and part sales ship to this address. Existing ones don\'t change."',
   'The help line has the same small grey style as the line under "Bill Invoices To".']],
 refs((1, 'S1-R1 S1-R2')), [6, 7])
case(8, 'Design: Edit Customer Ship To list shows rows, check mark and pencils',
 [sign(CCE), DESK, TAXES, cust(8), saved(8, [VER(8), CAL(8), PEN(8), KEL(8)], 'ST-D-8 Penticton job site')],
 ['Open "Edit Customer" for "ST-D-8 Marine".', 'Click the "Ship To" field.'],
 [['The "Ship To" field reads "ST-D-8 Penticton job site".'],
  ['The list\'s first row is "ST-D-8 Marine" with grey "This customer" under it.',
   'The saved addresses follow A to Z: "ST-D-8 Calgary Yard" ("Calgary, AB · GST (5%)"), "ST-D-8 Kelowna Yard" ("Kelowna, BC · HST BC (12%)"), "ST-D-8 Penticton job site" ("Penticton, BC · HST BC (12%)"), "ST-D-8 Vernon Yard" ("Vernon, BC · HST BC (12%)").',
   'Each saved row has its name on line 1 and the grey city, two-letter province and tax on line 2, and a pencil icon at its right.',
   '"ST-D-8 Penticton job site" has a blue check mark at its left, blue text on a light-blue background.',
   'A thin divider line, then "+ Add Address" as the last row; the customer row has no pencil.']],
 refs((1, 'S1-R3'), (6, 'S6-R1 S6-R2 S6-R3'), (5, 'S5-R8')), [8])
case(9, 'Design: Counter Sale shows the Ship To field disabled on This customer',
 [sign(CCE), DESK, 'Use the organization\'s Counter Sale customer.'],
 ['Open "Edit Customer" for the Counter Sale customer.', 'Click the "Ship To" field.'],
 [['The "Ship To" field is greyed out, with a lighter label and arrow than the fields around it, and reads "This customer".'],
  ['No list opens and the field still reads "This customer".']],
 refs((1, 'S1-N2')), [15])
case(10, 'Design: Typing a name in Add Address lists other customers\' addresses',
 [sign(BOTH), DESK, TAXES, cust(10),
  'Have a second customer created for this test, "ST-D-10 Abbeyfield Harvesting", with address 992 Villa Curve Suite 233, Smithmouth, New Brunswick E3B 1A1, and one saved Ship To address "ST-D-10 Drop Ship Location" (422 Macaw Avenue, Vancouver, British Columbia V6B 1A1, Taxes "HST BC (12%)").',
  'Have a third customer created for this test, "ST-D-10 Abbeyfield Tree Service", with address 5493 Jason Views, Kamloops, British Columbia V2C 1A1.'],
 ['Open "Edit Customer" for "ST-D-10 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "abbeyfield" in Name.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['The "Add Address" window opens with an empty Name.'],
  ['Under Name a list opens headed "FROM OTHER CUSTOMERS" in small grey capital letters.',
   'Rows, in this order: bold "ST-D-10 Abbeyfield Harvesting" over grey "992 Villa Curve Suite 233, Smithmouth, NB"; bold "ST-D-10 Abbeyfield Harvesting" followed by normal-weight " · ST-D-10 Drop Ship Location" over grey "422 Macaw Avenue, Vancouver, BC · Tax: HST BC (12%)"; bold "ST-D-10 Abbeyfield Tree Service" over grey "5493 Jason Views, Kamloops, BC".',
   'No row is highlighted.',
   'The list sits over the fields below Name; the Name field and the window title do not move.']],
 refs((6, 'S6-R4 S6-R5 S6-R7 S6-R8 S6-R13')), [9, 39])
case(11, 'Design: A picked suggestion fills the window and shows the Copied from line',
 [sign(BOTH), DESK, TAXES, cust(11),
  'Have a second customer created for this test, "ST-D-11 Abbeyfield Harvesting", with one saved Ship To address "ST-D-11 Drop Ship Location" (422 Macaw Avenue, Vancouver, British Columbia V6B 1A1, Taxes "HST BC (12%)").'],
 ['Open "Edit Customer" for "ST-D-11 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "abbeyfield" in Name.', 'Click the row "ST-D-11 Abbeyfield Harvesting · ST-D-11 Drop Ship Location".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['The "Add Address" window opens.'], ['The "FROM OTHER CUSTOMERS" list shows the row.'],
  ['Name reads "ST-D-11 Drop Ship Location".',
   'Directly under Name a small grey line reads "Copied from ST-D-11 Abbeyfield Harvesting. Edit anything; ST-D-11 Abbeyfield Harvesting won\'t change.", with the first customer name in bold.',
   'Address 1 "422 Macaw Avenue", City "Vancouver", ZIP/Postal Code "V6B 1A1", State/Province "British Columbia", Country "Canada", Taxes "HST BC (12%)".',
   'Every field stays editable.']],
 refs((6, 'S6-R9 S6-R12')), [10, 40])
case(12, 'Design: A new address held in Edit Customer is listed before Save',
 [sign(BOTH), DESK, TAXES, cust(12), saved(12, [CAL(12), PEN(12)], 'ST-D-12 Penticton job site')],
 ['Open "Edit Customer" for "ST-D-12 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "ST-D-12 Vancouver Dock" in Name.', 'Type "422 Macaw Avenue" in Address 1.', 'Type "Vancouver" in City.', 'Type "V6B 1A1" in ZIP/Postal Code.', 'Pick "British Columbia" in State/Province.', 'Click "Save" in the "Add Address" window.', 'Click the "Ship To" field of "Edit Customer".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens.'], ['Name reads "ST-D-12 Vancouver Dock".'], ['Address 1 is filled.'], ['City is filled.'], ['ZIP/Postal Code reads "V6B 1A1".'], ['State/Province reads "British Columbia".'],
  ['"Add Address" closes and "Edit Customer" stays open with its own Save not yet clicked.'],
  ['The list shows the customer row, "ST-D-12 Calgary Yard", "ST-D-12 Penticton job site" (checked), then "ST-D-12 Vancouver Dock" with grey "Vancouver, BC" and a pencil, listed last before the divider and "+ Add Address".']],
 refs((1, 'S1-R6')), [11])

# ---------------- Page 3: Add / Edit Address window ----------------
case(13, 'Design: Add Address window shows its fields in order',
 [sign(BOTH), DESK, cust(13, ' in Canada')],
 ['Open "Edit Customer" for "ST-D-13 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Click the + at the right of Address 1.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'],
  ['A window titled "Add Address" opens over "Edit Customer", with a blue X at its top right.',
   'Fields in order: "Name *"; "Address 1 *" with a + at its right; "City *" beside "ZIP/Postal Code *"; "State/Province *" with a down arrow beside "Country", which reads "Canada"; "Contact Phone"; "Taxes", which reads "Default Tax Settings".',
   'At the bottom right are a grey "Cancel" button and a blue "Save" button; there is no "Delete".'],
  ['An "Address 2" field appears directly under Address 1, with a grey x at its right, and the + is gone.']],
 refs((3, 'S3-R1 S3-R2 S3-R3 S3-R14 S3-R19')), [16, 17])
case(14, 'Design: State/Province searches as you type and Country pins Canada and US',
 [sign(BOTH), DESK, cust(14, ' in Canada')],
 ['Open "Edit Customer" for "ST-D-14 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "alb" in State/Province.', 'Click "Alberta".', 'Click the Country field.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens.'], ['A list under State/Province shows one row, "Alberta".'], ['State/Province reads "Alberta".'],
  ['The country list shows "Canada" first, with a blue check mark and highlight, then "United States".',
   'A thin divider line follows, then the other countries A to Z, starting "Afghanistan", "Åland Islands", "Albania", "Algeria".']],
 refs((3, 'S3-R5 S3-R7')), [17, 18])
case(15, 'Design: Taxes lists Default Tax Settings first, then the shop\'s taxes',
 [sign(BOTH), DESK, TAXES, cust(15)],
 ['Open "Edit Customer" for "ST-D-15 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Click the Taxes field.', 'Click "GST (5%)".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens with Taxes reading "Default Tax Settings".'],
  ['The list\'s first row is "Default Tax Settings", in blue on a light-blue background.',
   'The organization\'s taxes follow A to Z, each as name and total rate in brackets, including "GST (5%)" and "HST BC (12%)".'],
  ['Taxes reads "GST (5%)".']],
 refs((4, 'S4-R1')), [19, 20])
case(16, 'Design: Taxes is disabled without Work orders Create & Edit',
 [sign("'Customers → View' and 'Customers → Create & Edit' but not 'Work orders → Create & Edit'"), DESK, cust(16)],
 ['Open "Edit Customer" for "ST-D-16 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Click the Taxes field.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'],
  ['"Add Address" opens; Taxes is greyed out, with a lighter label and arrow than Contact Phone above it, and reads "Default Tax Settings".'],
  ['No list opens and Taxes still reads "Default Tax Settings".']],
 refs((4, 'S4-N1')), [21])
case(17, 'Design: Used-before hint shows in grey under Taxes',
 [sign(BOTH), DESK, TAXES, cust(17),
  'Have a second customer created for this test, "ST-D-17 Other", and an open work order for it whose Customer card "Ship To" is a one-off address "ST-D-17 Old Dock" at 200 Ridge Street, Iqaluit, Nunavut X0A 9Z9, Taxes "HST BC (12%)" (added with Add Address, "Save to this customer\'s Ship To addresses" unticked).'],
 ['Open "Edit Customer" for "ST-D-17 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "ST-D-17 New Dock" in Name.', 'Type "1500 Water Street" in Address 1.', 'Type "Iqaluit" in City.', 'Type "X0A 9Z9" in ZIP/Postal Code.', 'Pick "Nunavut" in State/Province.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens.'], ['Name is filled.'], ['Address 1 is filled.'], ['City is filled.'], ['ZIP/Postal Code reads "X0A 9Z9".'],
  ['Directly under Taxes a small grey line reads "Used before in X0A 9Z9: HST BC (12%)".', 'Taxes still reads "Default Tax Settings".']],
 refs((4, 'S4-R3')), [22])
case(18, 'Design: Saving empty fields shows Required in red under each one',
 [sign(BOTH), DESK, cust(18)],
 ['Open "Edit Customer" for "ST-D-18 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Click "Save" in the "Add Address" window.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens with empty fields.'],
  ['Name, Address 1, City and ZIP/Postal Code each get a red border, a red label and a red round "!" icon at their right.',
   'State/Province gets a red border and red label.',
   'A red "Required" shows directly under each of those five fields.',
   'Country, Contact Phone and Taxes stay in their normal colours, and the window stays open.']],
 refs((3, 'S3-N1')), [23])
case(19, 'Design: A wrong-shape Canadian postal code shows its red message',
 [sign(BOTH), DESK, cust(19, ' in Canada')],
 ['Open "Edit Customer" for "ST-D-19 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "ST-D-19 Shop Yard" in Name.', 'Type "1960 Spall Road" in Address 1.', 'Type "Kelowna" in City.', 'Type "V1Y 4R" in ZIP/Postal Code.', 'Pick "British Columbia" in State/Province.', 'Click "Save".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens with Country "Canada".'], ['Name is filled.'], ['Address 1 is filled.'], ['City is filled.'], ['ZIP/Postal Code reads "V1Y 4R".'], ['State/Province is filled.'],
  ['ZIP/Postal Code gets a red border, red label and red "!" icon, with red "Enter a valid postal code" under it.', 'No other field is red and the window stays open.']],
 refs((3, 'S3-N2 S3-R9')), [24])
case(20, 'Design: A wrong-shape US ZIP code shows its red message',
 [sign(BOTH), DESK, cust(20)],
 ['Open "Edit Customer" for "ST-D-20 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "ST-D-20 Spokane Yard" in Name.', 'Type "4410 East Trent Avenue" in Address 1.', 'Type "Spokane" in City.', 'Pick "United States" in Country.', 'Pick "Washington" in State/Province.', 'Type "9920" in ZIP/Postal Code.', 'Click "Save".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens.'], ['Name is filled.'], ['Address 1 is filled.'], ['City is filled.'], ['Country reads "United States".'], ['State/Province reads "Washington".'], ['ZIP/Postal Code reads "9920".'],
  ['ZIP/Postal Code gets a red border, red label and red "!" icon, with red "Enter a valid ZIP code" under it.', 'The window stays open.']],
 refs((3, 'S3-N2 S3-R9')), [25])
case(21, 'Design: A duplicate address shows Already saved as under Address 1',
 [sign(BOTH), DESK, TAXES, cust(21), saved(21, [KEL(21)])],
 ['Open "Edit Customer" for "ST-D-21 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "ST-D-21 Shop Yard" in Name.', 'Type "1855 kirschner road" in Address 1.', 'Type "Kelowna" in City.', 'Type "v1y4n7" in ZIP/Postal Code.', 'Pick "British Columbia" in State/Province.', 'Click "Save".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens.'], ['Name is filled.'], ['Address 1 reads "1855 kirschner road".'], ['City is filled.'], ['ZIP/Postal Code reads "v1y4n7".'],
  ['ZIP/Postal Code now reads "V1Y 4N7" (capitals, one space).'],
  ['Address 1 gets a red border, red label and red "!" icon, with red "Already saved as ST-D-21 Kelowna Yard" directly under it.', 'The window stays open.']],
 refs((3, 'S3-N3 S3-N4 S3-R10')), [26])
case(22, 'Design: The customer\'s own address offers Keep This Address or Use This Customer',
 [sign(BOTH), DESK, 'Have a customer created for this test, "ST-D-22 Marine", with address 4100 Lakeshore Road, Apt. 12, Kelowna, British Columbia V1W 1V7.'],
 ['Open "Edit Customer" for "ST-D-22 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "ST-D-22 Home" in Name.', 'Type "4100 Lakeshore Road" in Address 1.', 'Click the + at the right of Address 1.', 'Type "Apt. 12" in Address 2.', 'Type "Kelowna" in City.', 'Type "V1W 1V7" in ZIP/Postal Code.', 'Pick "British Columbia" in State/Province.', 'Click "Save".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens.'], ['Name is filled.'], ['Address 1 is filled.'], ['Address 2 shows.'], ['Address 2 is filled.'], ['City is filled.'], ['ZIP/Postal Code is filled.'], ['State/Province is filled.'],
  ['The window keeps its title "Add Address" and now shows only the text "This is the customer\'s own address. Use This customer instead?"',
   'At the bottom right are a grey "Keep This Address" button and a blue "Use This Customer" button.']],
 refs((3, 'S3-R17')), [27])
case(23, 'Design: Closing Add Address with changes asks for confirmation',
 [sign(BOTH), DESK, cust(23)],
 ['Open "Edit Customer" for "ST-D-23 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "ST-D-23 Dock" in Name.', 'Click the X at the top right of "Add Address".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens.'], ['Name reads "ST-D-23 Dock".'],
  ['A window titled "Confirmation" opens on top of "Add Address", with a blue X at its top right.', 'It reads "Are you sure you want to close this dialog?"', 'At its bottom right are a grey "Cancel" button and a blue "Close" button.']],
 refs((3, 'S3-R16')), [28])
case(24, 'Design: Edit Address shows a red Delete at the bottom left',
 [sign(BOTH), DESK, TAXES, cust(24), saved(24, [KEL(24)])],
 ['Open "Edit Customer" for "ST-D-24 Marine".', 'Click the "Ship To" field.', 'Click the pencil icon on "ST-D-24 Kelowna Yard".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'],
  ['A window titled "Edit Address" opens with the saved values: Name "ST-D-24 Kelowna Yard", Address 1 "1855 Kirschner Road", City "Kelowna", ZIP/Postal Code "V1Y 4N7", State/Province "British Columbia", Country "Canada", Contact Phone "(250) 555 - 0142", Taxes "HST BC (12%)".',
   'A solid red "Delete" button with white text sits at the bottom left.',
   'A grey "Cancel" and a blue "Save" button sit at the bottom right.']],
 refs((3, 'S3-R14 S3-R11'), (5, 'S5-R8')), [29])
case(25, 'Design: Delete asks first, naming the address in quotes',
 [sign(BOTH), DESK, TAXES, cust(25), saved(25, [KEL(25)])],
 ['Open "Edit Customer" for "ST-D-25 Marine".', 'Click the "Ship To" field.', 'Click the pencil icon on "ST-D-25 Kelowna Yard".', 'Click "Delete".'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Edit Address" opens.'],
  ['A window titled "Confirmation" opens on top, with a blue X.', 'It reads "Are you sure you want to delete the Ship To address "ST-D-25 Kelowna Yard"? Documents that already use it keep it."', 'At its bottom right are a grey "Cancel" button and a red "Delete" button.']],
 refs((3, 'S3-R15')), [30])
case(26, 'Design: Editing a one-off address on a work order shows no Delete',
 [sign(BOTH), DESK, TAXES, cust(26), WO(26, ' whose Customer card "Ship To" is a one-off address "ST-D-26 Boat Launch" at 13211 Lakeshore Drive, Summerland, British Columbia V0H 1Z7, Taxes "HST BC (12%)" (added with Add Address, "Save to this customer\'s Ship To addresses" unticked)')],
 ['Open work order "ST-D-26-1".', 'Click the "Ship To" field on the Customer card.', 'Click the pencil icon on "ST-D-26 Boat Launch".'],
 [['The card shows "Ship To" "ST-D-26 Boat Launch" with the hint line "13211 Lakeshore Drive, Summerland".'], ['The Ship To list opens.'],
  ['A window titled "Edit Address" opens with the one-off\'s values.', 'Only a grey "Cancel" and a blue "Save" button show at the bottom right; there is no "Delete" and no "Save to this customer\'s Ship To addresses" checkbox.']],
 refs((3, 'S3-N5'), (5, 'S5-R7')), [31])
case(27, 'Design: Editing an address open documents use asks Update them too',
 [sign(BOTH), DESK, TAXES, cust(27), saved(27, [KEL(27)]),
  'Have one open work order (status Approved) and two estimates created for this test for "ST-D-27 Marine", each with "ST-D-27 Kelowna Yard" picked in its Customer card "Ship To" field; note their numbers.'],
 ['Open "Edit Customer" for "ST-D-27 Marine".', 'Click the "Ship To" field.', 'Click the pencil icon on "ST-D-27 Kelowna Yard".', 'Change Address 1 to "1857 Kirschner Road".', 'Click "Save" in the "Edit Address" window.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Edit Address" opens.'], ['Address 1 reads "1857 Kirschner Road".'],
  ['The window keeps its title "Edit Address" and reads "1 open work order and 2 estimates use ST-D-27 Kelowna Yard. Update them too?"',
   'Under it a bulleted list: "Work order" followed by the work order\'s number, then "Estimate" followed by each estimate\'s number.',
   'Under the list a small grey line reads "Invoiced documents never change."',
   'At the bottom right are a grey "Just The Saved Address" button and a blue "Update All" button.']],
 refs((10, 'S10-R1 S10-R2')), [32])
case(28, 'Design: Documents the user cannot edit show a grey note and no Update All',
 [sign("'Customers → View' and 'Customers → Create & Edit' but not 'Work orders → Create & Edit'"), DESK, cust(28), saved(28, [KEL(28)]) + ' (an admin does this setup).',
  'Have one open work order created for this test for "ST-D-28 Marine" with "ST-D-28 Kelowna Yard" picked in its Customer card "Ship To" field (an admin does this); note its number.'],
 ['Open "Edit Customer" for "ST-D-28 Marine".', 'Click the "Ship To" field.', 'Click the pencil icon on "ST-D-28 Kelowna Yard".', 'Change Address 1 to "1857 Kirschner Road".', 'Click "Save" in the "Edit Address" window.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Edit Address" opens.'], ['Address 1 reads "1857 Kirschner Road".'],
  ['The window reads "1 open work order uses ST-D-28 Kelowna Yard. Update it too?"',
   'The bullet "Work order" with its number is followed by grey "(you can\'t edit it, so it keeps the old address)".',
   'The only button is a grey "Just The Saved Address"; there is no "Update All".']],
 refs((10, 'S10-N1 S10-N2')), [33])
case(29, 'Design: On a phone the Ship To list and Add Address fit one column',
 [sign(BOTH), 'Use a phone, or a desktop browser narrowed to 390 pixels wide.', TAXES, cust(29), saved(29, [CAL(29), KEL(29)]), WO(29, ' with "ST-D-29 Kelowna Yard" picked in its Customer card "Ship To" field')],
 ['Open work order "ST-D-29-1".', 'Tap the "Ship To" field on the Customer card.', 'Tap "Add Address".'],
 [['The work order opens in the phone layout; the Customer card shows "Ship To" "ST-D-29 Kelowna Yard" with the hint "1855 Kirschner Road, Kelowna".'],
  ['The list opens over the card and stays inside the screen: customer row, "ST-D-29 Calgary Yard" and "ST-D-29 Kelowna Yard" (checked), each with its two lines and pencil, a divider and "+ Add Address".', 'The tax at the end of each row\'s second line is fully visible.'],
  ['"Add Address" shows one column: Name *, Address 1 * with +, City *, ZIP/Postal Code *, State/Province *, Country, Contact Phone, Taxes, each full width.',
   'The ticked checkbox "Save to this customer\'s Ship To addresses" sits under Taxes.',
   'A full-width grey "Cancel" button sits above a full-width blue "Save" button, and nothing runs off the screen sideways.']],
 refs((3, 'S3 form factor'), (6, 'S6-R2'), (5, 'S5-R4')), [34])

# ---------------- Page 4: work order ----------------
case(30, 'Design: Work order Customer card shows Ship To under Bill To with a hint line',
 [sign(BOTH), DESK, TAXES, cust(30), saved(30, [KEL(30)]), WO(30, ' with "ST-D-30 Kelowna Yard" picked in its Customer card "Ship To" field')],
 ['Open work order "ST-D-30-1".'],
 [['After "Authorizer" the Customer card shows "Bill To" with "This customer", then "Ship To".',
   '"Ship To" is a small grey label like "Authorizer", with the value "ST-D-30 Kelowna Yard" under it in normal text.',
   'Under the value a smaller grey hint line reads "1855 Kirschner Road, Kelowna".',
   'The hint line stays inside the card and the asset card below does not overlap it.']],
 refs((5, 'S5-R1 S5-R2')), [35, 36])
case(31, 'Design: Card Ship To reading This customer has no hint line',
 [sign(BOTH), DESK, cust(31, ' and no saved Ship To addresses'), WO(31)],
 ['Open work order "ST-D-31-1".'],
 [['The Customer card shows "Bill To" "This customer", then "Ship To" "This customer".', 'No grey hint line shows under "This customer".']],
 refs((5, 'S5-R2')), [42, 111, 112, 50])
case(32, 'Design: Work order Ship To list is 320 pixels wide with the tax on line 2',
 [sign(BOTH), DESK, TAXES, cust(32), saved(32, [PEN(32), CAL(32), KEL(32), VER(32)]), WO(32, ' with "ST-D-32 Kelowna Yard" picked in its Customer card "Ship To" field')],
 ['Open work order "ST-D-32-1".', 'Click the "Ship To" field on the Customer card.'],
 [['The card shows "Ship To" "ST-D-32 Kelowna Yard".'],
  ['The list opens over the page, wider than the Customer card, and overlaps the Lines area without moving it.',
   'Rows: "ST-D-32 Marine" with grey "This customer"; "ST-D-32 Calgary Yard", "ST-D-32 Kelowna Yard", "ST-D-32 Penticton job site", "ST-D-32 Vernon Yard", each with grey "City, two-letter province · tax" on line 2 and a pencil at the right.',
   '"ST-D-32 Kelowna Yard" has the blue check mark and light-blue background.',
   'A divider, then "+ Add Address" last.',
   'The fields of the card under and above the list keep their places.']],
 refs((5, 'S5-R3'), (6, 'S6-R1 S6-R2 S6-R3')), [38])
case(33, 'Design: Long and special-character names stay inside the Ship To list and card',
 [sign(BOTH), DESK, TAXES, LTNOTE, cust(33),
  saved(33, ['"ST-D-33 Northern Plains Heavy Truck and Trailer Service Yard Number Two" (100 Main Street, Fort Saskatchewan, Alberta T8L 1A1, Taxes "GST (5%)")',
             '"ST-D-33 NorthernPlainsHeavyTruckAndTrailerServiceYardNumberThree" (200 Main Street, Fort Saskatchewan, Alberta T8L 1A2, Taxes "GST (5%)")',
             '"ST-D-33 A&B O\'Neil %s1%s & Sons" with one double-quote character typed at the end of the name (300 Main Street, Fort Saskatchewan, Alberta T8L 1A3, Taxes "GST (5%%)")' % (LT, GT)]),
  'If the Name field stops before the end of a name, use the longest name it takes.',
  WO(33, ' with the no-spaces address "ST-D-33 NorthernPlains…Three" picked in its Customer card "Ship To" field')],
 ['Open work order "ST-D-33-1".', 'Click the "Ship To" field on the Customer card.', 'Press Escape.'],
 [['The card\'s Ship To value stays inside the card: it wraps or ends in "…", never running past the card\'s right edge or over the hint line "200 Main Street, Fort Saskatchewan".'],
  ['Each long name shows on one line ending in "…"; no name runs over the row below or past the list\'s right edge.',
   'Line 2 of each row wraps if needed, and "GST (5%)" is fully visible on every row.',
   'The special-character name shows &, \', ' + LT + ', ' + GT + ' and the double quote exactly as typed.'],
  ['The list closes and the card looks as it did in step 1.']],
 refs((6, 'S6-R2'), (5, 'S5-R2')), [38, 117])
case(34, 'Design: Work order Add Address shows the Save to customer checkbox ticked',
 [sign(BOTH), DESK, cust(34), WO(34)],
 ['Open work order "ST-D-34-1".', 'Click the "Ship To" field on the Customer card.', 'Click "Add Address".'],
 [['The card shows "Ship To" "This customer".'], ['The Ship To list opens.'],
  ['"Add Address" opens with the usual fields and Taxes reading "Default Tax Settings".',
   'Under Taxes a blue ticked checkbox reads "Save to this customer\'s Ship To addresses".',
   'A grey "Cancel" and a blue "Save" button sit at the bottom right.']],
 refs((5, 'S5-R4')), [41])
case(35, 'Design: Other customers\' addresses are suggested in a work order\'s Add Address',
 [sign(BOTH), DESK, TAXES, cust(35), WO(35),
  'Have a second customer created for this test, "ST-D-35 Abbeyfield Harvesting", with one saved Ship To address "ST-D-35 Drop Ship Location" (422 Macaw Avenue, Vancouver, British Columbia V6B 1A1, Taxes "HST BC (12%)").'],
 ['Open work order "ST-D-35-1".', 'Click the "Ship To" field on the Customer card.', 'Click "Add Address".', 'Type "abbeyfield" in Name.', 'Click the row "ST-D-35 Abbeyfield Harvesting · ST-D-35 Drop Ship Location".'],
 [['The card shows "Ship To".'], ['The Ship To list opens.'], ['"Add Address" opens with the ticked checkbox.'],
  ['A list headed "FROM OTHER CUSTOMERS" opens under Name, two lines per row, the second line grey and ending " · Tax: HST BC (12%)" for the saved address.'],
  ['The fields fill from the pick, with the grey line "Copied from ST-D-35 Abbeyfield Harvesting. Edit anything; ST-D-35 Abbeyfield Harvesting won\'t change." under Name.',
   'Taxes reads "HST BC (12%)" and the checkbox "Save to this customer\'s Ship To addresses" is still ticked.']],
 refs((6, 'S6-R4 S6-R8 S6-R9 S6-R12'), (5, 'S5-R4')), [39, 40])
case(36, 'Design: A one-off Ship To sits right after the customer row with its pencil',
 [sign(BOTH), DESK, TAXES, cust(36), saved(36, [CAL(36), KEL(36)]), WO(36, ' whose Customer card "Ship To" is a one-off address "ST-D-36 Boat Launch" at 13211 Lakeshore Drive, Summerland, British Columbia V0H 1Z7, Taxes "HST BC (12%)" (added with Add Address, "Save to this customer\'s Ship To addresses" unticked)')],
 ['Open work order "ST-D-36-1".', 'Click the "Ship To" field on the Customer card.'],
 [['The card shows "Ship To" "ST-D-36 Boat Launch" with the hint "13211 Lakeshore Drive, Summerland".'],
  ['Row 1 is "ST-D-36 Marine" with "This customer".',
   'Row 2 is "ST-D-36 Boat Launch" with grey "Summerland, BC · HST BC (12%)", the blue check mark, light-blue background and a pencil.',
   'Then "ST-D-36 Calgary Yard" and "ST-D-36 Kelowna Yard" with pencils, a divider and "+ Add Address".']],
 refs((5, 'S5-R6'), (6, 'S6-R1')), [43, 44])
case(37, 'Design: Without Customers Create & Edit the work order list shows no pencils',
 [sign("'Work orders → Create & Edit' but not 'Customers → Create & Edit'"), DESK, TAXES, cust(37), saved(37, [CAL(37), KEL(37)]) + ' (an admin does this setup).', WO(37)],
 ['Open work order "ST-D-37-1".', 'Click the "Ship To" field on the Customer card.'],
 [['The card shows "Ship To" "This customer" as an editable field.'],
  ['The list shows the customer row, "ST-D-37 Calgary Yard" and "ST-D-37 Kelowna Yard" with their second lines.', 'No row has a pencil icon.', '"+ Add Address" shows as the last row.']],
 refs((5, 'S5-N4 S5-R8')), [45])
case(38, 'Design: Without Customers Create & Edit, Add Address has no Save checkbox',
 [sign("'Work orders → Create & Edit' but not 'Customers → Create & Edit'"), DESK, cust(38), WO(38)],
 ['Open work order "ST-D-38-1".', 'Click the "Ship To" field on the Customer card.', 'Click "Add Address".'],
 [['The card shows "Ship To".'], ['The Ship To list opens.'],
  ['"Add Address" opens with Name, Address 1, City, ZIP/Postal Code, State/Province, Country, Contact Phone and Taxes (enabled).', 'There is no "Save to this customer\'s Ship To addresses" checkbox; "Cancel" and "Save" sit directly under Taxes.']],
 refs((5, 'S5-N4')), [46])
case(39, 'Design: A user who cannot change it sees Ship To read only, only when set',
 [sign("permission to open work orders but not 'Work orders → Create & Edit'"), DESK, TAXES, cust(39), saved(39, [KEL(39)]) + ' (an admin does this setup).',
  'Have two open work orders created for this test for "ST-D-39 Marine" (an admin does this): "ST-D-39-1" with "ST-D-39 Kelowna Yard" picked in its Customer card "Ship To" field, and "ST-D-39-2" left on "This customer".'],
 ['Open work order "ST-D-39-1".', 'Click the Ship To value on the Customer card.', 'Open work order "ST-D-39-2".'],
 [['The card shows "Ship To" "ST-D-39 Kelowna Yard" with the hint "1855 Kirschner Road, Kelowna" as plain text, with no down arrow or field border.'],
  ['No list opens.'],
  ['The Customer card shows Contact, Phone and Authorizer but no "Ship To" line at all.']],
 refs((5, 'S5-N1')), [37])
case(40, 'Design: Picking a saved address updates the card and shows the tax toast',
 [sign(BOTH), DESK, TAXES, cust(40), saved(40, [PEN(40), CAL(40)], 'ST-D-40 Penticton job site'), 'Have a new open work order created for this test for "ST-D-40 Marine" after the default was set, "ST-D-40-1"; its Ship To starts on "ST-D-40 Penticton job site".'],
 ['Open work order "ST-D-40-1".', 'Click the "Ship To" field on the Customer card.', 'Click "ST-D-40 Calgary Yard".'],
 [['The card shows "Ship To" "ST-D-40 Penticton job site" with the hint "2150 Dartmouth Drive, Penticton".'], ['The Ship To list opens.'],
  ['The card shows "ST-D-40 Calgary Yard" with the hint "7220 Fisher Street SE, Calgary".',
   'A green toast at the bottom right, with a white check-mark icon, reads "Tax changed to GST (5%)." and has a "Close" at its right.',
   'The toast fades on its own after a few seconds.']],
 refs((5, 'S5-R3'), (9, 'S9-R1 S9-R4')), [47])
case(41, 'Design: Work Order Log shows Ship To changed with old and new address',
 [sign("'Work orders → Create & Edit' and 'View History Logs'"), DESK, TAXES, cust(41), saved(41, [PEN(41), CAL(41)], 'ST-D-41 Penticton job site') + ' (an admin does this setup).',
  'Have a new open work order created for this test for "ST-D-41 Marine" after the default was set, "ST-D-41-1".'],
 ['Open work order "ST-D-41-1".', 'Click the "Ship To" field on the Customer card.', 'Click "ST-D-41 Calgary Yard".', 'Open the Work Order Log from the work order\'s menu.'],
 [['The card shows "ST-D-41 Penticton job site".'], ['The Ship To list opens.'], ['The card shows "ST-D-41 Calgary Yard".'],
  ['The "Work Order Log" window lists, newest first, a row with Event "Ship To changed", Line "-" and Details: bold "Ship To:" then "ST-D-41 Penticton job site · 2150 Dartmouth Drive · Penticton, British Columbia V2A 7W6 → ST-D-41 Calgary Yard · 7220 Fisher Street SE · Calgary, Alberta T2H 2H8".',
   'A "Tax overridden" row with the same date and time reads "Taxes: HST BC → GST" and "Rate: 12% → 5%", with "Taxes:" and "Rate:" in bold.',
   'Long Details text wraps inside the Details column; the Date and Time columns stay in place.']],
 refs((12, 'S12-R1 S12-R2')), [49])
case(42, 'Design: Change Customer resets Ship To and logs the change',
 [sign("'Work orders → Create & Edit' and 'View History Logs'"), DESK, TAXES, cust(42), saved(42, [KEL(42)]) + ' (an admin does this setup).',
  'Have a second customer created for this test, "ST-D-42 Abbeyfield Harvesting", with no saved Ship To addresses.',
  WO(42, ' with "ST-D-42 Kelowna Yard" picked in its Customer card "Ship To" field')],
 ['Open work order "ST-D-42-1".', 'Click the Change Customer icon at the top right of the Customer card.', 'Pick "ST-D-42 Abbeyfield Harvesting" in the Customer field.', 'Click "Update Customer".', 'Open the Work Order Log from the work order\'s menu.'],
 [['The card shows "Ship To" "ST-D-42 Kelowna Yard".'], ['The Change Customer window opens.'], ['The Customer field reads "ST-D-42 Abbeyfield Harvesting".'],
  ['The Customer card shows "ST-D-42 Abbeyfield Harvesting", "Bill To" "This customer" and "Ship To" "This customer" with no hint line.'],
  ['The newest rows, all with the same time, are "Customer changed" ("Customer: ST-D-42 Marine → ST-D-42 Abbeyfield Harvesting", both names as blue underlined links), "Tax overridden" ("Taxes: HST BC → GST", "Rate: 12% → 5%") and "Ship To changed" ("Ship To: ST-D-42 Kelowna Yard · 1855 Kirschner Road · Kelowna, British Columbia V1Y 4N7 → This customer").']],
 refs((8, 'S8-R4'), (12, 'S12-R3')), [50, 51])
case(43, 'Design: An invoiced work order shows the Ship To read only with a tooltip',
 [sign(DOCS), DESK, TAXES, cust(43), saved(43, [KEL(43)]), 'Have a work order created for this test for "ST-D-43 Marine", "ST-D-43-1", with "ST-D-43 Kelowna Yard" picked in its Customer card "Ship To" field and then invoiced.'],
 ['Open work order "ST-D-43-1".', 'Hover over the Ship To value on the Customer card.'],
 [['The card shows "Ship To" "ST-D-43 Kelowna Yard" with the hint "1855 Kirschner Road, Kelowna", as plain text with no down arrow.'],
  ['A dark grey tooltip with white text reads exactly "This document is invoiced, so its Ship To can no longer change."', 'The tooltip shows just under the Ship To value and its text is fully readable.']],
 refs((5, 'S5-N3')), [52])
case(44, 'Design: Clicking an invoiced Ship To shows a red error toast',
 [sign(DOCS), DESK, TAXES, cust(44), saved(44, [KEL(44)]), 'Have a work order created for this test for "ST-D-44 Marine", "ST-D-44-1", with "ST-D-44 Kelowna Yard" picked in its Customer card "Ship To" field and then invoiced.'],
 ['Open work order "ST-D-44-1".', 'Click the Ship To value on the Customer card.'],
 [['The card shows "Ship To" "ST-D-44 Kelowna Yard" read only.'],
  ['A red toast at the bottom right, with a white warning-triangle icon, reads "This document is invoiced, so its Ship To can no longer change." and has a "Close" at its right.', 'No list opens.']],
 refs((5, 'S5-N3')), [53])

# ---------------- Page 5: tax ----------------
case(45, 'Design: The Ship To tax shows on the work order totals',
 [sign(DOCS), DESK, TAXES, cust(45, ' whose own Taxes setting is "Default Tax Settings"'), saved(45, [PEN(45), CAL(45)], 'ST-D-45 Penticton job site'),
  'Have a new open work order created for this test for "ST-D-45 Marine" after the default was set, "ST-D-45-1", with one approved line whose total before tax is $20.00.'],
 ['Open work order "ST-D-45-1".', 'Open the Finance tab.', 'Click the "Ship To" field on the Customer card.', 'Click "ST-D-45 Calgary Yard".'],
 [['The card shows "Ship To" "ST-D-45 Penticton job site".'],
  ['The estimate\'s totals read Subtotal $20.00, "HST BC (12%)" $2.40 (20.00 × 12%), Total $22.40.'],
  ['The Ship To list opens.'],
  ['The totals now read Subtotal $20.00, "GST (5%)" $1.00 (20.00 × 5%), Total $21.00, Balance $21.00.']],
 refs((8, 'S8-R2 S8-R3'), (9, 'S9-R1 S9-R3')), [54, 55, 56])
case(46, 'Design: Picking This customer moves the tax back and shows the toast',
 [sign(WCE), DESK, TAXES, cust(46, ' whose own Taxes setting is "Default Tax Settings"'), saved(46, [PEN(46)], 'ST-D-46 Penticton job site'),
  'Have a new open work order created for this test for "ST-D-46 Marine" after the default was set, "ST-D-46-1".'],
 ['Open work order "ST-D-46-1".', 'Click the "Ship To" field on the Customer card.', 'Click the "ST-D-46 Marine" row ("This customer").'],
 [['The card shows "Ship To" "ST-D-46 Penticton job site".'], ['The Ship To list opens.'],
  ['The card shows "Ship To" "This customer" with no hint line.', 'A green toast with a white check-mark icon reads "Tax changed to GST (5%)." with "Close" at its right.']],
 refs((9, 'S9-R4 S9-R6')), [57])
case(47, 'Design: A tax changed by hand stays and no tax toast shows',
 [sign(DOCS), DESK, TAXES, cust(47), saved(47, [KEL(47)]),
  'Have an open work order created for this test for "ST-D-47 Marine", "ST-D-47-1", with one approved line whose total before tax is $20.00, and its tax changed by hand to "GST" on the Finance tab.'],
 ['Open work order "ST-D-47-1".', 'Click the "Ship To" field on the Customer card.', 'Click "ST-D-47 Kelowna Yard".', 'Open the Finance tab.'],
 [['The card shows "Ship To" "This customer".'], ['The Ship To list opens.'],
  ['The card shows "ST-D-47 Kelowna Yard" with its hint line.', 'No "Tax changed" toast appears.'],
  ['The totals read Subtotal $20.00, "GST (5%)" $1.00, Total $21.00; no "HST BC" line shows.']],
 refs((9, 'S9-N1')), [58, 59])
case(48, 'Design: A tax-exempt customer shows no tax line whatever the Ship To',
 [sign(DOCS), DESK, TAXES, cust(48, ' whose own Taxes setting is "Exempt"'), saved(48, [KEL(48)]),
  'Have an open work order created for this test for "ST-D-48 Marine", "ST-D-48-1", with one approved line whose total before tax is $20.00.'],
 ['Open work order "ST-D-48-1".', 'Click the "Ship To" field on the Customer card.', 'Click "ST-D-48 Kelowna Yard".', 'Open the Finance tab.'],
 [['The card shows "Ship To" "This customer".'], ['The Ship To list opens.'], ['The card shows "ST-D-48 Kelowna Yard".'],
  ['The totals read Subtotal $20.00 and Total $20.00 with no tax line between them.']],
 refs((9, 'S9-N2')), [60])

# ---------------- Page 6: part sale ----------------
case(49, 'Design: Part sale Customer card shows Bill To then Ship To',
 [sign("'Part sales → Create & Edit' and 'Customers → Create & Edit'"), DESK, TAXES, cust(49), saved(49, ['"ST-D-49 Drop Ship Location" (422 Macaw Avenue, Vancouver, British Columbia V6B 1A1, Taxes "HST BC (12%)")']),
  'Have an open part sale created for this test for "ST-D-49 Marine", "ST-D-49-1", with "ST-D-49 Drop Ship Location" picked in its Customer card "Ship To" field.'],
 ['Open part sale "ST-D-49-1".', 'Click the "Ship To" field on the Customer card.'],
 [['After "Authorizer" the card shows "Bill To" "This customer", then "Ship To" "ST-D-49 Drop Ship Location" with the grey hint "422 Macaw Avenue, Vancouver".', 'The Add Asset card below starts after the hint line, with no overlap.'],
  ['A list opens under the field, wider than the card: "ST-D-49 Marine" with "This customer"; "ST-D-49 Drop Ship Location" with grey "Vancouver, BC · HST BC (12%)", checked, highlighted and with a pencil; a divider; "+ Add Address".']],
 refs((5, 'S5-R1 S5-R2 S5-R3'), (6, 'S6-R1 S6-R2')), [61, 62, 63])
case(50, 'Design: Counter Sale part sale lists only the customer row and Add Address',
 [sign("'Part sales → Create & Edit' and 'Customers → Create & Edit'"), DESK, 'Have an open part sale created for this test for the organization\'s Counter Sale customer, "ST-D-50-1".'],
 ['Open part sale "ST-D-50-1".', 'Click the "Ship To" field on the Customer card.', 'Click "Add Address".'],
 [['The card shows "Bill To" "This customer" and "Ship To" "This customer".'],
  ['The list shows only the Counter Sale customer\'s row with "This customer" (checked), a divider and "+ Add Address".'],
  ['"Add Address" opens with no "Save to this customer\'s Ship To addresses" checkbox; "Cancel" and "Save" sit directly under Taxes.']],
 refs((5, 'S5-N5'), (1, 'S1-N2')), [64, 65])

# ---------------- Page 7: asset ----------------
case(51, 'Design: Asset page shows Ship To after Drivetrain',
 [sign("'Customers → View'") , DESK, TAXES, cust(51), saved(51, [VER(51)]) + ' (an admin does this setup).',
  'Have an asset created for this test for "ST-D-51 Marine", unit "ST-D-51-A", with "ST-D-51 Vernon Yard" picked in Edit Asset\'s "Ship To" field (an admin does this).'],
 ['Open the asset page of unit "ST-D-51-A".'],
 [['In the asset details, directly after "Drivetrain:", a line shows bold "Ship To:" followed by "ST-D-51 Vernon Yard".', 'A long value wraps under itself inside the details card; "Fault Codes Lookup" stays below it.']],
 refs((7, 'S7-R8')), [66, 67])
case(52, 'Design: Edit Asset shows Ship To above Notes with its help line',
 [sign(BOTH) + ' Your role can edit assets.', DESK, TAXES, cust(52), saved(52, [VER(52)]), 'Have an asset created for this test for "ST-D-52 Marine", unit "ST-D-52-A", with "ST-D-52 Vernon Yard" picked in its "Ship To" field.'],
 ['Open the asset page of unit "ST-D-52-A".', 'Click the edit icon on the asset details card.'],
 [['The asset details show "Ship To: ST-D-52 Vernon Yard".'],
  ['"Edit Asset" shows a full-width "Ship To" field after the Licence Plate and Color row and before Notes, reading "ST-D-52 Vernon Yard".', 'Under it a grey line reads "New work orders and part sales with this asset ship to this address. Existing ones don\'t change."', 'The red "Delete" and blue "Save" buttons stay at the bottom.']],
 refs((7, 'S7-R1 S7-R2')), [68, 69])
case(53, 'Design: New Asset shows Ship To on This customer with its help line',
 [sign(BOTH) + ' Your role can create assets.', DESK, cust(53)],
 ['Open the customer page of "ST-D-53 Marine".', 'Open the Assets tab.', 'Click "New Asset".'],
 [['The customer page opens.'], ['The asset list shows.'],
  ['"New Asset" shows a full-width "Ship To" field after Licence Plate and Color, reading "This customer", with the grey help line "New work orders and part sales with this asset ship to this address. Existing ones don\'t change." under it, then Notes and "Save".']],
 refs((7, 'S7-R1 S7-R2')), [70])
case(54, 'Design: Asset Ship To list shows the customer default and no pencils',
 [sign(BOTH) + ' Your role can edit assets.', DESK, TAXES, cust(54), saved(54, [PEN(54), CAL(54), VER(54)], 'ST-D-54 Penticton job site'), 'Have an asset created for this test for "ST-D-54 Marine", unit "ST-D-54-A", with "ST-D-54 Vernon Yard" picked in its "Ship To" field.'],
 ['Open "Edit Asset" for unit "ST-D-54-A".', 'Click the "Ship To" field.'],
 [['"Edit Asset" shows "Ship To" "ST-D-54 Vernon Yard".'],
  ['The list\'s first row is "ST-D-54 Marine" with grey "This customer · ST-D-54 Penticton job site" under it.',
   'Then "ST-D-54 Calgary Yard", "ST-D-54 Penticton job site" and "ST-D-54 Vernon Yard" (checked, highlighted) with their grey second lines and no pencil icons.',
   'A divider, then "+ Add Address" last; the list is as wide as the field.']],
 refs((7, 'S7-R3 S7-R6'), (6, 'S6-R1')), [71, 118])
case(55, 'Design: A held address in Edit Asset shows checked with a pencil until Save',
 [sign(BOTH) + ' Your role can edit assets.', DESK, cust(55), saved(55, [VER(55)]), 'Have an asset created for this test for "ST-D-55 Marine", unit "ST-D-55-A".'],
 ['Open "Edit Asset" for unit "ST-D-55-A".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "ST-D-55 Fort Smith Job Site" in Name.', 'Type "88 McDougal Road" in Address 1.', 'Type "Fort Smith" in City.', 'Type "X0E 0P0" in ZIP/Postal Code.', 'Pick "Northwest Territories" in State/Province.', 'Click "Save" in the "Add Address" window.', 'Click the "Ship To" field.'],
 [['"Edit Asset" opens.'], ['The list opens.'], ['"Add Address" opens with no "Save to this customer\'s Ship To addresses" checkbox.'], ['Name is filled.'], ['Address 1 is filled.'], ['City is filled.'], ['ZIP/Postal Code reads "X0E 0P0".'], ['State/Province reads "Northwest Territories".'],
  ['"Add Address" closes and the "Ship To" field of "Edit Asset" reads "ST-D-55 Fort Smith Job Site", with the help line under it.'],
  ['The list shows the customer row and "ST-D-55 Vernon Yard" with no pencil, then "ST-D-55 Fort Smith Job Site" with grey "Fort Smith, NT", the blue check mark and a pencil, last before the divider and "+ Add Address".']],
 refs((7, 'S7-R5 S7-R6')), [72, 73, 74])
case(56, 'Design: Edit Asset hides Ship To when there is nothing to pick',
 [sign("'Work orders → Create & Edit' but not 'Customers → Create & Edit'") + ' Your role can edit assets.', DESK, cust(56, ' and no saved Ship To addresses'), 'Have an asset created for this test for "ST-D-56 Marine", unit "ST-D-56-A", with no Ship To.'],
 ['Open "Edit Asset" for unit "ST-D-56-A".'],
 [['"Edit Asset" shows the Licence Plate and Color row followed directly by Notes; there is no "Ship To" field and no Ship To help line.']],
 refs((7, 'S7-N1')), [75])
case(57, 'Design: Picking only, the asset list has no Add Address and no pencils',
 [sign("'Work orders → Create & Edit' but not 'Customers → Create & Edit'") + ' Your role can edit assets.', DESK, TAXES, cust(57), saved(57, [CAL(57), VER(57)]) + ' (an admin does this setup).', 'Have an asset created for this test for "ST-D-57 Marine", unit "ST-D-57-A", with "ST-D-57 Vernon Yard" picked in its "Ship To" field (an admin does this).'],
 ['Open "Edit Asset" for unit "ST-D-57-A".', 'Click the "Ship To" field.'],
 [['"Edit Asset" shows "Ship To" "ST-D-57 Vernon Yard".'],
  ['The list shows the customer row, "ST-D-57 Calgary Yard" and "ST-D-57 Vernon Yard" (checked).', 'No row has a pencil, and there is no divider and no "+ Add Address" row.']],
 refs((7, 'S7-R1a S7-N2'), (6, 'S6-N4')), [76])

# ---------------- Page 8: printed documents ----------------
def docpre(n, kind='work order', extra=''):
    return [sign(DOCS), DESK, TAXES, 'Make sure %s is modern.' % DESIGNSET, cust(n, extra),
            saved(n, ['"ST-D-%d Kelowna Yard" (4410 Industrial Way, Kelowna, British Columbia V1X 7K5, Contact Phone (250) 555-0101, Taxes "HST BC (12%%)")' % n])]
case(58, 'Design: Modern invoice prints separate Bill To, Ship To and Remit boxes',
 docpre(58) + ['Make sure the test location has a Remit To address set.', 'Have a work order created for this test for "ST-D-58 Marine", "ST-D-58-1", with "ST-D-58 Kelowna Yard" picked in its Customer card "Ship To" field and then invoiced.'],
 ['Open work order "ST-D-58-1"\'s Finance tab.', 'Open the invoice\'s PDF.', 'Set %s to legacy.' % DESIGNSET, 'Open work order "ST-D-58-1"\'s invoice PDF again.', 'Set %s back to modern.' % DESIGNSET],
 [['The Finance tab shows the invoice.'],
  ['Under "ADDRESSES" three separate white boxes with rounded corners and thin grey borders sit side by side: "BILL TO", "SHIP TO", "REMIT PAYMENT TO", headed in small grey capitals.',
   'The "SHIP TO" box shows "ST-D-58 Kelowna Yard" in bold, then "4410 Industrial Way", "Kelowna, British Columbia V1X 7K5" and "(250) 555-0101", one per line.',
   'The province and postal code stay together on one line; no text runs into the next box.'],
  ['The setting reads legacy.'],
  ['"Bill To" prints at the left, "Ship To" in the middle with its lines centred, "Remit Payment To" at the right.', 'The Ship To block shows the same four lines, the province and postal code together on one line.'],
  ['The setting reads modern.']],
 refs((11, 'S11-R1 S11-R2 S11-R3 S11-R4 S11-R6 S11-R7')), [77, 78, 79, 80])
case(59, 'Design: Customer, Bill To and Ship To print a full-width Ship To banner',
 docpre(59) + ['Make sure the test location has a Remit To address set.', 'Have a second customer created for this test, "ST-D-59 Payer", with a full address on file.',
  'Have a work order created for this test for "ST-D-59 Marine", "ST-D-59-1", with "ST-D-59 Payer" picked as its Bill To and "ST-D-59 Kelowna Yard" picked in its Customer card "Ship To" field, then invoiced.'],
 ['Open work order "ST-D-59-1"\'s Finance tab.', 'Open the invoice\'s PDF.', 'Set %s to legacy.' % DESIGNSET, 'Open work order "ST-D-59-1"\'s invoice PDF again.', 'Set %s back to modern.' % DESIGNSET],
 [['The Finance tab shows the invoice.'],
  ['The three boxes "CUSTOMER", "BILL TO" and "REMIT PAYMENT TO" print side by side.',
   'Under them a full-width rounded box headed "SHIP TO" shows one line: "ST-D-59 Kelowna Yard · 4410 Industrial Way · Kelowna, British Columbia V1X 7K5 · (250) 555-0101".'],
  ['The setting reads legacy.'],
  ['"Customer" left, "Bill To" centred in the middle, "Remit Payment To" right; under them a full-width box with a thin grey border, headed "Ship To" in bold, holding the same text, wrapping onto a second line only if it does not fit on one.'],
  ['The setting reads modern.']],
 refs((11, 'S11-R1 S11-R5')), [81, 82, 83, 84, 85, 86])
case(60, 'Design: Modern and legacy estimates print the current Ship To',
 docpre(60) + ['Make sure the test location has a Remit To address set.', WO(60, ' with "ST-D-60 Kelowna Yard" picked in its Customer card "Ship To" field (status Estimate or Approved, not invoiced)')],
 ['Open work order "ST-D-60-1"\'s Finance tab.', 'Download the estimate\'s PDF.', 'Set %s to legacy.' % DESIGNSET, 'Download the estimate\'s PDF again.', 'Set %s back to modern.' % DESIGNSET],
 [['The Finance tab shows the estimate.'],
  ['Under "ADDRESSES" three boxes "BILL TO", "SHIP TO", "REMIT PAYMENT TO"; the "SHIP TO" box shows "ST-D-60 Kelowna Yard", "4410 Industrial Way", "Kelowna, British Columbia V1X 7K5", "(250) 555-0101".'],
  ['The setting reads legacy.'],
  ['"Bill To" left, "Ship To" centred in the middle with the same four lines, "Remit Payment To" right.'],
  ['The setting reads modern.']],
 refs((11, 'S11-R2 S11-R3 S11-R6 S11-R7 S11-R10')), [87, 88, 89, 90])
case(61, 'Design: Part sale invoice prints the Ship To box and block',
 [sign("'Part sales → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data'"), DESK, TAXES, 'Make sure %s is modern.' % DESIGNSET, 'Make sure the test location has a Remit To address set.', cust(61),
  saved(61, ['"ST-D-61 Drop Ship Location" (422 Macaw Avenue, Vancouver, British Columbia V6B 1A1, Taxes "HST BC (12%)")']),
  'Have a part sale created for this test for "ST-D-61 Marine", "ST-D-61-1", with one part at $40.00 and "ST-D-61 Drop Ship Location" picked in its Customer card "Ship To" field, then invoiced.'],
 ['Open part sale "ST-D-61-1"\'s Finance tab.', 'Open the invoice\'s PDF.', 'Set %s to legacy.' % DESIGNSET, 'Open part sale "ST-D-61-1"\'s invoice PDF again.', 'Set %s back to modern.' % DESIGNSET],
 [['The Finance tab shows the invoice.'],
  ['Three boxes "BILL TO", "SHIP TO", "REMIT PAYMENT TO"; "SHIP TO" shows "ST-D-61 Drop Ship Location" in bold, "422 Macaw Avenue" and "Vancouver, British Columbia V6B 1A1", with no phone line.', 'The "Terms" pill and the "PARTS" section follow below, unchanged.'],
  ['The setting reads legacy.'],
  ['"Bill To" left, "Ship To" centred in the middle ("ST-D-61 Drop Ship Location", "422 Macaw Avenue", "Vancouver, British Columbia V6B 1A1"), "Remit Payment To" right.'],
  ['The setting reads modern.']],
 refs((11, 'S11-R2 S11-R7')), [91, 92, 93, 94])
case(62, 'Design: Batch invoice adds the Ship To block beside Bill To',
 [sign(DOCS) + ' Your role can create batch invoices.', DESK, TAXES, cust(62),
  saved(62, ['"ST-D-62 Kelowna Yard" (4410 Industrial Way, Kelowna, British Columbia V1X 7K5, Contact Phone (250) 555-0101, Taxes "HST BC (12%)")']),
  'Have a batch invoice created for this test for "ST-D-62 Marine" from a work order whose Customer card "Ship To" was "ST-D-62 Kelowna Yard" before invoicing.'],
 ['Open the batch invoice\'s PDF.'],
 [['"Bill To" prints at the left and "Ship To" beside it, with "ST-D-62 Kelowna Yard", "4410 Industrial Way", "Kelowna, British Columbia V1X 7K5" and "(250) 555-0101" one per line.', 'The Bill To block is not moved, hidden or relabelled, and the two blocks do not overlap.']],
 refs((11, 'S11-R6 S11-R7 S11-N3')), [95, 96])
case(63, 'Design: Credit memo prints Credit To and Ship To side by side',
 [sign(DOCS) + ' Your role can issue credits.'] + docpre(63)[1:] + ['Have a work order created for this test for "ST-D-63 Marine", "ST-D-63-1", with "ST-D-63 Kelowna Yard" picked in its Customer card "Ship To" field, invoiced, and a credit issued from that invoice.'],
 ['Open the credit\'s PDF.', 'Set %s to legacy.' % DESIGNSET, 'Open the credit\'s PDF again.', 'Set %s back to modern.' % DESIGNSET],
 [['Under "ADDRESSES" two boxes sit side by side: "CREDIT TO" and "SHIP TO"; "SHIP TO" shows "ST-D-63 Kelowna Yard" in bold, "4410 Industrial Way", "Kelowna, British Columbia V1X 7K5", "(250) 555-0101".', 'The credit number, status and invoice number row follows below, unchanged.'],
  ['The setting reads legacy.'],
  ['"Credit To" prints at the left and "Ship To" beside it with the same four lines.'],
  ['The setting reads modern.']],
 refs((11, 'S11-R7 S11-R8')), [97, 98, 99, 100])
case(64, 'Design: Part sale credit prints Credit To and Ship To boxes',
 [sign("'Part sales → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data'") + ' Your role can issue credits.', DESK, TAXES, 'Make sure %s is modern.' % DESIGNSET, cust(64),
  saved(64, ['"ST-D-64 Drop Ship Location" (422 Macaw Avenue, Vancouver, British Columbia V6B 1A1, Taxes "HST BC (12%)")']),
  'Have a part sale created for this test for "ST-D-64 Marine" with "ST-D-64 Drop Ship Location" picked in its Customer card "Ship To" field, invoiced, and a part sale credit issued from that invoice.'],
 ['Open the part sale credit\'s PDF.'],
 [['Under "ADDRESSES" two boxes: "CREDIT TO" and "SHIP TO"; "SHIP TO" shows "ST-D-64 Drop Ship Location" in bold, "422 Macaw Avenue", "Vancouver, British Columbia V6B 1A1".']],
 refs((11, 'S11-R7 S11-R8')), [101, 102])
case(65, 'Design: Print Work Order shows a Ship To row after Company',
 [sign(WCE), DESK, TAXES, cust(65), saved(65, [KEL(65)]), WO(65, ' with "ST-D-65 Kelowna Yard" picked in its Customer card "Ship To" field')],
 ['Open work order "ST-D-65-1".', 'Click "Print Work Order" in the work order\'s menu.'],
 [['The card shows "Ship To" "ST-D-65 Kelowna Yard".'],
  ['Directly after "Company:" a row reads bold "Ship To:" followed by the address on one line: "ST-D-65 Kelowna Yard · 1855 Kirschner Road · Kelowna, British Columbia V1Y 4N7".', 'When it is too long for the column it wraps under itself beside the label, not under "Ship To:".', 'The asset details column on the right does not move into it.']],
 refs((11, 'S11-R9')), [103, 104])
case(66, 'Design: Long and special-character Ship To names stay inside printed blocks',
 [sign(DOCS), DESK, TAXES, LTNOTE, 'Make sure %s is modern.' % DESIGNSET, 'Make sure the test location has a Remit To address set.', cust(66),
  saved(66, ['"ST-D-66 NorthernPlainsHeavyTruckAndTrailerServiceYardNumberThree" (200 Industrial Way Building 7 Rear Gate, Fort Saskatchewan, Alberta T8L 1A2, Taxes "GST (5%)")',
             '"ST-D-66 A&B O\'Neil %s1%s & Sons Yard" with one double-quote character typed at the end (300 Main Street, Fort Saskatchewan, Alberta T8L 1A3, Taxes "GST (5%%)")' % (LT, GT)]),
  'If the Name field stops before the end of a name, use the longest name it takes.',
  'Have two work orders created for this test for "ST-D-66 Marine": "ST-D-66-1" with the no-spaces address picked in its Customer card "Ship To" field, and "ST-D-66-2" with the special-character address picked; invoice both.'],
 ['Open work order "ST-D-66-1"\'s invoice PDF.', 'Open work order "ST-D-66-2"\'s invoice PDF.', 'Set %s to legacy.' % DESIGNSET, 'Open work order "ST-D-66-1"\'s invoice PDF again.', 'Set %s back to modern.' % DESIGNSET],
 [['The long name and every address line stay inside the "SHIP TO" box: nothing runs into the "REMIT PAYMENT TO" box or past the page edge, and "Alberta T8L 1A2" stays together on one line.'],
  ['The "SHIP TO" box shows the name exactly as saved: &, \', ' + LT + ', ' + GT + ' and the double quote appear as typed, not as codes.'],
  ['The setting reads legacy.'],
  ['The centred Ship To block stays between "Bill To" and "Remit Payment To" without overlapping either.'],
  ['The setting reads modern.']],
 refs((11, 'S11-R2 S11-R3 S11-R6')), [78, 80])
case(67, 'Design: Finance tab estimate shows Ship To in the middle block',
 [sign(DOCS), DESK, TAXES, cust(67), saved(67, [CAL(67)]), WO(67, ' with "ST-D-67 Calgary Yard" picked in its Customer card "Ship To" field')],
 ['Open work order "ST-D-67-1".', 'Open the Finance tab.'],
 [['The card shows "Ship To" "ST-D-67 Calgary Yard".'],
  ['The estimate on screen shows "Bill To" at the left, "Ship To" in the middle and "Remit Payment To" at the right.', 'The middle block reads "ST-D-67 Calgary Yard", "7220 Fisher Street SE", "Calgary, Alberta T2H 2H8", with its lines centred.']],
 refs((11, 'S11-R6 S11-R10')), [48, 58])

# ---------------- Page 9: report ----------------
case(68, 'Design: Sales Tax Collected shows a Ship To column after Customer',
 [sign("'Invoicing & payments → View' and 'See Financial Data'") + ' Your role can open reports.', DESK, TAXES, cust(68), saved(68, [CAL(68)]),
  'Have a work order created for this test for "ST-D-68 Marine", "ST-D-68-1", with "ST-D-68 Calgary Yard" picked in its Customer card "Ship To" field, then invoiced and paid in full this month, and at least one other invoice paid this month with no Ship To.'],
 ['Open Reports > Sales Tax Collected.', 'Set Date Range to "This month".', 'Click the "Ship To" column heading.'],
 [['The report opens.'],
  ['The headings read Invoice Status, Invoice Created Date, Invoice Paid Date, Invoice Number, Customer, "Ship To", Labor Total, Parts Total, Shop Supply Total, Invoice Subtotal, Taxes, Invoice Total.',
   'The row of invoice "ST-D-68-1" shows "Calgary, Alberta" under "Ship To"; invoices with no Ship To show it blank.',
   'Note the Total at the bottom right.'],
  ['The rows re-order by Ship To; the headings and columns keep their places, and the Total at the bottom right is unchanged.']],
 refs((12, 'S12-R4 S12-N2')), [105, 106])

# ---------------- Page 10: release day ----------------
case(69, 'Design: Edit Customer with no saved addresses shows both fields on This customer',
 [sign(CCE), DESK, cust(69, ' and no saved Ship To addresses')],
 ['Open "Edit Customer" for "ST-D-69 Marine".'],
 [['After the Credit Terms and Credit Limit row, "Bill Invoices To" reads "This customer" with its grey help line, then "Ship To" reads "This customer" with the grey help line "New work orders and part sales ship to this address. Existing ones don\'t change."', 'Sales Representative, Default Labor Rate and the rest of the window follow in their usual order.']],
 refs((1, 'S1-R1 S1-R2')), [109, 110])
case(70, 'Design: Documents with no Ship To print as they did before',
 [sign(DOCS), DESK, 'Make sure %s is modern.' % DESIGNSET, 'Make sure the test location has a Remit To address set.', cust(70), 'Have a work order created for this test for "ST-D-70 Marine", "ST-D-70-1", left on Ship To "This customer", then invoiced.'],
 ['Open work order "ST-D-70-1"\'s invoice PDF.', 'Set %s to legacy.' % DESIGNSET, 'Open work order "ST-D-70-1"\'s invoice PDF again.', 'Set %s back to modern.' % DESIGNSET],
 [['Under "ADDRESSES" one joined box with two halves, "BILL TO" and "REMIT PAYMENT TO", separated by a thin line; no "SHIP TO" box or banner prints.'],
  ['The setting reads legacy.'],
  ['"Bill To" prints at the left and "Remit Payment To" at the right; nothing prints in the middle and no "Ship To" heading appears.'],
  ['The setting reads modern.']],
 refs((11, 'S11-N1')), [113, 114, 115, 116])

# ---------------- Page 11: dark mode ----------------
case(71, 'Design: Ship To lists are readable in dark mode',
 [sign(BOTH) + ' Your role can edit assets.', DESK, TAXES, 'Make sure the app is set to dark mode for your user.', cust(71), saved(71, [PEN(71), CAL(71), KEL(71)], 'ST-D-71 Penticton job site'),
  WO(71, ' with "ST-D-71 Kelowna Yard" picked in its Customer card "Ship To" field'), 'Have an asset created for this test for "ST-D-71 Marine", unit "ST-D-71-A", with "ST-D-71 Calgary Yard" picked in its "Ship To" field.'],
 ['Open work order "ST-D-71-1".', 'Click the "Ship To" field on the Customer card.', 'Open "Edit Asset" for unit "ST-D-71-A".', 'Click the "Ship To" field.'],
 [['The page shows dark backgrounds with light text.'],
  ['The list has a dark background; names are white and second lines light grey, all readable.', 'The current row "ST-D-71 Kelowna Yard" shows blue text and a blue check mark on a slightly lighter band; pencils are light grey.'],
  ['"Edit Asset" shows dark fields with light text.'],
  ['The asset list shows the customer row "This customer · ST-D-71 Penticton job site" and the saved rows in readable light text, "ST-D-71 Calgary Yard" in blue with its check mark, then "+ Add Address".']],
 refs((6, 'S6-R1 S6-R2 S6-R3'), (7, 'S7-R3')), [117, 118])
case(72, 'Design: Add Address and the customer card are readable in dark mode',
 [sign(BOTH), DESK, TAXES, 'Make sure the app is set to dark mode for your user.', cust(72), saved(72, [PEN(72)], 'ST-D-72 Penticton job site'),
  'Have a second customer created for this test, "ST-D-72 Abbeyfield Harvesting", with one saved Ship To address "ST-D-72 Drop Ship Location" (422 Macaw Avenue, Vancouver, British Columbia V6B 1A1, Taxes "HST BC (12%)").'],
 ['Open the customer page of "ST-D-72 Marine".', 'Click the edit icon at the top right of the customer card.', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "abbeyfield" in Name.', 'Click the row "ST-D-72 Abbeyfield Harvesting · ST-D-72 Drop Ship Location".'],
 [['The card shows "Ship To" and "ST-D-72 Penticton job site · 2150 Dartmouth Drive · Penticton, British Columbia V2A 7W6" in light text, with a blue "Change".'],
  ['"Edit Customer" opens with dark fields.'], ['The Ship To list opens.'], ['"Add Address" opens.'], ['The "FROM OTHER CUSTOMERS" list opens, readable on its dark background.'],
  ['The grey line "Copied from ST-D-72 Abbeyfield Harvesting. Edit anything; ST-D-72 Abbeyfield Harvesting won\'t change." shows under Name, with the first customer name in bold light grey, readable against the dark window.', 'Field labels and values are light and readable; "Cancel" grey, "Save" blue.']],
 refs((6, 'S6-R12'), (2, 'S2-R1 S2-R2')), [119, 120])

# ---------------- Layout stays put, stress (checklist 9, 10) ----------------
case(73, 'Design: Opening and closing the card Ship To list leaves the card in place',
 [sign(BOTH), DESK, TAXES, cust(73), saved(73, [CAL(73), KEL(73)]), WO(73, ' with "ST-D-73 Kelowna Yard" picked in its Customer card "Ship To" field')],
 ['Open work order "ST-D-73-1".', 'Take a screenshot of the Customer card.', 'Click the "Ship To" field on the Customer card.', 'Press Escape.'],
 [['The card shows Contact, Phone, Authorizer, "Bill To", "Ship To" "ST-D-73 Kelowna Yard" and the hint "1855 Kirschner Road, Kelowna", then the asset card.'],
  ['The screenshot is saved.'],
  ['The list opens over the page; the labels "Bill To" and "Ship To", the hint line and the asset card stay at the same positions as in the screenshot.'],
  ['The list closes and the card matches the screenshot exactly.']],
 refs((5, 'S5-R1 S5-R2 S5-R3')), [36, 38])
case(74, 'Design: Long and special-character customer names stay inside the suggestions',
 [sign(BOTH), DESK, TAXES, LTNOTE, cust(74),
  'Have three customers created for this test: "ST-D-74 Zephyrvale Northern Plains Heavy Truck and Trailer Repair Services West"; "ST-D-74 ZephyrvaleNorthernPlainsHeavyTruckAndTrailerRepairServicesEast"; "ST-D-74 Zephyrvale A&B O\'Neil %s1%s & Sons" with one double-quote character typed at the end. Give each a full address at 100 Main Street, Fort Saskatchewan, Alberta, with different postal codes T8L 1B1, T8L 1B2, T8L 1B3.' % (LT, GT),
  'If the Name field stops before the end of a name, use the longest name it takes.'],
 ['Open "Edit Customer" for "ST-D-74 Marine".', 'Click the "Ship To" field.', 'Click "Add Address".', 'Type "zephyrvale" in Name.'],
 [['"Edit Customer" opens.'], ['The Ship To list opens.'], ['"Add Address" opens.'],
  ['The "FROM OTHER CUSTOMERS" list shows the three customers A to Z.',
   'A line 1 too long for the list ends in "…" and never runs past the list\'s right edge or over line 2.',
   'Each line 2 ("100 Main Street, Fort Saskatchewan, AB") is fully readable and wraps if needed.',
   'The special-character name shows &, \', ' + LT + ', ' + GT + ' and the double quote exactly as typed.']],
 refs((6, 'S6-R7 S6-R8')), [9])
case(75, 'Design: A long Ship To city keeps the Sales Tax report columns in place',
 [sign("'Invoicing & payments → View' and 'See Financial Data'") + ' Your role can open reports.', DESK, TAXES, cust(75),
  saved(75, ['"ST-D-75 River Yard" (1 River Road, Saint-Jean-Baptiste-de-Rouville-sur-Richelieu, Quebec J0L 2B0, Taxes "GST (5%)")']),
  'Have a work order created for this test for "ST-D-75 Marine" with "ST-D-75 River Yard" picked in its Customer card "Ship To" field, then invoiced and paid in full this month.'],
 ['Open Reports > Sales Tax Collected.', 'Set Date Range to "This month".', 'Resize the browser window to 1536 pixels wide.'],
 [['The report opens.'],
  ['The invoice\'s "Ship To" cell reads "Saint-Jean-Baptiste-de-Rouville-sur-Richelieu, Quebec", wrapped inside its own cell or shortened with "…"; it never runs into the "Labor Total" column.', 'Every column heading through "Invoice Total" stays visible and in place.'],
  ['The headings keep their order and nothing overlaps; any sideways scrolling happens inside the table, never for the whole page.']],
 refs((12, 'S12-R4')), [106])

# ---------------- Held design-version cases (Rule 130.5) ----------------
case(76, 'Design: Printed Ship To city line breaks the postal code onto a new line',
 docpre(76) + ['Make sure the test location has a Remit To address set.', 'Have a work order created for this test for "ST-D-76 Marine", "ST-D-76-1", with "ST-D-76 Kelowna Yard" picked in its Customer card "Ship To" field and then invoiced.'],
 ['Open work order "ST-D-76-1"\'s invoice PDF.'],
 [['In the "SHIP TO" box the city line prints as drawn: "Kelowna, British Columbia V1X" on one line and "7K5" alone on the next, then "(250) 555-0101".']],
 refs((11, 'S11-R2')), [78, 80, 58], held=True, hold_reason='Design question Q-B1 (the design pictures split the postal code; PRD S11-R2 prints "City, State/Province ZIP/Postal" as one line).')
case(77, 'Design: Customer page Ship To address runs over several lines',
 [sign(CCE), DESK, cust(77), saved(77, [PEN(77)], 'ST-D-77 Penticton job site')],
 ['Open the customer page of "ST-D-77 Marine".'],
 [['Under the bold "Ship To" label the address runs over three lines as drawn: "ST-D-77 Penticton job site · 2150 Dartmouth" / "Drive · Penticton, British Columbia" / "V2A 7W6", followed by the blue "Change".']],
 refs((2, 'S2-R1')), [2, 120], held=True, hold_reason='Design question Q-B2 (PRD S2-R1 says "the address on one line"; the design wraps it inside the card).')

case(78, 'Design: Add Address from New Customer starts on the Country picked there',
 [sign(BOTH), DESK, 'Start on the Customers page.'],
 ['Click "New Customer".', 'Type "ST-D-78 Lakeshore Supply" in Name.', 'Pick "United States" in Country.', 'Click the "Ship To" field.', 'Click "Add Address".'],
 [['"New Customer" opens with Country "Canada".'], ['Name reads "ST-D-78 Lakeshore Supply".'], ['Country reads "United States".'], ['The Ship To list opens with "ST-D-78 Lakeshore Supply" and "This customer" first, then the divider and "+ Add Address".'],
  ['"Add Address" opens over "New Customer" with Country reading "United States".', 'The other fields are empty and Taxes reads "Default Tax Settings"; grey "Cancel" and blue "Save" sit at the bottom right.']],
 refs((3, 'S3-R19'), (1, 'S1-R3')), [5])

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(BASE), 'DRAFTS-DESIGN-2026-12-07.json')
    json.dump(C, open(out, 'w'), indent=1, ensure_ascii=False)
    print(len(C), 'cases;', sum(c['held'] for c in C), 'held ->', out)
