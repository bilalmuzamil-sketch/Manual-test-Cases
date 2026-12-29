"""Changed tests for PRD v45 (29 Dec 2026). Starts from the live wording. Writes nothing outside this folder."""
from fx import *; import re
E={}; READY=['','AUTOMATION: READY']
def rep(L,a,b):
    n=sum(a in x for x in L); assert n>=1,(a,L); return [x.replace(a,b) for x in L]
def ed(i,why,group):
    d=E.setdefault(i,dict(load(i))); d['why']=why; d['group']=group; d['kind']='content'; return d
def loc(n): return f'Work at the location "{n}": click the name at the top right → the button under "Change Location:" → {n}.'
def days(a,b=None,again=False):
    b=b or a; f=lambda n:f'December {n}, 2026'; same='' if a!=b else ' again'
    s=['Click the Date chip.','With the arrows beside the month and the year, show December 2026 in the calendar.',f'In the calendar, click {f(a)}.',f'In the calendar, click {f(b)}{same}.','Click "Apply".']
    e=[['The Date panel opens.'],['The calendar shows December 2026.'],['The start date is set.'],['The end date is set.'],[f'The report shows {f(a)}.' if a==b else f'The report shows December {a} to {b}, 2026.']]
    return s,e
NOMAKE='Do not edit, reopen or invoice these work orders, and do not make them again: a technician with finished work can no longer be deleted.'
OPEN='The "Technician Production" report opens on the Completed tab.'
def fixed(i,place,recs,a,b=None,at=2,who=None):
    """Named records that are already on the test site, with their own dates, in place of 'make a technician and delete them'."""
    d=ed(i,'Its setup deletes a technician who has finished work. ShopView will refuse that from now on. The test now uses records that are already on the test site.','Setup uses records that are already there')
    assert 'whose role has' in d['pre'][0]; std=[x for x in d['pre'][1:] if x.startswith(('Use a desktop browser','Make sure Technician Production'))]
    d['pre']=[(who or d['pre'][0].replace(', at the test location.','.'))]+std+[loc(place)]+recs+[NOMAKE]
    s,e=days(a,b); old=d['exp'][at-1]; assert d['steps'][at-1]=='Click Technician Production in the Performance group.'
    d['steps'][at:at]=s; d['exp'][at:at]=e
    if old!=[OPEN]: d['exp'][at-1]=[OPEN]; d['exp'][at+4]=e[4]+old
    d['tail']=READY[:]; return d
