import json, os, re
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(B, 'work/inv-pass1.json')))
mine = json.load(open(os.path.join(B, '../DRAFTS-DESIGN-2026-12-07.json')))
lib = json.load(open(os.path.join(B, '../DRAFTS-LIBRARY-2026-12-07.json')))
canvas = json.load(open(os.path.join(B, 'files/project/canvas.json')))
board_cases = {}
for c in mine:
    for p in c['pictures']:
        b = re.match(r'st-p\d+-(.+)-\d+-[a-z-]+\.png', os.path.basename(p)).group(1) + '.dc.html'
        board_cases.setdefault(b, []).append(c['key'])
title2board = {v['title']: k for k, v in canvas['boards'].items()}
page2boards = {}
for k, v in canvas['boards'].items(): page2boards.setdefault(v['page'], []).append(k)
pagename = {p['name']: p['id'] for p in canvas['pages']}
def libcodes(code): return [c['key'] for c in lib if code in c.get('refs', '')]
MAN = [  # (substring, class, reason)
 ('Design file for', 'OUT-OF-SCOPE', 'read-me board heading text (designer note), not app text'),
 ('a screen production does not have', 'OUT-OF-SCOPE', 'read-me legend for the badge colours'),
 ('One data set', 'DATA', 'read-me note on the sample data set'),
 ('Bill To ships first', 'OUT-OF-SCOPE', 'read-me note: Bill To parts in the after shots belong to the Bill To suite (SV-12289)'),
 ('Printed documents', 'COVERED', 'ST-D-58..ST-D-66, ST-D-70 (page "Printed documents")'),
 ('This build branches from the code before', 'OUT-OF-SCOPE', 'read-me note: Vehicle/VIN labels, missing report description line and the asset Customer filter come from branch age and Bill To, not Ship To (no case; recorded in DESIGN-DIVERGENCE-REGISTER settled S05)'),
 ('Customer: default Ship To and saved addresses', 'COVERED', 'page title; ST-D-01..ST-D-12'),
 ('Add Address and Edit Address window', 'COVERED', 'page title; ST-D-13..ST-D-29'),
 ('Work order: pick a Ship To', 'COVERED', 'page title; ST-D-30..ST-D-44'),
 ('Tax follows the Ship To', 'COVERED', 'page title; ST-D-45..ST-D-48'),
 ('Sales Tax Collected report', 'COVERED', 'page title; ST-D-68, ST-D-75'),
 ('Release day: shops that never use Ship To', 'COVERED', 'page title; ST-D-02, ST-D-31, ST-D-69, ST-D-70'),
 ('No screen, so no board', 'OUT-OF-SCOPE', 'read-me heading for flows without a board (QuickBooks, portal, Google suggestions, New Work Order): library cases cover them'),
 ('Edit Address: Name offers Google', 'COVERED', 'library cases for S3-R13: %s (design draws no picture: register N05)'),
 ('New Work Order and New Part Sale: no Ship To field', 'COVERED', 'library cases for S8-R6: %s'),
 ('Who sees what', 'COVERED', 'ST-D-39'),
 ("anyone who can change the document's Ship To", 'COVERED', 'ST-D-39 (S5-N1)'),
 ('Ship To adds', 'OUT-OF-SCOPE', 'tokens board sentence fragment: "Ship To adds no new color" (visual inventory V-COL rows)'),
 ('no new color', 'OUT-OF-SCOPE', 'tokens board: no new colour; colours are existing app styles (visual inventory V-COL rows)'),
 ('Customer name in bold inside', 'COVERED', 'ST-D-11, ST-D-72 (bold customer name in "Copied from", light and dark)'),
 ('Selected row in the Ship To list', 'COVERED', 'ST-D-08, ST-D-32 (blue selected row)'),
 ('Change link on the customer card', 'COVERED', 'ST-D-01 (blue "Change")'),
 ('Delete button in Edit Address', 'COVERED', 'ST-D-24 (solid red Delete, white text)'),
 ('Dark mode: card hint white', 'COVERED', 'ST-D-71, ST-D-72 (readable light text in dark mode)'),
 ('Rows and lines', 'OUT-OF-SCOPE', 'tokens board sub-heading'),
 ('Suggestion: line 1 bold customer', 'COVERED', 'ST-D-10, ST-D-35, ST-D-74'),
 ('Heading “From other customers”', 'COVERED', 'ST-D-10 ("FROM OTHER CUSTOMERS" in capitals)'),
 ('Strings as shown on screen', 'OUT-OF-SCOPE', 'tokens board sub-heading'),
 ('(buttons as written, Title Case)', 'OUT-OF-SCOPE', 'tokens board note'),
 ('Field “Ship To”; rows', 'COVERED', 'ST-D-04, ST-D-08, ST-D-13, ST-D-24'),
 ('Fields “Name *”', 'COVERED', 'ST-D-13, ST-D-15'),
 ('After a pick: “Copied from', 'COVERED', 'ST-D-11, ST-D-35'),
 ('Toasts: “Tax changed to', 'COVERED', 'ST-D-40, ST-D-46; "Tax changed back to your usual tax." not drawn: library cases for S9-R5 (register N09)'),
 ('Invoiced (tooltip and red toast)', 'COVERED', 'ST-D-43, ST-D-44'),
 ('Colors and exact strings', 'OUT-OF-SCOPE', 'tokens board title'),
 ('Hint: “Used before in', 'COVERED', 'ST-D-17'),
 ('Delete: “Are you sure', 'COVERED', 'ST-D-25'),
 ('Open documents: “', 'COVERED', 'ST-D-27, ST-D-28 (other M2 wordings: library cases for S10-R1)'),
 ("Own address: “This is the customer", 'COVERED', 'ST-D-22'),
 ('Field errors: “Required”', 'COVERED', 'ST-D-18..ST-D-21'),
 ('Work Order Log: “Ship To changed”', 'COVERED', 'ST-D-41, ST-D-42, ST-D-65, ST-D-68'),
]
UNCHANGED = ['Hide Details', 'Lead technician', 'Service advisor', 'Line authorized', 'Line created', 'Fee added', 'Powered by ShopView', 'WORK PERFORMED',
             'WORK SUMMARY', 'Invoice Date', 'Due date', 'VIN/Serial #:', 'Service Advisor:', 'American Samoa', 'PO is required', 'Pin notes?', 'Licence Plate:',
             'These shop supply settings will override', 'Terms Net 60', 'Terms COD']
