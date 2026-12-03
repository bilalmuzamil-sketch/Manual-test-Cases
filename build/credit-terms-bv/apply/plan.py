# Build-verification plan for Credit Terms (TMS folder 91454) on QA site sv-11638-credit-te-fedc26, build v26.48.1-ab5ea0b, 3 Dec 2026.
# Only routes/labels seen on the build this pass (probes c01-c19, ../probe/). Expected substance untouched; only the last-checked line and the AUTOMATION line change there.
# Cases with any run result, and Vladimir Tomovic's (TMS user 2), are never planned (QA lead, 3 Dec 2026; Rule 38).
import json, re, html, sys, os, collections
D = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(sys.argv[1])); S = json.load(open(sys.argv[2]))
RES = {str(i['case']) for i in S['items'] if i['results']}
SET = 'click your location name and initials at the top right, then Settings'
CT = SET + ', then "Credit Terms" under Finance in the left menu'
CUST = 'Customers in the top menu, then click the name'
VEND = 'Parts in the top menu, then Vendors in the left menu, then click the name'
PRE = [
 (r'^Start on the Credit Terms page( \(Settings, then "Credit Terms" in the Finance group\))?, (Active|Inactive) tab\.$', lambda m: f'Start on the Credit Terms page ({CT}), {m[2]} tab.'),
 (r'^Start with the Credit Terms page open( on the Active tab)? in both browsers\.$', lambda m: f'Start with the Credit Terms page open{m[1] or ""} in both browsers ({CT}).'),
 (r'^Start on the Customers page\.$', lambda m: 'Start on the Customers page (click Customers in the top menu).'),
 (r'^Start on the Work Orders page\.$', lambda m: 'Start on the Work Orders page (click Work Orders in the top menu).'),
 (r'^Start on the Settings page\.$', lambda m: f'Start on the Settings page ({SET}).'),
 (r'^Start on Settings, Roles & Permissions\.$', lambda m: f'Start on the Roles & Permissions page ({SET}, then "Roles & Permissions" in the left menu).'),
 (r'^Start on (Parts, Vendors|the Vendors page)\.$', lambda m: 'Start on the Vendors page (Parts in the top menu, then Vendors in the left menu).'),
 (r'^Start on Parts, Part Sales\.$', lambda m: 'Start on the Part Sales page (Parts in the top menu, then Part Sales in the left menu).'),
 (r'^Start on the vendor invoices list \(Parts, Vendors, Vendor Invoices\)\.$', lambda m: 'Start on the vendor invoices list (Parts in the top menu, then Vendor Invoices in the left menu).'),
 (r'^Start on the customer page of (.+?)\.$', lambda m: f'Start on the customer page of {m[1]} ({CUST}).'),
 (r'^Start on the vendor page of (.+?)\.$', lambda m: f'Start on the vendor page of {m[1]} ({VEND}).'),
]
STEP = [
 (r"^Open ([^.]+?)'s customer page\.$", lambda m: f"Open {m[1]}'s customer page ({CUST})."),
 (r"^Open ([^.]+?)'s vendor page\.$", lambda m: f"Open {m[1]}'s vendor page ({VEND})."),
 (r'^Open Edit Customer( again)?\.$', lambda m: f'Click the pencil icon on the customer card{m[1] or ""} to open Edit Customer.'),
 (r'^Open Edit Customer for (.+?)( in a new tab)?\.$', lambda m: f'Open Edit Customer for {m[1]}{m[2] or ""} ({CUST}, then the pencil icon on the customer card).'),
 (r'^Open Edit Vendor\.$', lambda m: 'Click the pencil icon on the vendor card to open Edit Vendor.'),
 (r'^Open Edit Vendor for (.+?)( in a new tab)?\.$', lambda m: f'Open Edit Vendor for {m[1]}{m[2] or ""} ({VEND}, then the pencil icon on the vendor card).'),
 (r'^Open work order (\d)\.$', lambda m: f'Open work order {m[1]} (type its number in the search box at the top of the page and pick it).'),
 (r"^Open work order (\d)'s Finance tab\.$", lambda m: f"Open work order {m[1]}'s Finance tab (type its number in the search box at the top of the page, pick it, then click the Finance tab)."),
 (r'^Open invoice ([A-Z])( again)?\.$', lambda m: f'Open invoice {m[1]}{m[2] or ""} (the Finance tab of its work order).'),
 (r'^Open the invoice of (.+? WO(?: \d)?)( again| and .+)?\.$', lambda m: f"Open the invoice of {m[1]} (that work order's Finance tab){m[2] or ''}."),
 (r'^Confirm Reverse\.$', lambda m: 'Click "Reverse" in the Warning window.'),
 (r'^Open (CT-[A-Z0-9-]+ WO(?: \d)?)\.$', lambda m: f'Open {m[1]} (type its work order number in the search box at the top of the page and pick it).'),
 (r'^Receive the delivery for (vendor [A-Z])\.$', lambda m: f'Receive the delivery for {m[1]} (Parts in the top menu, then Purchase Orders in the left menu; click Receive on its row).'),
 (r'^Open the new vendor invoice\.$', lambda m: 'Open the new vendor invoice (Parts in the top menu, then Vendor Invoices in the left menu, then click it).'),
 (r'^Open vendor invoice ([A-Z])\.$', lambda m: f'Open vendor invoice {m[1]} (Parts in the top menu, then Vendor Invoices in the left menu, then click it).'),
 (r'^Open the QB Unexported report\.$', lambda m: 'Open the QB Unexported report (Reports in the top menu, then "QB Unexported" under ACCOUNTING).'),
 (r'^Open part sale ([A-Z])\.$', lambda m: f'Open part sale {m[1]} (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed).'),
 (r'^Open the printed invoice\.$', lambda m: 'Open the printed invoice (the print icon on the Finance tab).'),
 (r'^Open the printed invoice of (.+?)\.$', lambda m: f'Open the printed invoice of {m[1]} (the print icon on its Finance tab).'),
 (r'^Open the permissions of the "(.+?)" role\.$', lambda m: f'Click the pencil (or eye) icon on the "{m[1]}" row to open its permissions.'),
 (r'^Open vendor ([A-Z])\.$', lambda m: f'Open vendor {m[1]} ({VEND}).'),
 (r'^Open the downloaded file\.$', lambda m: "Open the downloaded file from your browser's downloads list."),
 (r'^Click "Create custom role"\.$', lambda m: 'Click the "Create Custom Role" button.'),
 (r"^Open (customer [A-Z])'s statement\.$", lambda m: f"Open {m[1]}'s statement (customer page, Invoices tab, the print icon \"Print statement\")."),
 (r'^Run the Vendor Bill Export for October 2026\.$', lambda m: 'Run the Vendor Bill export for October 2026 (Reports in the top menu, then "Export Reports"; Report Name "Vendor Bill", a Date Range covering October 2026, then Export).'),
 (r'^Confirm the New Work Order window with its create button\.$', lambda m: 'Click "Save" in the New Work Order window.'),
 (r'^Open (CT-[A-Z0-9-]+ Bill) in Parts, Vendors, Vendor Invoices\.$', lambda m: f'Open {m[1]} (Parts in the top menu, then Vendor Invoices in the left menu, then click it).'),
 (r'^Change the invoice date to (.+?)\.$', lambda m: f'Click the pencil icon ("Edit Vendor Invoice") and change Invoice Date to {m[1]}.', 'VI'),
 (r'^Change the vendor to (.+?)\.$', lambda m: f'Click the pencil icon ("Edit Vendor Invoice") and change Vendor to {m[1]}.', 'VI'),
]
ANY = [('Settings, Data Import, Contacts', 'Settings (click your location name and initials at the top right), then "Contacts" under Imports in the left menu'), ('Settings, Data Import, Vendors', 'Settings (click your location name and initials at the top right), then "Vendors" under Imports in the left menu')]
OLDM = 'AUTOMATION: HOLD - not yet build-verified'
HOLD_API = 'AUTOMATION: HOLD - not manually testable (developer/automated check only)'
HOLD_AH = 'AUTOMATION: HOLD - the Accounting module (AccountingHub) is not switched on for this test site'
HOLD_NVI = 'AUTOMATION: HOLD - this build has no new vendor invoice form in Parts; vendor invoices are made by receiving parts'
STAMP = 'Last checked against build v26.48.1-ab5ea0b (QA site sv-11638-credit-te-fedc26) on 12/3/2026.'
PART = 'Partly checked against build v26.48.1-ab5ea0b (QA site sv-11638-credit-te-fedc26) on 12/3/2026; not yet seen on that build: '
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
def plain(h): return html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))
def apply_rules(h, rules, vi=False, wo_page=False):
    ch = []
    def li(mo):
        inner = mo.group(2); t = html.unescape(inner); new = t
        for a, b in ANY: new = new.replace(a, b)
        for r in rules:
            if len(r) == 3 and not vi: continue
            m = re.match(r[0], new)
            if m: new = r[1](m); break
        if wo_page and new == 'Click "New Work Order".': new = 'Click "Create Work Order".'
        if new == t: return mo.group(0)
        ch.append((t, new)); return mo.group(1) + esc(new) + mo.group(3)
    return re.sub(r'(<li>)(.*?)(</li>)', li, h or ''), ch
