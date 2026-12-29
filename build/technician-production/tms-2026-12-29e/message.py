import json,sys
G={int(k):v for k,v in json.load(open('live-after.json')).items()}; L=json.load(open('LIST.json')); C=json.load(open('result.json'))['created']; B=json.load(open('snap-before.json'))
u=lambda i:f'https://tms.shopview.com/cases/{i}'; num=lambda I:'\n'.join(f"{n}. {G[i]['title']}: {u(i)}" for n,i in enumerate(I,1))
now=[10008651,10008394,10008395,10008589,10008603,10008612]
P=[int(i) for i,v in L['edits'].items() if v['group']=='Setup uses records that are already there' and int(i) not in now]
area={d['key']:d['area'] for d in L['new']}; H=lambda a:[c for k,c in C.items() if area[k]==a and k not in('S0-12','S0-13')]
rm=[f"{n}. {json.load(open(f'removed/C{i}.json'))['case']['title']}: {u(i)}" for n,i in enumerate(L['remove'],1)]
ch=[10006205,10008407,10006198]; stg=[int(i) for i,v in L['edits'].items() if v['group'].startswith(('Staging','Source'))]
for i in now+P+ch+stg+list(C.values())+[10006378]: assert i in G,i
s=f"""Technician Production (Sales by Technician): tests that changed on 29 December 2026, 15:50 UTC. This adds to the list you already have; everything not named here stays as it was.

Test site: https://sv13755.qa.shopview.com
Test run: https://tms.shopview.com/runs/90 (480 tests)
Requirements: version 45 of 29 December 2026

A. Verify now: {len(now)} tests
{num(now)}
Tests 1 to 3 already have your corrections; they are back in their story folders. Tests 2 and 3 failed on 28 December because of SV-15130, which the developer says is fixed.
Tests 4 to 6 have a new setup: they use records that are already on the test site.

B. Retired, do not run: {len(rm)} tests (deleted in TMS, so their links may no longer open)
{chr(10).join(rm)}

C. New, do not run yet: 41 tests. They are in the folder "On hold - waiting for the developer" until the developer posts that the change is on the test site.
On and off switches ({len(H('On and off switches'))}):
{num(H('On and off switches'))}
Limit of 4,000 work orders ({len(H('4,000 work order limit'))}):
{num(H('4,000 work order limit'))}
No delete with finished work ({len(H('No delete with finished work'))}):
{num(H('No delete with finished work'))}

D. New, only on staging: 2 tests, right after the release and before the switches are turned on. They are in the folder "To be Run On Staging".
{num([C['S0-12'],C['S0-13']])}

E. Changed, do not run yet: {len(ch)} tests, also in the folder "On hold - waiting for the developer".
{num(ch)}

F. Changed setup only, passed earlier: {len(P)+1} tests. The expected behavior is the same, so they do not have to be run again. If you do run one, use the new text.
{num(P+[10006378])}

G. Staging tests with a small addition: {len(stg)} tests. {len(stg)-3} now say that ShopView has to turn the switch on first; 3 lost a reference to a removed rule. Run them once the report is on staging.
{num(stg)}

Do not change, reopen or invoice the records these tests name, and do not add work orders at South Dallas Service Center or Fort Worth Fleet Center on the test site: the 4,000 limit tests count on the exact number there.
"""
open('MESSAGE-FOR-BUILD-VERIFICATION.md','w').write(s); print(s)
