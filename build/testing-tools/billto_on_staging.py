#!/usr/bin/env python3
"""Read-only, no sign-in: has the Bill To feature reached a ShopView site? Default site: staging.

Follows every script file the site's front page loads, and every file those load (the customer page is
several levels down), and looks for Bill To's own file "BillInvoicesToDialog" and its label
"Bill Invoices To" (SV-12289: app/src/components/ts/customers/CustomerLeftSection.vue,
customers/bill-to/BillInvoicesToDialog.vue).

POSITIVE CONTROL (run it whenever the answer matters): the Bill To QA site must say YES —
    python3 build/testing-tools/billto_on_staging.py https://qb1.qa.shopview.com
Proved 10 Dec 2026: qb1 v26.48.3-eb29626 YES; staging v26.48.3-12d4bd9 NO.

Output: one line  SITE · VERSION · YES/NO · evidence.  Exit 0 = YES, 1 = NO, 2 = could not read the site.
"""
import re, sys, urllib.request, concurrent.futures as cf

SITE = (sys.argv[1] if len(sys.argv) > 1 else 'https://app.staging.shopview.com').rstrip('/')
REF = re.compile(r'js/[A-Za-z0-9_.-]+\.js')

def get(path):
    try:
        with urllib.request.urlopen(SITE + '/' + path.lstrip('/'), timeout=30) as r:
            return r.read().decode('utf-8', 'replace')
    except Exception:
        return None

home = get('/')
if not home:
    print(SITE, 'could not read the front page'); sys.exit(2)
m = re.search(r'name="app-version" content="([^"]*)"', home); ver = m.group(1) if m else '(no version shown)'
seen, todo, found, failed = set(), set(REF.findall(home)), [], 0
with cf.ThreadPoolExecutor(16) as ex:
    while todo and not found:
        batch = [p for p in todo if p not in seen]; seen.update(batch); todo = set()
        for p, body in zip(batch, ex.map(get, batch)):
            if 'BillInvoicesToDialog' in p: found.append('file ' + p)
            if body is None: failed += 1; continue
            if body.lstrip().startswith('<'): failed += 1; continue  # a sign-in or error page, not a script
            if 'Bill Invoices To' in body: found.append('label in ' + p)
            todo.update(x for x in REF.findall(body) if x not in seen)
if found:
    print(SITE, ver, 'YES', '(' + '; '.join(found[:3]) + ')'); sys.exit(0)
if len(seen) < 50 or failed > len(seen) // 2:
    print(SITE, ver, 'could not read enough files (%d read, %d failed)' % (len(seen), failed)); sys.exit(2)
print(SITE, ver, 'NO (%d files read, %d failed, label and file not found)' % (len(seen), failed)); sys.exit(1)