def plan_case(k, c):
    pre, ps = c['preconditions'] or '', plain(c['preconditions']); st = plain(c['steps'])
    wo_page = 'Start on the Work Orders page' in ps
    vi = 'Parts, Vendors, Vendor Invoices' in st and 'Open CT-' in st
    nvi = 'Start with a new vendor invoice' in ps
    p2, c1 = (pre, []) if nvi else apply_rules(pre, PRE)
    s2, c2 = (c['steps'], []) if nvi else apply_rules(c['steps'], STEP, vi, wo_page)
    e = c['expected']; blob = ps + ' ' + st + ' ' + c['title']
    unseen = []
    if re.search(r'QuickBooks Online|In QuickBooks', blob): unseen.append('the QuickBooks side (this test site is not connected to QuickBooks)')
    if 'production' in ps and 'app.shopview.com' in ps: unseen.append('the production steps')
    if re.search(r'IBS', blob) and 'AccountingHub' in blob: unseen.append('what IBS received')
    m = re.search(r'<p>(AUTOMATION:[^<]*)</p>\s*$', e); assert m, k
    old = html.unescape(m.group(1)); new = old
    if old == OLDM:
        if 'AccountingHub' in blob: new = HOLD_AH
        elif nvi: new = HOLD_NVI
        elif 'Public API' in blob or 'Look for a request' in st: new = HOLD_API
        else: new = 'AUTOMATION: READY'
    if 'AccountingHub' in blob and new == HOLD_AH: unseen.append('AccountingHub (the Accounting module is not switched on for this test site)')
    if nvi: unseen.append('a new vendor invoice form in Parts')
    line = ('<p>' + esc(PART + '; '.join(unseen) + '.') + '</p>') if unseen else '<p>' + esc(STAMP) + '</p>'
    assert 'Last checked against build' not in e and 'Partly checked against build' not in e, k
    e2 = e[:m.start()] + line + '<p>' + esc(new) + '</p>' + e[m.end():]
    f = {}
    if p2 != pre: f['preconditions'] = p2
    if s2 != c['steps']: f['steps'] = s2
    f['expected'] = e2
    return f, {'pre': c1, 'steps': c2, 'marker': (old, new), 'unseen': unseen, 'base_version': c['version_no'], 'updated_by': c['updated_by']}
