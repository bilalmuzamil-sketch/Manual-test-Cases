"""build66.py — 11 Dec 2026, Rule 153 sweep, Credit Terms run 66: build the per-case edit specs (set_* full replacements computed from the
live text saved by fetch66.py) for the tests that passed on the QA lead's 4/7 Dec rulings, so a new tester passes them from the test alone.
Quotes verified verbatim against Jira SV-11674 / SV-11680 read live 11 Dec 2026. Writes run66-edits/<item>.spec.json; apply with
RUN=66 OUTDIR=run66-edits /usr/bin/python3 ../run62/rewrites-2026-12-10/edit_case.py <case> run66-edits/<item>.spec.json"""
import json
A = lambda s: s.replace("'", '&#039;').replace('"', '&#34;')
R10 = A('(Story SV-11680 S11-R10: “Closing the payment window without paying removes the new invoice for every term, as today.”)')
RUL = 'QA lead, 4 Dec 2026: expected, because production behaves the same way.'
EDIT_STEP = A("Open customer A's customer page (Customers in the top menu, then click the name), click the pencil icon to open Edit Customer and read Credit Terms. The customer card shows its Credit term line only for a customer with an address, so read it in Edit Customer.")
def load(it): return json.load(open(f'case66-{it}.json'))
def rep(text, old, new, n=1):
    assert text.count(old) == n, (old[:70], text.count(old)); return text.replace(old, new)
specs = {}
# 333862: step 5 already reads Edit Customer; the expected names that field
d = load('333862'); specs['333862'] = (d['case'], {'set_expected': rep(d['expected'], '<li>&#34;Credit term&#34; reads Net 45.</li>', '<li>In Edit Customer, Credit Terms reads Net 45.</li>')})
# 333886 / 333887: customer has no address, so the card has no Credit term line -> read it in Edit Customer
for it, term in (('333886', 'Net 30'), ('333887', 'Due on Receipt')):
    d = load(it)
    st = rep(d['steps'], A("Open customer A's customer page (Customers in the top menu, then click the name)."), EDIT_STEP)
    ex = rep(d['expected'], f'<li>The &#34;Credit term&#34; reads {term}.</li>', f'<li>In Edit Customer, Credit Terms reads {term}.</li>')
    specs[it] = (d['case'], {'set_steps': st, 'set_expected': ex})
# 333897: Edit Customer shows a customer with no stored limit as $ 0.00
d = load('333897')
specs['333897'] = (d['case'], {'set_expected': rep(d['expected'], '<li>Credit Terms reads Net 30 and the customer has no credit limit (blank).</li>',
    '<li>Credit Terms reads Net 30 ' + A("(Story SV-11674 S5-N4: “a customer they create gets the shop's default term, with a $0 limit when the default is COD and no limit otherwise”).") + '</li>'
    '<li>Credit Limit shows $ 0.00, the way Edit Customer shows a customer with no limit stored. QA lead, 4 Dec 2026: expected, because production shows a limit left empty the same way.</li>')})
# 333916: a vendor invoice with no stored due date cannot be made -> only vendor invoice A is checked
d = load('333916')
pre = rep(d['pre'], '<li>Make sure vendor invoice B, for another vendor, has no stored due date (from before the release).</li>', '')
st = rep(d['steps'], '<li>Find vendor invoice A and vendor invoice B in the export.</li>', '<li>Find vendor invoice A in the export.</li>')
ex = rep(d['expected'], A("<li>Vendor invoice A's due date reads Nov 4, 2026 (stored), not Dec 4, 2026 (what Net 60 would give).</li><li>Vendor invoice B's due date is blank.</li>"),
    A("<li>Vendor invoice A's due date reads Nov 4, 2026 (stored), not Dec 4, 2026 (what Net 60 would give) (Story SV-11680 S11-R14: “The Vendor Bill Export, which today recalculates from the vendor's current term, shows each vendor invoice's stored due date from release (S7-R11), so after a vendor's term changes it still matches the vendor invoice.”).</li>")
    + '<li>QA lead, 7 Dec 2026: a vendor invoice with no stored due date cannot be made (every vendor invoice gets a due date when it is made), so only vendor invoice A is checked.</li>')
