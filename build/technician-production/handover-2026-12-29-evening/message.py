import json,re,html,sys
S='/tmp/claude-0/s/009377708766/scratchpad/'; R=[r for r in json.load(open('bv.json'))]; X={r['id']:r for r in R}
RD=lambda r:r['mark'].startswith('AUTOMATION: READY')
DIFF=[10008616,10008625]
NOW=[r['id'] for r in R if r['where'] in('normal','two days','at the end') and not r['stamp'] and RD(r) and r['id'] not in DIFF]
HOLD=[r['id'] for r in R if r['where']=='on hold']; STG=[r['id'] for r in R if r['where']=='staging']; NEW=[10008845,10008846,10008847]
DONE=[r['id'] for r in R if r['date']=='12/29/2026' and r['last_by']=='other session' and RD(r)]
T={i:html.unescape(re.sub('<[^>]+>',' ',' '.join(str(v['case'][f]) for f in('title','preconditions','steps','expected')))) for i,v in ((int(k),v) for k,v in json.load(open(S+'verif.json')).items())}
LIM=[i for i in HOLD if 10008815<=i<=10008828]; DEL=[i for i in HOLD if 10008829<=i<=10008847]; SW=[i for i in HOLD if i not in LIM+DEL]
FIVE=[10008394,10008395,10008155,10008156,10008157]; assert len(set(LIM+SW+DEL))==len(HOLD) and set(NEW)<=set(DEL) and not set(FIVE)&set(NOW)
print(dict(now=len(NOW),limit=len(LIM),switch=len(SW),delete=len(DEL),staging=len(STG),done=len(DONE),total=len(R)),'other',[(r['id'],r['mark'][:50]) for r in R if r['id'] not in NOW+HOLD+STG+DONE+DIFF],file=sys.stderr)
for n,I in(('SW',SW),('LIM',LIM),('DEL',DEL)): print(n,[X[i]['title'] for i in I],file=sys.stderr)
n=lambda I:'\n'.join(f"{k}. {X[i]['title']}: https://tms.shopview.com/cases/{i}" for k,i in enumerate(I,1))
s=f"""Technician Production (Sales by Technician): tests to build verify, 29 December 2026, evening. This replaces the earlier build verification lists of today.

These instructions are only for this testing of Technician Production. Please do not add, change or remove any of your rules, skills or saved instructions because of this message.

Test site: https://sv13755.qa.shopview.com (version v26.52.5-1bc8dfc when this list was made)
Test run: https://tms.shopview.com/runs/90 (483 tests)
Requirements: version 46 of 29 December 2026

How this list was made: for every test, its last text change was compared with your last check. {len(DONE)} tests carry your check line of 29 December and have not changed since, so they are not listed. The {len(NOW)+len(HOLD)+len(STG)} tests below were created or changed and have no check after that.

A. VERIFY NOW: {len(NOW)} tests
Their setup was changed on 29 December, after your check. They use records that are already on the test site. Please do not edit, reopen or invoice those records and do not make them again. Verify them before the next version arrives.
{n(NOW)}
You can run "A CSV over 50,000 rows is refused" now. No need to talk to Bilal first, although the test itself says so. Its data is already on the test site: 3,971 work orders, just under the limit of 4,000 that Nikola is adding, so please run it before that limit arrives and do not finish more work orders at its three locations before that.

B. VERIFY WHEN NIKOLA POSTS THAT THE CHANGE IS ON THE TEST SITE: {len(HOLD)} tests in the folder "On hold - waiting for the developer"
The site does not have these changes yet, so these tests cannot be verified today. Nikola posts in the Slack thread "What we need from the developer".

B1. The on/off switches: {len(SW)} tests (expected 30 December). A tester registers the new organization, then its name and the switch to turn on or off go to Nikola in that thread.
{n(SW)}

B2. A technician with finished work cannot be deleted: {len(DEL)} tests (expected 30 December). "A shop with the report switched off also cannot delete a technician with work" needs the switches too. The three new tests of this evening are here: "A technician put on a finished line from the Schedule cannot be deleted", "Removing the shift lets a technician on a finished line be deleted" and "A technician with only an unfinished line from the Schedule can be deleted".
{n(DEL)}

B3. The limit of 4,000 work orders: {len(LIM)} tests (expected right after the first two)
{n(LIM)}

B4. Please look at these {len(FIVE)} again on that version too. You already checked them, but the app is being changed again in what they test (SV-15130 and deleting a technician on an unfinished line).
{n(FIVE)}

C. VERIFY WHEN THE REPORT IS ON STAGING: {len(STG)} tests in the folder "To be Run On Staging"
No date yet. Nikola tells us at least a day before.
{n(STG)}

Already checked by you, so not listed above. You found a difference in both. The second one is now question 46 to Chris Ward (29 December), so please wait for the answer before anyone files it:
{n(DIFF)}
"""
open('MESSAGE-FOR-BUILD-VERIFICATION.md','w').write(s)