if __name__ == '__main__':
    PLAN, INFO, SKIP = {}, {}, {}
    for k, c in sorted(B.items()):
        if k in RES: SKIP[k] = 'has a run result'; continue
        if c['created_by'] == 2 or c['updated_by'] == 2: SKIP[k] = 'Vladimir Tomovic'; continue
        if c['automation_status'] == 3: SKIP[k] = 'Automated'; continue
        PLAN[k], INFO[k] = plan_case(k, c)
    json.dump(PLAN, open(f'{D}/plan.json', 'w'), indent=1); json.dump(INFO, open(f'{D}/plan-info.json', 'w'), indent=1); json.dump(SKIP, open(f'{D}/skip.json', 'w'), indent=1)
    print('planned', len(PLAN), '| skipped', collections.Counter(SKIP.values()))
    print('markers', collections.Counter(v['marker'][1] for v in INFO.values()))
    print('partly', sum(1 for v in INFO.values() if v['unseen']), '| precondition edits', sum(1 for v in INFO.values() if v['pre']), '| step edits', sum(1 for v in INFO.values() if v['steps']))
    print('rule hits', collections.Counter(re.sub(r'\b[A-Z]\b', 'X', n)[:90] for v in INFO.values() for _, n in v['pre'] + v['steps']).most_common(60))