DEL='was deleted afterwards.'
fixed(10006211,'TP X1',['Two finished work orders are already there, both finished on December 26, 2026 and never clocked: SX1-20386 with "TP-S2-6k Line 1" (Estimated time 2.00 hours, labor $200.00) and SX1-20387 with "TP-S2-6k Line 2" (Estimated time 1.00 hours, labor $100.00).','Each line had its own technician. Both technicians were deleted afterwards.'],26)
E[10006211]['exp'][6]=['The report shows December 26, 2026.','There is one row named "Deleted technician", not two. It shows Estimated Hrs 3.00, Clocked Hrs 0.00 and Labor Earned $300.00: the work of both.']
d=fixed(10006212,'TP Deleted',['Three finished lines of "TP-S2-7k Customer" are already there, all finished on December 26, 2026: "TP-S2-7k Line 1", clocked by TP-S2-7k Aaron for 1.00 hour, "TP-S2-7k Line 2", whose only technician was deleted afterwards, and "TP-S2-7k Line 3", which has no technician.'],26)
d['exp']=[[y.replace('TP-S2-7 Aaron','TP-S2-7k Aaron') for y in x] for x in d['exp']]
d=fixed(10006270,'TP Deleted',['Work order S13755-20401 is already there, with one line, "TP-S4-27k Line 1": Estimated time 2.00 hours, labor $200.00, finished on December 26, 2026 and never clocked. Its only technician was deleted afterwards.'],26)
d['exp'][7]=['"TP-S4-27k Line 1" is listed under "Deleted technician" with Estimated Hrs 2.00 and the "Not clocked" tag.']; d['steps'].append('Click the chevron on the "Unassigned" row.'); d['exp'].append(['"TP-S4-27k Line 1" is not listed under it.']); d['refs']='SV-13757, S4-E5b'
d=fixed(10006283,'TP X2',['On December 28, 2026 this location has work order S13755-20714, whose "TP-S5-52k Line 1" had only a technician who was deleted afterwards.','On December 26, 2026 it has only the work order SX2-20447, finished by the nine technicians TP-D-8l Ana to TP-D-8l Ivy.'],28)
k=next(j for j,x in enumerate(d['steps']) if x=='Click "Last year".'); assert d['steps'][k-1]=='Click the Date chip.'; s,e=days(26); d['steps'][k-1:k+1]=s; d['exp'][k-1:k+1]=e
d['exp'][-1]=['"Deleted technician" is not in the list: it has no work on that day. TP-D-8l Ana to TP-D-8l Ivy are.']
d=fixed(10008405,'TP X2',['On December 28, 2026 this location has finished lines clocked by TP-S5-52k Ana and TP-S5-52k Ben, and the line "TP-S5-52k Line 1" of work order S13755-20714, which nobody clocked. Its only technician was deleted afterwards.'],28)
d['steps']=[x.replace('TP-S5-52 ','TP-S5-52k ') for x in d['steps']]; d['exp']=[[y.replace('TP-S5-52 ','TP-S5-52k ') for y in x] for x in d['exp']]
d=fixed(10006282,'TP X6',['On December 26, 2026 this location has finished lines of TP-S5-11k Ana, TP-S5-11k Zoe, TP-S7-17l Ana and TP-S7-17l Ben, one line without a technician (work order SX6-20395), and one line whose only technician was deleted afterwards (work order SX6-20396).'],26)
d['exp'][7]=['The list reads, in order: "Unassigned", "Deleted technician", TP-S5-11k Ana, TP-S5-11k Zoe, TP-S7-17l Ana, TP-S7-17l Ben.','Every option is selected.']
d=fixed(10006345,'TP S7',['Three finished lines of "TP-S7-16k Customer" are already there, all finished on December 26, 2026: "TP-S7-16k Line 1" of TP-S7-16k Ana (labor $500.00), "TP-S7-16k Line 2" without a technician (labor $10.00) and "TP-S7-16k Line 3", whose only technician was deleted afterwards (labor $20.00).','Other technicians have finished lines there on the same day.'],26)
d['exp']=[[y.replace('TP-S7-16 Ana','TP-S7-16k Ana') for y in x] for x in d['exp']]
d=fixed(10006363,'TP S8',['On December 26, 2026 this location has a line without a technician (work order S13755-20358), a line whose only technician was deleted afterwards (work order S13755-20359), and lines of TP-S8-7k Ana and other technicians.'],26)
d['exp']=[[y.replace('TP-S8-7 Ana','TP-S8-7k Ana') for y in x] for x in d['exp']]
d=fixed(10006379,'TP X5',['Three finished lines of "TP-S8-23k Customer" are already there, all finished on December 26, 2026: "TP-S8-23k Line 1" of TP-S8-23k Ana, "TP-S8-23k Line 2" without a technician and "TP-S8-23k Line 3", whose only technician was deleted afterwards.','Other technicians have finished lines there on the same day. No other line of that day is without a technician or had a deleted one.'],26)
d['exp'][-1]=['Below the header lines, the first technician row reads "Unassigned", followed by "TP-S8-23k Line 2".','The next technician row reads "Deleted technician", followed by "TP-S8-23k Line 3".','The other technicians follow A to Z, with TP-S8-23k Ana\'s row and "TP-S8-23k Line 1" among them.','Each line row carries the name of its own group in the Technician column: "Unassigned" on "TP-S8-23k Line 2", "Deleted technician" on "TP-S8-23k Line 3" and TP-S8-23k Ana on "TP-S8-23k Line 1".']
d=fixed(10006458,'TP X5',['Two finished lines whose only technician was deleted afterwards are already there: "TP-S8-23l Line 3" (work order S13755-20602, finished on December 27, 2026) and "TP-S8-23k Line 3" (work order SX5-20394, finished on December 26, 2026).','On the same two days the location also has lines without a technician and lines of other technicians.'],26,27)
d['exp']=[[y.replace('TP-D-31 Aaron','the first technician by name').replace('"TP-D-31 Line 2" (today) is listed above "TP-D-31 Line 4" (yesterday)','"TP-S8-23l Line 3" (December 27) is listed above "TP-S8-23k Line 3" (December 26)') for y in x] for x in d['exp']]; d['move']='D'
d=fixed(10008589,'TP Deleted',['Work order S13755-20953 of "TP-S4-55 Customer" is already there with one line, "TP-S4-55 Line 1": Estimated time 2.00 hours, labor $200.00, no parts, never clocked. It was finished and invoiced on December 29, 2026.','Its only technician, TP-S4-55 Ben, was deleted after it was invoiced.'],29); d['refs']='SV-13757, S4-E5b, S2-R4'
d=fixed(10008603,'TP S3',['On December 26, 2026, TP S3 has finished lines of its own technicians and none of a deleted technician. The location "TP Deleted" has finished lines of deleted technicians on that day.'],26,who="Sign in as a user whose role has 'Page Access → Reports' and who can open the locations \"TP S3\" and \"TP Deleted\".")
d['steps']=[x.replace('TP-S5-60 Location-B','TP Deleted') for x in d['steps']]; d['exp']=[[y.replace('TP-S5-60 Location-B','TP Deleted') for y in x] for x in d['exp']]
d=fixed(10008612,'TP X6',['On December 26, 2026 this location has finished lines of TP-S5-11k Ana, TP-S5-11k Zoe, TP-S7-17l Ana and TP-S7-17l Ben, one line without a technician (work order SX6-20395), and one line whose only technician was deleted afterwards (work order SX6-20396).'],26)
d['steps']=[x.replace('TP-S8-33 Cal','TP-S5-11k Zoe') for x in d['steps']]; d['exp']=[[y.replace('TP-S8-33 Cal','TP-S5-11k Zoe') for y in x] for x in d['exp']]
d['exp'][-1]=['A "Technicians:" line lists "Unassigned" first, then "Deleted technician", then TP-S5-11k Ana, TP-S7-17l Ana and TP-S7-17l Ben.','TP-S5-11k Zoe is not named and has no row.']
# --- a new shop starts with both switches off -----------------------------------------------------------------------------------
G='Now tests the switch being off'
ORDER='"Sales", "Technician Efficiency", "Advisor Analysis", "Shop Efficiency", "Work In Progress", "Technician Utilization", "Sales By Customer", "Sales By Representative"'
d=ed(10006205,'It said that every shop has the report with nothing to turn on. Now the report is off for every shop until ShopView turns it on.',G)
d['title']='A new shop does not have the report until ShopView turns it on'; d['refs']='SV-13754, S0-R1, S0-R2'
d['pre']=rep(d['pre'],'Change nothing else: nobody has changed any setting for this report in a new organization.','Nobody has turned on Technician Production for this organization. A new organization starts with it off.')
d['pre']=[x for x in d['pre'] if not x.startswith('Make sure Technician Production')]
d['steps']=['Click Reports in the top menu.','Open the address of the test site with /reports/technician-production at its end.']
d['exp']=[['The Reports menu opens. Technician Production is not in it.',f'The Performance group lists, top to bottom: {ORDER}. This is the order from before this release.'],["The app's error page shows. The report does not open."]]
d=ed(10008407,'It said that every shop has the summary card with nothing to turn on. Now the card is off for every shop until ShopView turns it on.',G)
d['title']='A new shop has no My Timesheets summary card until ShopView turns it on'; d['refs']='SV-14146, S0-R1, S0-R3'
d['pre']=rep(d['pre'],'Change nothing else: nobody has changed any setting for this card in a new organization, and nobody has clocked in.','Nobody has turned on the My Timesheets summary card for this organization. A new organization starts with it off.')
d['exp']=[d['exp'][0],['My Timesheets opens, with its Date Range chip and its table.','There is no card with "Clocked Hours", "Completed Hours" and "Invoiced Hours" above the table.']]
d=ed(10006198,'A new organization no longer has the report by itself, so its switch must be turned on first.','Setup needs the switch on')
d['pre']=rep(d['pre'],'Change nothing else: the Reports menu','ShopView (the developers) has turned on Technician Production for this organization. A shop cannot turn it on itself.\x00Change nothing else: the Reports menu'); d['pre']=sum([x.split('\x00') for x in d['pre']],[])
for i in (10006205,10008407,10006198): E[i]['tail']=['','AUTOMATION: Not available on Build to test Yet - Last checked 12/29/2026']; E[i]['hold']=True
# --- the 4,000 work order limit ---------------------------------------------------------------------------------------------------
G='Dates now stay under the 4,000 work order limit'
d=ed(10006378,'Its year of three locations has 4,109 work orders. The new limit of 4,000 work orders would answer first. January 13 to December 28, 2026 has 3,971 work orders and still more than 50,000 rows.',G)
d['pre']=rep(d['pre'],'over 50,000 rows on the Completed tab for the year 2026 with','over 50,000 rows and 3,971 work orders on the Completed tab from January 13 to December 28, 2026 with')
k=next(j for j,x in enumerate(d['steps']) if x.startswith('Click "This year"')); d['steps'][k:k+1]=['With the arrows beside the month and the year, show January 2026 in the calendar.','Click January 13, 2026.','With the arrows beside the month and the year, show December 2026 in the calendar.','Click December 28, 2026.','Click "Apply".']
d['exp'][k:k+1]=[['The calendar shows January 2026.'],['The start date is set.'],['The calendar shows December 2026.'],['The end date is set.'],['The report shows January 13 to December 28, 2026.']]; d['tail']=READY[:]
SW='ShopView has turned on Technician Production for this shop on staging. A shop cannot turn it on itself.'; SWC='ShopView has turned on the My Timesheets summary card for this shop on staging. A shop cannot turn it on itself.'
for i in (10008099,10008149,10008150,10008158,10008160,10008164,10008165,10008166,10008167,10008168,10008403,10008100):
    d=ed(i,'The report and the My Timesheets card stay off on staging until ShopView turns them on for the shop.','Staging: the switch must be on'); assert 'taging' in ' '.join(d['pre']),(i,d['pre'])
    d['pre'][1:1]=[SW]*(i!=10008100)+[SWC]*(i==10008100); d['kind']='wording'
