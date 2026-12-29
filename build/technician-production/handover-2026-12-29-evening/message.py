import json,re,html,sys
S='/tmp/claude-0/s/009377708766/scratchpad/'; it={i['case_id']:i for i in json.load(open(S+'run90.json'))}; G={int(k):v for k,v in json.load(open(S+'live-now.json')).items()}
st=lambda i:it[i]['current_status'] if i in it else None; sec=lambda i:G[i]['section_id']; PARK={10000267,10000232,10000266,10000264,10000263}
m=open('../tms-2026-12-29d/MESSAGE-FOR-BUILD-VERIFICATION.md').read(); OLD=[int(x) for x in re.findall(r'cases/(\d+)',m.split('B. Run again')[1].split('C. Set up')[0])]
t=lambda i:html.unescape(re.sub('<[^>]+>','\n',G[i]['steps'] or ''))
order=sorted(G,key=lambda i:(sec(i),it.get(i,{}).get('display_order') or 0,i))
FIX=[10008394,10008395]; CODE=[10008155,10008156,10008157]
TXT=[i for i in order if i in OLD and i not in CODE and sec(i) not in PARK and st(i)==1]
NEW=[i for i in order if i in it and sec(i) not in PARK and st(i)==3]; DAY=[i for i in order if i in it and sec(i)==10000266]; HOLD=[i for i in order if i in it and sec(i)==10000267]; STG=[i for i in order if i in it and sec(i)==10000232]
print('counts',len(FIX),len(CODE),len(TXT),len(NEW),len(DAY),[st(i) for i in DAY],len(HOLD),len(STG),'old list dropped',[i for i in OLD if i not in TXT],file=sys.stderr)
print('delete a person in the steps',[(i,G[i]['title'],st(i)) for i in FIX+CODE+TXT+NEW+DAY if re.search(r'Delete in the confirmation|Click Delete\b',t(i))],file=sys.stderr)
print('already in run, latest text missing',[i for i in NEW if not it[i]['is_latest_version']],file=sys.stderr)
n=lambda I:'\n'.join(f"{k}. {G[i]['title']}: https://tms.shopview.com/cases/{i}" for k,i in enumerate(I,1))
s=f"""Technician Production (Sales by Technician): tests to build verify, 29 December 2026, evening. This list replaces every earlier one.

Test site: https://sv13755.qa.shopview.com (version v26.52.5-1bc8dfc)
Test run: https://tms.shopview.com/runs/90 (480 tests)
Requirements: version 46 of 29 December 2026

VERIFY AGAIN

A. {len(FIX)} tests that failed on 28 December. The fix for SV-15130 is on the test site.
{n(FIX)}

B. {len(CODE)} tests that passed on 27 December. The app was changed on 29 December in exactly this place (deleting a technician who is on an unfinished line).
{n(CODE)}

For A and B: please wait for the version that Nikola expects on 30 December. It changes deleting a technician again, so a result from today would have to be repeated.

C. {len(TXT)} tests that passed, but whose text was corrected after they passed. Run them now.
{n(TXT)}

VERIFY FOR THE FIRST TIME

D. {len(NEW)} tests that were never run. Run them now.
{n(NEW)}

E. {len(DAY)} tests to set up one day and finish the next: {sum(st(i)==3 for i in DAY)} never run, {sum(st(i)==1 for i in DAY)} to run again. Both days must be in the same month: set them up by December 30 and finish them by December 31, or start again in January.
{n(DAY)}

DO NOT RUN YET
- {len(HOLD)} tests in the folder "On hold - waiting for the developer": the two switches, the limit of 4,000 work orders, and the block on deleting a technician with finished work. Nikola expects the switches and the delete block on 30 December and the 4,000 limit right after, and will post in the thread "What we need from the developer".
- {len(STG)} tests in the folder "To be Run On Staging": only once the report is on staging.
- "A CSV over 50,000 rows is refused" (https://tms.shopview.com/cases/10006378), in the folder "Run at the end - discuss with Bilal first": its setup text changed, so run it at the end with the new text.
- For the switch tests: register the new organization first, then post its name in that thread and say which switch to turn on or off. Nikola does it.

Do not change, reopen or invoice the records these tests name, and do not add work orders at South Dallas Service Center, Fort Worth Fleet Center or Test-SV-13755 Location C.
"""
open('MESSAGE-FOR-BUILD-VERIFICATION.md','w').write(s); print(s[:1500])