for r in rows:
    if r['class']: continue
    t = r['text']; f = r['where'].split(':')[0].split('/')[-1]
    for sub, cls, why in MAN:
        if t.startswith(sub) or sub in t:
            if '%s' in why:
                code = 'S3-R13' if 'Google' in sub else 'S8-R6'
                why = why % ', '.join(libcodes(code)[:4])
            r['class'], r['reason'] = cls, why; break
    if r['class']: continue
    if f.endswith('.dc.html') and f in board_cases:
        r['class'], r['reason'] = 'COVERED', 'designer caption/title of board %s, checked by %s' % (f, ', '.join(sorted(set(board_cases[f]))))
    elif f == 'canvas.json' and t in title2board and title2board[t] in board_cases:
        b = title2board[t]; r['class'], r['reason'] = 'COVERED', 'board title of %s, checked by %s' % (b, ', '.join(sorted(set(board_cases[b]))))
    elif f.startswith('sweep'):
        if t in UNCHANGED or any(t.startswith(u) for u in UNCHANGED):
            r['class'], r['reason'] = 'OUT-OF-SCOPE', 'unchanged production text on a screenshot (same on the Production picture); not a Ship To element'
        elif t == 'Customer: All customers':
            r['class'], r['reason'] = 'OUT-OF-SCOPE', "Bill To's asset Customer filter (read-me: from Bill To, not Ship To)"
        elif t.startswith('Tax on invoices'):
            r['class'], r['reason'] = 'OUT-OF-SCOPE', 'Sales Tax report description line: on production, absent on the after shot because of branch age (read-me); report must keep it (library release-day cases)'
        elif t == 'Save to...':
            r['class'], r['reason'] = 'COVERED', 'ST-D-34, ST-D-38 (checkbox "Save to this customer\'s Ship To addresses")'
        elif re.search(r'[A-Z]\d[A-Z]|,\s*$|British|Saskatchewan|Manitoba|Theresa', t):
            r['class'], r['reason'] = 'DATA', 'sample address fragment on a printout (line break of sample data)'
        else:
            r['class'], r['reason'] = 'OUT-OF-SCOPE', 'fragment of the transcription note text, not on-screen words'
left = [r for r in rows if not r['class']]
for r in left: print(repr(r['text'])[:140], r['where'])
json.dump(rows, open(os.path.join(B, 'DESIGN-TEXT-INVENTORY.json'), 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(len(rows), Counter(r['class'] for r in rows), 'unclassified', len(left))
