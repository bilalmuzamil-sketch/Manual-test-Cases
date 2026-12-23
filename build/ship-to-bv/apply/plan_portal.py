# Customer portal tests (walked 23 Dec 2026 as our own contact: probe w86-w90) and one contact-change step (Confirmation window seen in w89). Live text is read, only the named lines change. Applied by apply.py.
import json, sys, os, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bill-to-bv', 'tms')); D = os.path.abspath(sys.argv[1]); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'bill-to-bv'))
from tms_client import TMS
e = lambda s: html.escape(s, quote=True); t = TMS(); P, I = {}, {}
IN = 'the "Accept Invitation" button in the invitation email opens it the first time: set a password there and click "Register"; later, use its sign-in page'
CH = {10005777: {'steps': [('Sign in to the customer portal as "ST-S15-1 Contact".', f'Sign in to the customer portal as "ST-S15-1 Contact" ({IN}).'), ("Open work order ST-S15-1's invoice.", "Click Invoices in the left menu, then the row of work order ST-S15-1's invoice."), ("Open the invoice's PDF.", "Click the printer icon at the top right of the invoice page; the PDF opens in a new tab.")],
  'preconditions': [('The customer portal is in use, and the customer below has a contact who can sign in to it.', 'The customer portal is in use, and the customer below has a contact with an email address you can open and "Customer Portal Access" ticked.')]},
 10005778: {'steps': [('Sign in to the customer portal as "ST-S15-2 Contact".', f'Sign in to the customer portal as "ST-S15-2 Contact" ({IN}).'), ("Open work order ST-S15-2's estimate.", 'Click Approvals in the left menu, then the row of work order ST-S15-2 under "Review Needed".')],
  'preconditions': [('The customer portal is in use, and the customer below has a contact who can sign in to it.', 'The customer portal is in use, and the customer below has a contact with an email address you can open and "Customer Portal Access" ticked.'), ('sent to the portal for approval (work order ST-S15-2).', 'whose line needs approval, sent to the portal for approval with the "Send to Portal" icon (work order ST-S15-2).')]},
 10005694: {'steps': [('and pick "ST-S8-15 Contact B".', 'and pick "ST-S8-15 Contact B"; click "No" in the Confirmation window (it asks whether to change the asset\'s contact permanently).')]}}
for k, ed in CH.items():
    c = t.case(k); f = {}
    for fld, prs in ed.items():
        s = re.sub(r'<li>([^<]*)</li>', lambda m: '<li>' + e(html.unescape(m[1])) + '</li>', c[fld])
        for a, b in prs: assert s.count(e(a)) == 1, (k, a, s.count(e(a))); s = s.replace(e(a), e(b))
        f[fld] = s
    if k != 10005694:
        x = re.sub(r'<p>AUTOMATION:[^<]*</p>\s*$', '', c['expected']); assert x != c['expected']
        f['expected'] = x + '<p>Last checked against build v26.50.3-2d2209a (QA site sv13430) on 12/23/2026.</p><p>AUTOMATION: READY</p>'
    P[str(k)] = f; I[str(k)] = {'base_version': c['version_no'], 'updated_by': c['updated_by']}; print(k, list(f))
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w'))