specs['333916'] = (d['case'], {'set_preconditions': pre, 'set_steps': st, 'set_expected': ex})
# 333921 / 333965: the ruling is now the story's own sentence
for it, n in (('333921', 1), ('333965', 2)):
    d = load(it); specs[it] = (d['case'], {'set_expected': rep(d['expected'], RUL, R10, n)})
# 333930 / 334075 / 334087: closing the window removes the invoice -> keep it with Charge Account
for it in ('333930', '334075', '334087'):
    d = load(it)
    st = rep(d['steps'], '<li>Close the payment window without paying.</li>', A("<li>In the payment window, click Charge Account, so the invoice stays on the customer's account.</li>"))
    ex = rep(d['expected'], '<li>The window closes and the invoice stays.</li>', A("<li>The window closes and the invoice stays, charged to the customer's account. Closing the window without paying would remove it ") + R10 + '.</li>')
    specs[it] = (d['case'], {'set_steps': st, 'set_expected': ex})
for it, (cid, sp) in specs.items():
    json.dump(sp, open(f'run66-edits/{it}.spec.json', 'w'), indent=1); print(it, cid, list(sp))
json.dump({it: cid for it, (cid, sp) in specs.items()}, open('run66-edits/index.json', 'w'), indent=1)
# 333969 (added after p180/p181 on Staging, 11 Dec): the statement shows "Due: Nov 19, 2026" for the credit; the customer's unpaid list (Invoices tab) has no due-date column
# (QA lead 4 Dec ruling: production the same). Step 2 now checks what that list shows; step 1 carries the S11-R14 quote.
d = load('333969')
pre = rep(d['pre'], '<li>Have customer A on Net 30 at the test location, with a credit memo dated Oct 20, 2026.</li>',
    A("<li>Have customer A on Net 30 at the test location, with a credit memo dated Oct 20, 2026 (customer A's page, Invoices tab, click Issue Credit, set Credit Date to 10/20/2026 and Amount to 50, then click Issue Credit).</li>"))
st = rep(d['steps'], A("<li>Open the customer's unpaid transactions list.</li>"), A("<li>Close the statement and look at the credit memo's line on customer A's Invoices tab (the customer's unpaid transactions list).</li>"))
ex = rep(d['expected'], A("<li>The credit memo's due date reads Nov 19, 2026 (Oct 20 + 30 days; the Nov 1 clock change does not move it).</li>").replace('+', '&#43;'),
    A("<li>The credit memo's line reads Due: Nov 19, 2026 (Oct 20 + 30 days; the Nov 1 clock change does not move it) (Story SV-11680 S11-R14: “Screens that recalculate a due date from the term rather than showing a stored due date (credit memo due dates on statements and the unpaid transactions list) can show a date one day later than they showed before release, for a term whose span crosses a daylight-saving change. The later date is the correct one; it is the same fix as SV-11414.”).</li>").replace('+', '&#43;'))
ex = rep(ex, A("<li>The credit memo's due date reads Nov 19, 2026, the same.</li>"),
    A("<li>The credit memo is listed with its date Oct 20, 2026 and -$50.00; the list has no due-date column, so no earlier date shows. QA lead, 4 Dec 2026: expected, because production shows this list the same way.</li>"))
ex = rep(ex, 'Last checked against build v26.48.1-ab5ea0b (QA site sv-11638-credit-te-fedc26) on 12/3/2026.', 'Last checked on Staging (build v26.50.1-8b2eb72) on 12/11/2026.')
specs2 = {'333969': (d['case'], {'set_preconditions': pre, 'set_steps': st, 'set_expected': ex})}
for it, (cid, sp) in specs2.items():
    json.dump(sp, open(f'run66-edits/{it}.spec.json', 'w'), indent=1); print(it, cid, list(sp))
