"""fix_twin_recipe.py — 10 Dec 2026, Bill To run 62 (L0804): the QuickBooks "name twin" set-up in the section 16 cases said "invoice one work order for it so it links
to the QuickBooks customer of that name, then rename it in ShopView to "<P> Owner"", but a ShopView rename ALSO renames the linked QuickBooks customer, so no twin is
left. This adds the missing step: rename that QuickBooks customer back in QuickBooks. PRECONDITIONS ONLY (Rule 114: Expected never sent, read back unchanged);
Vladimir's (TMS user 2 / 1) and automated cases (automation_status 3) are refused. The run item moves to the new version. Usage: python3 fix_twin_recipe.py <case_id>… [--dry]"""
import json, re, subprocess, sys
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def call(m, url, body=None):
    a = ['curl', '-s', '--max-time', '90', '-X', m, '-H', 'Authorization: Bearer ' + T, '-H', 'Accept: application/json']
    if body is not None: a += ['-H', 'Content-Type: application/json', '--data', json.dumps(body)]
    r = subprocess.run(a + [B + url], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
# "...then rename it in ShopView to &#34;BT-S17-3 Owner&#34;. Then create the second customer..."
PAT = re.compile(r'then rename it in ShopView to (&#34;|")([^"&]+?)(&#34;|")\. Then create the second customer, (&#34;|")([^"&]+?)(&#34;|")\.')
def fix(m):
    q, owner, name = m.group(1), m.group(2), m.group(5)
    return (f'then rename it in ShopView to {q}{owner}{q} (ShopView renames its QuickBooks customer to {q}{owner}{q} too). Then, in QuickBooks, rename that customer back to '
            f'{q}{name}{q}: Customer Hub in the left menu, then Customers &amp; leads, open {q}{owner}{q}, click Edit, type {q}{name}{q} in Company name (the Customer display name '
            f'follows; check it reads {q}{name}{q} once, not twice) and click Save. Then create the second customer, {q}{name}{q}, in ShopView.')
dry = '--dry' in sys.argv
for cid in [a for a in sys.argv[1:] if a.isdigit()]:
    c = call('GET', f'/cases/{cid}'); c = c.get('data', c); o = {'case': cid}
    if str(c.get('created_by')) in ('1', '2'): print(json.dumps({**o, 'skip': 'Vladimir (Rule 38)'})); continue
    if c.get('automation_status') == 3: print(json.dumps({**o, 'skip': 'automated (Rule 71)'})); continue
    pre = c.get('preconditions') or ''; new, k = PAT.subn(fix, pre, count=1); o['matched'] = k
    if not k: print(json.dumps({**o, 'note': 'recipe sentence not found', 'tail': re.sub('<[^>]+>', ' ', pre)[-300:]})); continue
    if dry: o['new'] = re.sub('<[^>]+>', ' ', fix(PAT.search(pre))); print(json.dumps(o)[:900]); continue
    call('PATCH', f'/cases/{cid}', {'preconditions': new}); a = call('GET', f'/cases/{cid}'); a = a.get('data', a)
    o.update(ok='rename that customer back' in (a.get('preconditions') or ''), expected_unchanged=a.get('expected') == c.get('expected'), update=call('POST', '/runs/62/items/update-version', {'case_ids': [int(cid)]}))
    print(json.dumps(o)[:500])