LIM='The range and locations have at most 4,000 work orders: turn on Jobs in Column Selection, read Jobs in the Totals row, then turn Jobs off again.'
for i in (10008158,10008164): E[i]['pre'].insert(next(j for j,x in enumerate(E[i]['pre']) if x.startswith('Pick a'))+1,LIM); E[i]['why']+=' Its range must also stay under the new limit of 4,000 work orders.'
for i in (10008652,10008665,10008666): d=ed(i,'One of its source references, the rule for reopened lines, no longer exists. Nothing changes for the tester.','Source reference only'); d['refs']='SV-12778, NO-OTHER'; d['kind']='wording'
# --- fixed or built since ----------------------------------------------------------------------------------------------------------
for i in (10008394,10008395): d=ed(i,'The defect SV-15130 is fixed on the test site, so the note "what you should see until it is fixed" can go.','Ready to run now'); d['tail']=READY[:]
d=ed(10008651,'The long dash is on the test site now, so the test no longer has to wait.','Ready to run now'); d['tail']=READY[:]
REMOVE={10008402:'Clocked hours of a deleted technician after reopening (already out of use since 28 Dec)',10008397:'Reopened line keeps the deleted technician',10008398:'Deleted technician taken off a reopened line',10008399:'Only, deleted technician taken off a reopened line',10008400:'Technician added to a reopened line with a deleted one',10008401:'Deleted technician stays when the X is not saved',10008592:'One of two deleted technicians taken off',10008593:'Technician who replaces the deleted one',10006271:'Even split counts each deleted technician',10008153:"Saving a finished line again keeps a deleted technician's share"}
for i,d in E.items():
    assert len(d['steps'])==len(d['exp']),(i,len(d['steps']),len(d['exp'])); assert dump(d)!=dump(load(i)),i
if __name__=='__main__':
    import difflib,sys
    for i,d in E.items():
        if len(sys.argv)>1 and str(i) not in sys.argv: continue
        o=load(i); F=lambda q:[q['title'],q['refs']]+q['pre']+[f'{a} => '+' '.join(b) for a,b in zip(q['steps'],q['exp'])]+q['tail']; print('==',i,d['key'],d['title']); print('\n'.join(z[:300] for z in difflib.unified_diff(F(o),F(d),lineterm='',n=0) if z[0]=='+' and z[:3]!='+++'))
    print(len(E),'changed',len(REMOVE),'removed')
