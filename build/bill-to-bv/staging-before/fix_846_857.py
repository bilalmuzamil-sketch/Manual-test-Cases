# 9 Dec 2026, QA lead: (2) "Keep it blocked with the reason why it is blocked" (IBS test); (1)/(5) do everything yourself, no ChatGPT (QuickBooks test).
import json, sys, os, re, html, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms')); from tms_client import TMS
t = TMS()
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def li_replace(h, start, new):
    items = re.findall(r'<li>(.*?)</li>', h, re.S); hit = [x for x in items if html.unescape(x).startswith(start)]; assert len(hit) == 1, (start, len(hit))
    return h.replace('<li>' + hit[0] + '</li>', '<li>' + esc(new) + '</li>')
def marker(e, new):
    m = re.search(r'<p>(AUTOMATION:[^<]*)</p>\s*$', e); assert m; return e[:m.start()] + '<p>' + esc(new) + '</p>' + e[m.end():]
F = {}
c = t.case(10000846); p = c['preconditions']
p = li_replace(p, 'Staging is connected to its QuickBooks Online company', "Staging is connected to its QuickBooks Online company (Settings → QuickBooks), which you can sign in to in a second tab: use staging's own QuickBooks company.")
p = li_replace(p, '⚠ On 12/9/2026 this invoice had NOT reached QuickBooks', 'On 12/9/2026 this invoice first failed to reach QuickBooks (Reports → QB Unexported listed it with "An application error has occurred while processing your request : System Failure Error: {0}."); it was sent again the same day with that row\'s "Export" button and left the report.')
p = li_replace(p, 'Its QuickBooks customer and its QuickBooks copy', 'Its QuickBooks customer and its QuickBooks copy (how many invoices have that number, amount, last-changed time) are written down before Bill To reaches staging in the QA team\'s Bill To before-values folder (build/bill-to-bv/staging-before in the test-case repository), file "BEFORE-VALUES-2026-12-09.md".')
F[10000846] = {'preconditions': p, 'expected': marker(c['expected'], "AUTOMATION: HOLD - needs the before values taken on staging before Bill To reaches staging; run on staging after it arrives; the QuickBooks copy of the invoice is still to be read in staging's QuickBooks company before then")}
c = t.case(10000857); p = c['preconditions']
p = li_replace(p, 'The organization is connected to IBS.', 'The organization is connected to IBS. On 12/9/2026 staging was NOT connected to IBS (Settings → IBS was not set up), so this test is blocked until it is.')
F[10000857] = {'preconditions': p, 'expected': marker(c['expected'], 'AUTOMATION: HOLD - blocked: staging is not connected to IBS (Settings → IBS is not set up), so the IBS number cannot be checked there; before values are taken; run on staging after Bill To arrives and IBS is connected')}
log = open('write-log-fix-846-857.jsonl', 'a'); done = []
for k, f in F.items():
    v = t.case(k)['version_no']; code, d = t.update_case(k, f); g = t.case(k); ok = all(norm(g[x]) == norm(f[x]) for x in f)
    rec = dict(case=k, op='update', http=code, from_version=v, version=g['version_no'], readback='OK' if ok else 'DIFF', at=time.strftime('%H:%M:%S', time.gmtime())); log.write(json.dumps(rec) + '\n'); print(rec); done.append(k)
print('run62', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))
