"""Before-files block builder (from tms-2026-12-21/before-pictures/attach_before_pictures.py), with the date and staging version as settings."""
import re, html
e = lambda s: html.escape(str(s), quote=False)
DATE = '12/21/2026'; VERSION = 'v26.50.3-f7114a1'
UUID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')
def screen_po(n):
    mm = re.search(r'\(shown as ([^)]+)\)', n)
    if mm: return mm.group(1).strip()
    return re.sub(r'^([SI])-(\d+)$', r'\g<1>2-\2', n.strip())
def walk(o, out, ctx=None):
    ctx = dict(ctx or {})
    if isinstance(o, dict):
        if isinstance(o.get('workOrderNumber'), str): ctx['wo'] = o['workOrderNumber']
        if isinstance(o.get('wo'), str): ctx['wo'] = o['wo']
        if isinstance(o.get('poNumber'), str): ctx['po'] = screen_po(o['poNumber'])
        if isinstance(o.get('vendorInvoice'), str): ctx['vi'] = o['vendorInvoice']
        for k, v in o.items():
            if re.search(r'retired|firstattempt', k, re.I): continue
            if isinstance(v, str):
                kl = k.lower()
                if UUID.fullmatch(v):
                    if kl in ('workorderid',) and 'wo' in ctx: out['uuid'][v] = 'work order ' + ctx['wo']
                    elif kl in ('orderid', 'poid', 'purchaseorderid'):
                        if 'po' in ctx: out['uuid'][v] = 'PO ' + ctx['po']
                        elif 'wo' in ctx: out['uuid'][v] = 'the PO of work order ' + ctx['wo']
                        elif 'vi' in ctx: out['uuid'][v] = 'the PO received on vendor invoice ' + ctx['vi']
                    continue
                if 'workordernumber' in kl or kl == 'wo': out['Work orders'].add(v)
                elif 'ponumber' in kl or kl == 'po': out['Purchase orders'].add(screen_po(v))
                elif re.fullmatch(r'vendorinvoice(number)?(\d|[ab])?', kl) or kl == 'invoicenumber': out['Vendor invoices'].add(v)
                elif kl.startswith('customer'): out['Customers'].add(v)
                elif kl in ('vendor', 'vendorname'): out['Vendors'].add(v)
                elif kl in ('desc', 'partname', 'part') and not v.startswith('http'): out['Parts'].add(v)
            else:
                walk(v, out, ctx)
    elif isinstance(o, list):
        for v in o: walk(v, out, ctx)
def block(key, v):
    out = {'uuid': {}, 'Work orders': set(), 'Purchase orders': set(), 'Vendor invoices': set(), 'Customers': set(), 'Vendors': set(), 'Parts': set()}
    walk(v.get('records') or {}, out)
    tester = v.get('tester')
    who = ('%s (role %s)' % (tester['name'], tester['role'])) if isinstance(tester, dict) else 'an admin user'
    tz = v.get('appTimeZoneSetting') or 'America/Edmonton'; btz = v.get('browserTimeZone') or tz
    tzs = ('app time zone setting and browser time zone %s (Mountain Time)' % tz) if tz == btz else ('app time zone setting %s, browser time zone %s' % (tz, btz))
    h = ('<p><strong>Before files</strong> (taken on staging on %s, before the PO and Receiving release reached staging; staging version '
         '%s; location %s; %s; signed in as %s):</p>' % (DATE, VERSION, e(v.get('location') or 'Staging Heavy Duty - 9919'), e(tzs), e(who)))
    recs = ['%s: %s' % (lab, ', '.join(sorted(out[lab]))) for lab in ('Work orders', 'Purchase orders', 'Vendor invoices', 'Customers', 'Vendors', 'Parts') if out[lab]]
    if recs: h += '<p>Records made for this test on staging: %s.</p>' % e('; '.join(recs))
    if v.get('futureDate'): h += '<p>Date to note: %s</p>' % e(v['futureDate'].replace('(PO S-', '(PO S2-'))
    caps = []
    for s in v['screenshots']:
        cap = s['what']
        for u in UUID.findall(cap): cap = cap.replace(' of ' + u, ' of ' + out['uuid'][u]) if u in out['uuid'] else cap.replace(' of ' + u, '').replace(u, '')
        caps.append((s['file'], cap.strip()))
    return h, caps
