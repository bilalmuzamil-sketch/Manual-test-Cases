"""W3: drafts from REPORT-C, REPORT-D and G-18 / G-24 (28 Dec 2026). Run: python3 drafts-W3.py -> drafts-W3.json"""
import json,os,re,copy
from fx import load,dump,KEY,LIVE
E={}; N=[]; REJECTED=[]
READY=['','AUTOMATION: READY']
FV=[" and 'Work orders → View mode → Full View'",", 'Work orders → View mode → Full View'"]

class T:
    def __init__(s,cid): s.d=load(cid); s.f=[]; s.w=[]; s.k='wording'
    def pre(s,old,new,n=1):
        hit=[i for i,x in enumerate(s.d['pre']) if old in x]; assert len(hit)==n,(s.d['key'],old,len(hit))
        for i in hit: s.d['pre'][i]=s.d['pre'][i].replace(old,new)
    def addpre(s,after,*new):
        hit=[i for i,x in enumerate(s.d['pre']) if after in x]; assert hit,(s.d['key'],after)
        s.d['pre'][hit[-1]+1:hit[-1]+1]=list(new)
    def delpre(s,old):
        hit=[i for i,x in enumerate(s.d['pre']) if old in x]; assert len(hit)==1,(s.d['key'],old); s.d['pre'].pop(hit[0])
    def nofv(s):
        for v in FV:
            if v in s.d['pre'][0]: s.d['pre'][0]=s.d['pre'][0].replace(v,'',1); return
        assert 0,(s.d['key'],'no Full View')
    def at(s,n,has): assert has in s.d['steps'][n-1],(s.d['key'],n,has,s.d['steps'][n-1])
    def exp(s,n,old,new):
        r=s.d['exp'][n-1]; hit=[i for i,x in enumerate(r) if old in x]; assert len(hit)==1,(s.d['key'],n,old)
        r[hit[0]]=r[hit[0]].replace(old,new)
    def setexp(s,n,old,*new): assert any(old in x for x in s.d['exp'][n-1]),(s.d['key'],n,old,s.d['exp'][n-1]); s.d['exp'][n-1]=list(new)
    def rep(s,n,has,*pairs):
        "replace step n by the pairs"
        s.at(n,has); s.d['steps'][n-1:n]=[p[0] for p in pairs]; s.d['exp'][n-1:n]=[list(p[1:]) for p in pairs]
    def ins(s,n,*pairs):
        "insert the pairs after step n"
        s.d['steps'][n:n]=[p[0] for p in pairs]; s.d['exp'][n:n]=[list(p[1:]) for p in pairs]
    def add(s,*pairs): s.ins(len(s.d['steps']),*pairs)
    def save(s,finding,kind,why):
        assert s.d['id'] not in E
        if kind=='content':
            last=s.d['tail'][-1]
            s.d['tail']=['','AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'] if ('Not available' in last or 'HOLD' in last) else list(READY)
        E[s.d['id']]=dict(s.d,finding=finding,kind=kind,why=why)

ESC=lambda *r:('Press Escape to close the panel.',*(r or ('The panel closes.',)))
CL=('Click the Location chip.','The Location panel opens.')
CR=('Click the Labor Rate chip.','The Labor Rate panel opens.')
CT=('Click the Technician chip.','The Technician panel opens.')
CLI=('Click the Lines chip.','The Lines panel opens.')
CDT=('Click the Date chip.','The Date panel opens.')
BOTH=('Click "Select all".','Both locations are selected.')
NOT=('Click "Select all" to untick every technician.','No technician is selected.')
NOR=('Click "Select all" to untick every labor rate.','No labor rate is selected.')
def tech(t,n,name,also=None):
    "leave only X selected -> untick all, tick X (and also)"
    t.at(n,'leave only '+name)
    p=[NOT,(f'Tick {name}.',f'Only {name} is selected.')]
    if also: p.append((f'Tick {also}.',f'Only {name} and {also} are selected.'))
    t.rep(n,'leave only',*p)
def rate(t,n,name,*res):
    t.at(n,'leave only '+name); t.rep(n,'leave only',NOR,(f'Tick {name}.',*(res or (f'Only {name} is selected.',))))
SPLITW='The many clicks of "leave only one name selected" are now two clear clicks; what is checked is the same.'

# ---------------------------------------------------------------- Story 5
t=T(10006281) # S5-10
t.addpre('"TP-S5-10 Line 3" is marked Complete today.',
 'Have work order 4 for "TP-S5-10 Customer" at this location with one approved line, "TP-S5-10 Line 4": Estimated time 3.00 hours, labor $300.00 and no parts.',
 '"TP-S5-10 Line 4" is assigned to TP-S5-10 Ana and nobody clocked it.',
 '"TP-S5-10 Line 4" is marked Complete today.')
t.d['exp'][1].append('TP-S5-10 Ana reads Estimated Hrs 4.00 and Labor Earned $400.00 (Line 1 and Line 4).')
t.setexp(4,'No line shows','TP-S5-10 Ana now reads Estimated Hrs 1.00 and Labor Earned $100.00 (Line 1 only).','There is no TP-S5-10 Ben row and no Unassigned row.')
t.add(ESC(),('Click the chevron on the TP-S5-10 Ana row.','Only "TP-S5-10 Line 1" is listed. It has no "Not clocked" tag.'))
t.save('C-04, C-05','content','A technician with one clocked and one unclocked line is added, and the row is opened, so an unclocked line that stays in the report is now seen.')

t=T(10006289) # S5-18
t.nofv(); t.pre('TP-S5-18 Location-A and TP-S5-18 Location-B.','TP-S5-18 Location-A and TP-S5-18 Location-B, with TP-S5-18 Location-A active.')
t.pre('(small letters, two spaces)','(all in small letters, with two spaces between "diesel" and "rate")')
t.addpre('(all in small letters','Have a technician "TP-S5-18 Ana": active staff member at both locations with Time Clock on.','Have a customer named "TP-S5-18 Customer".',
 'Have work order 1 for "TP-S5-18 Customer" at TP-S5-18 Location-A and work order 2 at TP-S5-18 Location-B, each with one approved line on that location\'s labor rate named above (Estimated time 1.00 hours, labor $100.00, no parts), assigned to TP-S5-18 Ana and marked Complete today.')
t.setexp(3,'listed once','The two rates show as one option, under either spelling. There is no second one.')
t.add(NOR,('Tick that one option.','Only that option is selected.'),ESC(),CL,('Tick TP-S5-18 Location-B.','Both locations are selected.'),
 ESC('TP-S5-18 Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the lines of both rates count.'))
t.save('C-06, C-23, C-24, C-29 (wording part)','content','The one option is now also used as a filter, so a report that keeps only one of the two rates fails; either spelling of the name is accepted, because the PRD does not say which one shows.')

t=T(10006298) # S5-27
t.pre('TP-S5-27 Location-A and TP-S5-27 Location-B.','TP-S5-27 Location-A and TP-S5-27 Location-B, with TP-S5-27 Location-A active.')
t.pre('some lines below must be finished last month','the lines below must be clocked, finished and invoiced last month')
t.pre('"TP-S5-27 Ben": active staff members at this location','"TP-S5-27 Ben": active staff members at TP-S5-27 Location-A')
t.pre('$100.00 per hour at this location','$100.00 per hour at TP-S5-27 Location-A')
t.pre('TP-S5-27 Ana and TP-S5-27 Ben each have a counted work order line finished last month at TP-S5-27 Location-A.',
 'TP-S5-27 Ana and TP-S5-27 Ben each clocked 1.00 hour into a work order line of their own at TP-S5-27 Location-A, on labor rate TP-S5-27 Rate-A. Both lines are marked Complete and their work orders are invoiced, all last month.')
t.pre('signed in as this same user, to open the link','signed in as this same user with TP-S5-27 Location-A active, to open the link')
t.rep(14,'leave only TP-S5-27 Location-A',('Tick TP-S5-27 Location-B.','Both locations are selected.'))
t.ins(12,CR,NOR,('Tick TP-S5-27 Rate-A.','Only TP-S5-27 Rate-A is selected.'),ESC())
tech(t,11,'TP-S5-27 Ana')
t.exp(len(t.d['steps']),'only TP-S5-27 Ana selected and only TP-S5-27 Location-A selected','only TP-S5-27 Ana selected, only TP-S5-27 Rate-A selected and both locations selected')
t.save('C-02, C-03, C-25','content','The lines are now clocked and invoiced, so the technician is really in the list, and the link also carries a changed Labor Rate and a changed Location.')

t=T(10006290) # S5-19
rate(t,4,'TP-S5-19 Rate-X')
t.ins(3,ESC(),CDT,('Click "Last year".','The report shows last year.'),('Click the Labor Rate chip.','TP-S5-19 Rate-X is not in the list: no line of last year uses it.'),
 ESC(),CDT,('Click "This month".','The report shows this month.'),('Click the Labor Rate chip.','TP-S5-19 Rate-X is in the list again.'))
t.save('C-12, C-25','content','It now also checks that a deleted labor rate leaves the list when no line in the chosen dates uses it.')

t=T(10008076) # S5-42
t.pre("'Page Access → Reports', at the test location.","'Page Access → Reports', at two locations, TP-S5-42 AA Location and TP-S5-42 ZZ Location, with TP-S5-42 ZZ Location active.")
t.pre('active staff members at this location','active staff members at TP-S5-42 ZZ Location')
t.pre('Each of the three has a counted work order line finished this month.','Each of the three has a counted work order line finished this month at TP-S5-42 ZZ Location.')
t.addpre('Each of the three','Have labor rates "TP-S5-42 Rate-A" and "TP-S5-42 Rate-Z" at TP-S5-42 ZZ Location.')
tech(t,4,'TP-S5-42 Zoe')
t.add(ESC(),('Click the Labor Rate chip.','TP-S5-42 Rate-A is above TP-S5-42 Rate-Z.'),NOR,('Tick TP-S5-42 Rate-Z.','Only TP-S5-42 Rate-Z is selected.'),ESC(),
 ('Click the Labor Rate chip.','TP-S5-42 Rate-Z is now first in the list, ticked, above "No labor rate" and TP-S5-42 Rate-A.'),ESC(),
 ('Click the Location chip.','The Location panel opens with only TP-S5-42 ZZ Location ticked.'),ESC(),
 ('Click the Location chip.','TP-S5-42 ZZ Location, the only ticked one, is above TP-S5-42 AA Location.'))
t.save('C-10, C-25','content','The same rule is now checked in the Labor Rate and Location panels too, not only in Technician.')

t=T(10006303) # S5-32
rate(t,4,'Test-SV-13755 D Rate 80')
t.add(CR,('Click "Select all".','Every labor rate is selected. Test-SV-13755 Rate Tech reads Labor Earned $100.00 again.'),
 ('Untick Test-SV-13755 D Rate 80.','Every labor rate but Test-SV-13755 D Rate 80 is selected.'),
 ESC('"Test-SV-13755 Location C Line" drops out again: there is no Test-SV-13755 Rate Tech row from it.'))
t.save('C-17, C-25','content','It now also unticks one labor rate only, the other way to narrow the filter, where the hidden rate\'s line has to drop out as well.')

t=T(10006302) # S5-31
t.nofv()
t.add(('Make the window 1,024 px wide, not narrower.','The chips are still under the tabs, starting at the left edge of the title, wrapped onto as many lines as needed.','All six chips show in full and there is no scroll arrow.'))
t.save('C-18, C-23','content','The narrowest width the PRD names for this layout, 1,024 px, is now checked too.')

t=T(10008054) # S5-38
t.nofv(); t.pre('TP-S5-38 Location-A and TP-S5-38 Location-B.','TP-S5-38 Location-A and TP-S5-38 Location-B, with TP-S5-38 Location-A active.')
t.pre('active staff member at this location','active staff member at both locations')
t.save('C-19, C-23','wording','It now says which location is the active one and that the technician works at both; the steps and results are the same.')

t=T(10006295) # S5-24
t.nofv(); t.pre('active staff member at this location','active staff member at both locations')
t.save('C-19, C-23','wording','The technician has to be staff at both locations to clock in at both; the steps and results are the same.')

t=T(10006301) # S5-30
t.pre('Have work order 3 for "TP-S5-30 Customer" with one','Have work order 3 for "TP-S5-30 Customer" at this location with one')
t.at(14,'TP-S5-30 Line 3'); assert t.d['steps'][15]=='Click "Save & Close".'; t.d['steps'][15]='Click "Save & close".'
t.add(ESC(),('Click the chevron on the TP-S5-30 Ana row.','"TP-S5-30 Line 1" and "TP-S5-30 Line 3" are listed. "TP-S5-30 Line 2" is not.'))
t.save('C-20, B-22','content','The line on the new labor rate is now looked at, so a rate that is ticked but whose line is left out fails; the Edit Line button is spelled as on the screen.')

t=T(10006279) # S5-08
t.pre("Have a second user, TP-S5-8 User-B, with","Have a second user, TP-S5-8 User-B, at the same location, with")
t.save('C-22','wording','It now says the second user works at the same location, so no other message can show.')

for cid in (10006272,10006274,10006287,10006294,10006296,10006297,10008052): # S5-01 03 16 23 25 26 37
    t=T(cid); t.nofv(); t.save('C-23','wording',"'Full View' is taken out of the sign-in line: no step of this test needs it.")

t=T(10008163) # S5-49
tech(t,7,'TP-S5-49 Ana')
t.add(('Tick TP-S5-49 Cal.','TP-S5-49 Ana and TP-S5-49 Cal are selected.'),ESC('The TP-S5-49 Cal row shows.'),CLI,
 ('Click "Clocked lines only".','The TP-S5-49 Cal row is gone.'),('Click "All lines".','The TP-S5-49 Cal row shows again: TP-S5-49 Cal was left selected.'))
t.save('C-25, C-26','content','After the link is open, the reader now changes the filter, and that new choice has to be the one that is kept.')

t=T(10006284); rate(t,6,'TP-S5-13 Rate-B'); t.save('C-25','wording',SPLITW)
t=T(10006285); tech(t,4,'TP-S5-14 Ana'); t.save('C-25','wording',SPLITW)
t=T(10006291); rate(t,4,'TP-S5-20 Rate-A'); t.save('C-25','wording',SPLITW)
t=T(10006292); rate(t,4,'TP-S5-21 Rate-A'); t.save('C-25','wording',SPLITW)
t=T(10006293) # S5-22
t.rep(6,'leave only "No labor rate"',('Untick TP-S5-22 Rate-B.','No labor rate is selected.'),('Tick "No labor rate".','TP-S5-22 Ana reads Subtotal $80.00.'))
t.rep(5,'leave only TP-S5-22 Rate-B',('Untick TP-S5-22 Rate-A.','No labor rate is selected.'),('Tick TP-S5-22 Rate-B.','TP-S5-22 Ana reads Subtotal $360.00.'))
rate(t,4,'TP-S5-22 Rate-A','TP-S5-22 Ana reads Subtotal $140.00.')
t.d['steps']=[x for x in t.d['steps']]; t.save('C-25','wording',SPLITW)
for cid,n,p in ((10006300,4,'TP-S5-29'),(10008077,4,'TP-S5-43'),(10008078,4,'TP-S5-44'),(10008079,7,'TP-S5-45'),(10008404,7,'TP-S5-51'),(10008405,7,'TP-S5-52')):
    t=T(cid); tech(t,n,p+' Ana'); t.save('C-25','wording',SPLITW)
t=T(10008162); tech(t,4,'TP-S5-48 Ana','TP-S5-48 Cal'); t.save('C-25','wording',SPLITW)

# ---------------------------------------------------------------- Story 6
LOC3=[CL,BOTH,ESC('The panel closes and a Location column shows.')]
def dellocpre(t): t.delpre('Make sure both locations are selected on the Location chip')
t=T(10006319) # S6-16
t.nofv(); dellocpre(t); LA='TP-S6-16 North Industrial Heavy Truck Service Center Location-A'
t.pre('at two locations, TP-S6-16 Location-A and TP-S6-16 Location-B.',f'at two locations, "{LA}" and "TP-S6-16 Location-B", with the first one active.')
t.pre('(a long name) with Time Clock on','(a long name; if it is not cut on the screen, make it longer): active staff member at the first location with Time Clock on')
t.pre('for that customer at TP-S6-16 Location-A with',f'for that customer at "{LA}" with')
t.setexp(3,'end in an ellipsis where cut','The technician name, the customer name, the WO Line and the location each stay on one line and end in an ellipsis. No row grows taller.')
t.add(('Hover the technician name.','The full name shows on hover.'),('Hover the customer name of the line.','The full name shows on hover.'),('Hover the location of the line.','The full name shows on hover.'))
t.ins(2,*LOC3)
t.save('FD-01, FD-05','content','The locations are now picked after the report opens (the report always starts on one location), the location name is long enough to be cut, and every cut name is hovered.')

t=T(10006310) # S6-07
t.nofv(); t.pre('Make sure Billed Labor Rate is shown (Column Selection).','Make sure every column is turned on in Column Selection, except Jobs.')
t.addpre('exactly 1.60 hours','A $20.00 labor discount is put on "TP-S6-7 Line 1".')
t.exp(3,'ELR $125.00/hr (200.00 ÷ 1.60), Billed Labor Rate $100.00, Labor Earned $200.00, Parts Earned $50.00 and Subtotal $250.00.',
 'ELR $112.50/hr (180.00 ÷ 1.60), Billed Labor Rate $100.00 (the rate itself, not 180.00 ÷ 2.00), Labor Earned $180.00 (200.00 - 20.00), Parts Earned $50.00 and Subtotal $230.00.')
t.save('FD-04 (text change), FD-08','content','A labor discount is added, so a report that works out labor ÷ hours ($90.00) in place of the labor rate ($100.00) now fails.')

t=T(10006325) # S6-22
t.addpre('"TP-S6-22 Line 1" is marked Complete today.','Have work order 2 for "TP-S6-22 Customer" at this location with one approved line, "TP-S6-22 Line 2": Estimated time 1.00 hours, labor $100.00 and no parts.',
 'TP-S6-22 Ana clocked into "TP-S6-22 Line 2" today for about 25 seconds, not less than 20 and not more than 30 (Clock In in the top bar, then Clock Out).','"TP-S6-22 Line 2" is marked Complete today.')
t.d['exp'][2].append('"TP-S6-22 Line 2" also shows a dash in ELR, even where its Clocked Hrs reads 0.01.')
t.save('FD-09','content','A second line of about 25 seconds is added: its time shows as 0.01 but is still under 36 seconds, so ELR has to stay a dash.')

GO=' and the report starts to load '
def g24(t,n,name,what): 
    t.at(n,f'Click "{name}"'); t.setexp(n,f'"{name}" is picked.',f'"{name}" is picked{GO}{what}.')
t=T(10008146) # S6-39
tech1=[NOT,('Tick the technician with more than 500 lines.','Only that technician is selected.')]
t.rep(7,'leave only the technician',*tech1); g24(t,4,'Last year','last year'); t.setexp(5,'The table shows last year.','The panel closes. The table shows last year once it has loaded.')
t.save('FD-27, G-24','wording','The report loads as soon as a ready range is clicked, not when the panel closes; picking one technician is now two clear clicks.')
t=T(10008147) # S6-40
t.rep(13,'find the highest Subtotal',('In the CSV, sort the line rows (without the technician row and Totals) by Subtotal from highest to lowest.','The first 20 lines on screen show the same 20 Subtotals, in the same order: all the lines are sorted, not only the ones loaded before the sort.'))
t.rep(7,'leave only the technician',*tech1); g24(t,4,'Last year','last year'); t.setexp(5,'The table shows last year.','The panel closes. The table shows last year once it has loaded.')
t.save('FD-11, FD-27, G-24','content','Twenty lines are compared in place of one, because the single highest line is often among the newest 500 and then a wrong sort passes.')
t=T(10008148) # S6-41
t.pre('That technician has fewer lines this month than last year.','That technician has at least one line this month, and fewer than last year.')
g24(t,4,'Last year','last year'); t.setexp(5,'The table shows last year.','The panel closes. The table shows last year once it has loaded.')
t.at(8,'"This month" at once'); t.setexp(8,'"This month" is picked.','"This month" is picked'+GO+'this month.'); t.setexp(9,'The table loads this month.','The panel closes.')
t.rep(11,'Click the chevron on the technician row.',("Click the chevron on that technician's row.",'Every line shown has a Date in this month.'))
t.save('FD-25, G-24','wording','The technician needs at least one line this month for the last step, and the text now says the report loads as soon as the range is clicked.')
t=T(10008159) # S6-44
g24(t,4,'Last year','last year'); t.setexp(5,'The table shows last year.','The panel closes. The table shows last year once it has loaded.')
t.save('G-24','wording','The report loads as soon as a ready range is clicked, not when the panel closes.')

t=T(10006322) # S6-19
t.nofv(); t.pre('active staff member at this location','active staff member at both locations')
t.save('FD-26','wording','It now says the technician is staff at both locations, because the work order is at the other one.')
def athere(t,p,n):
    t.pre(f'{p} Location-A and {p} Location-B.',f'{p} Location-A and {p} Location-B, with {p} Location-A active.')
    w=f'at {p} Location-A'; hit=[i for i,x in enumerate(t.d['pre']) if 'at this location' in x]; assert len(hit)==n,(p,len(hit))
    for i in hit: t.d['pre'][i]=t.d['pre'][i].replace('at this location',w)
HERE='The test uses two locations; it now says at which one the records are made. Full View is taken out of the sign-in line: no step needs it.'
t=T(10006329); t.nofv(); athere(t,'TP-S6-26',3); t.save('FD-26','wording',HERE)

# ---------------------------------------------------------------- Story 7
t=T(10006330) # S7-01
t.nofv(); dellocpre(t); athere(t,'TP-S7-1',2); h=t.d['exp'][1]
t.setexp(2,'The headers read','The "Technician Production" report opens on the Completed tab.'); t.add(CL,BOTH,ESC(*h))
t.save('FD-01, FD-26','content','The locations are now picked after the report opens: the report always starts on one location, so the Location column could not show at step 2.')
t=T(10006339) # S7-10
t.nofv(); dellocpre(t); athere(t,'TP-S7-10',2); t.ins(2,*LOC3)
t.exp(6,'including Labor Invoiced','including Location, Labor Invoiced')
t.save('FD-01, FD-26','content','The locations are now picked after the report opens: the report always starts on one location, so the Location column was not there to check.')
t=T(10006332); t.nofv(); athere(t,'TP-S7-3',2); t.save('FD-26','wording',HERE)
t=T(10006342); t.nofv(); athere(t,'TP-S7-13',2); t.save('FD-26','wording',HERE)
t=T(10006350) # S7-21
t.nofv(); dellocpre(t); t.pre('active staff member at this location','active staff member at both locations')
t.add(('Click the Work Order column header again.','The line with the larger number part (for example S2-10000) is now above the smaller (for example S3-9999).')); t.ins(2,*LOC3)
t.save('FD-01, FD-10','content','The locations are now picked after the report opens, or only one work order would be listed; a second click shows that the click really sorts.')

t=T(10006334); t.setexp(7,"Story 7's list",'The headers read, left to right: Technician, Date, Work Order, Customer, WO Line, Jobs, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Labor Earned, Parts Earned, Subtotal.')
t.save('G-18','wording','The expected column order is now written out, because a tester does not have the list the old text named.')

t=T(10006336) # S7-07
t.add(('Click Column Selection.','The Column Selection list opens.'),('Turn off Parts Earned.','The Parts Earned column disappears.'),ESC('Labor Earned is now the last column, held at the right and bold in its header, every row and Totals.'))
t.save('FD-06','content','It now also checks Labor Earned as the last money column, the one case no test looked at.')

t=T(10006338); t.setexp(8,'No column is held','No figure column is held at the right: ELR and Billed Labor Rate scroll like the others.','Apart from the headers, the technician names and the Totals row, no figure is bold.')
t.save('FD-24','wording','The Totals figures are always bold, so the text now says which figures must not be bold.')

t=T(10006340) # S7-11
t.delpre('Take a screenshot of the table before the steps'); tech(t,6,'TP-S7-11 Ben'); t.ins(2,('Take a screenshot of the table.','The screenshot shows every column edge.'))
t.save('FD-23, C-25','wording','The screenshot is now a step after the report opens, because the table cannot be seen before that.')

t=T(10006343) # S7-14
t.pre('"TP-S7-14 Line 1": Estimated time 1.00 hours, labor $100.00','"TP-S7-14 Line 1": Estimated time 1.00 hours, labor $300.00')
t.pre('"TP-S7-14 Line 2": Estimated time 1.00 hours, labor $300.00','"TP-S7-14 Line 2": Estimated time 1.00 hours, labor $100.00')
t.setexp(3,'highest first','TP-S7-14 Ana ($300.00) is above TP-S7-14 Ben ($100.00): figures start highest first.')
t.setexp(4,'the second click reverses','TP-S7-14 Ben is now above TP-S7-14 Ana: the second click reverses.')
t.rep(4,'Click the Subtotal column header.',('Click the Subtotal column header again.',*t.d['exp'][3]))
t.save('FD-10','content','The two amounts are swapped, so the last click on Technician really has to change the order.')

t=T(10006346) # S7-17
t.addpre('named "TP-S7-17 Alpha Co".','Have a customer named "TP-S7-17 Aaron Co".')
t.pre('Have work order 3 for "TP-S7-17 Alpha Co"','Have work order 3 for "TP-S7-17 Aaron Co"')
t.setexp(4,'stay A to Z','Under TP-S7-17 Ana, the "TP-S7-17 Alpha Co" line is above the "TP-S7-17 Zeta Co" line.','The technicians stay A to Z: TP-S7-17 Ana, then TP-S7-17 Ben, although the customer of TP-S7-17 Ben ("TP-S7-17 Aaron Co") is first of the three.')
t.add(('Click the Customer column header again.','Under TP-S7-17 Ana, the "TP-S7-17 Zeta Co" line is now above the "TP-S7-17 Alpha Co" line.','TP-S7-17 Ana is still above TP-S7-17 Ben.'))
t.save('FD-10','content','The second technician gets a customer that is first in the alphabet, so a report that sorts the technicians by customer fails; a second click shows that the click really sorts.')

t=T(10006347) # S7-18
t.add(('Click the Subtotal column header again.','Under TP-S7-18 Ana, "TP-S7-18 Line 1" ($100.00) is now above "TP-S7-18 Line 2" ($300.00).'))
t.save('FD-10','content','The first click gives the order the lines were already in; a second click shows that the click really sorts.')

t=T(10006352) # S7-23
t.pre('TP-S7-23 Ana clocked into "TP-S7-23 Line 1"','TP-S7-23 Ben clocked into "TP-S7-23 Line 1"'); t.pre('is assigned to TP-S7-23 Ben and','is assigned to TP-S7-23 Ana and')
t.setexp(3,'(dash)','TP-S7-23 Ben ($100.00/hr) is above TP-S7-23 Ana (dash).')
t.rep(4,'Click the ELR column header.',('Click the ELR column header again.','TP-S7-23 Ben ($100.00/hr) is still above TP-S7-23 Ana (dash): the dash stays last.'))
t.save('FD-10','content','The two technicians are swapped, because the old expected order was the order before the click, so a click that did nothing passed.')

t=T(10006353) # S7-24
t.pre('"TP-S7-24 Ana", "TP-S7-24 Ben": active','"TP-S7-24 Ana", "TP-S7-24 Ben", "TP-S7-24 Cal": active')
t.addpre('"TP-S7-24 Line 2" is marked Complete today.','Have work order 3 for "TP-S7-24 Customer" at this location with one approved line, "TP-S7-24 Line 3": Estimated time 1.00 hours, labor $200.00 and no parts.',
 'TP-S7-24 Cal clocked into "TP-S7-24 Line 3" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping).','"TP-S7-24 Line 3" is marked Complete today.')
t.setexp(3,'Both read','Of the three, TP-S7-24 Cal ($200.00) is first, then TP-S7-24 Ana and TP-S7-24 Ben ($100.00 each, so by name).')
t.save('FD-10','content','A third technician with a higher amount is added, because the old expected order was the order before the click.')

t=T(10006345) # S7-16
t.setexp(3,'then TP-S7-16 Ana','Unassigned is first and Deleted technician second, whatever their Subtotals. TP-S7-16 Ana ($500.00) is somewhere below them.')
t.save('FD-17','wording','Other technicians who earned more can come before TP-S7-16 Ana, so the text no longer says TP-S7-16 Ana is third.')

t=T(10006354) # S7-25
t.setexp(6,'sorts by Subtotal','The table sorts by Subtotal, highest first.')
t.exp(12,'sorted by Subtotal, with','sorted by Subtotal, highest first, with')
t.add(('Close every ShopView tab.','ShopView is closed.'),('Open ShopView in a new tab of the same browser.','ShopView opens.'),
 ('Click Reports in the top menu.','The Reports menu opens.'),('Click Technician Production in the Performance group.','The report opens on Invoiced, sorted by Subtotal, highest first, with Customer hidden.','Date is "This month".'))
t.save('FD-07','content','It now also closes ShopView and opens it again, because the browser has to remember the choices after that too.')

# ---------------------------------------------------------------- New tests
SIGN="Sign in as a user whose role has 'Page Access → Reports', at the test location."
def sign2(p,act='A'): return f"Sign in as a user whose role has 'Page Access → Reports', at two locations, {p} Location-A and {p} Location-B, with {p} Location-{act} active."
WIN='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
STD='Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).'
ALL='Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with every column turned on in Column Selection.'
CLK='(Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping)'
R=('Click Reports in the top menu.','The Reports menu opens.')
def O(*x): return ('Click Technician Production in the Performance group.','The "Technician Production" report opens on the Completed tab.',*x)
def new(key,title,refs,pre,rows,finding,why,tail=None):
    rows=[r if isinstance(r,tuple) else tuple(r) for r in rows]
    N.append(dict(key=key,folder=key[:2],title=title,refs=refs,pre=pre,steps=[r[0] for r in rows],exp=[list(r[1:]) for r in rows],tail=tail or list(READY),pics=[],finding=finding,why=why))
def tq(p,*n):
    q=', '.join(f'"{p} {x}"' for x in n); return f'Have {"technicians" if len(n)>1 else "a technician"} {q}: active staff member{"s" if len(n)>1 else ""} at this location with Time Clock on.'
def cust(p): return f'Have a customer named "{p} Customer".'
def wo(p,i,line,est,lab,parts,who,hrs=None,loc='at this location',r=None):
    s=f'Have work order {i} for "{p} Customer" {loc} with one approved line, "{p} {line}"'+(f', on labor rate {p} {r}' if r else '')+f': Estimated time {est} hours, labor ${lab} and '+(f'parts ${parts}' if parts else 'no parts')+'. '
    if hrs: return s+f'{p} {who} clocked into it for exactly {hrs} hour{"" if hrs=="1.00" else "s"} today {CLK}, and it is marked Complete today.'
    return s+f'It is assigned to {p} {who}, nobody clocked into it, and it is marked Complete today.'

p='TP-S5-53'
new('S5-53',"Each labor rate alone keeps its part of a work order's labor fee",'SV-13758, S5-R17, S4-R11',[SIGN,WIN,STD,
 'The records below cannot be made on the screens (a labor fee on the whole work order). They are put on the test site for this test. Do not make or change them yourself.',
 f'Technician "{p} Ana".',f'Labor rates "{p} Rate-A" and "{p} Rate-B".',
 f'One work order for "{p} Customer", invoiced this month, with two lines and no parts: "{p} Line A" on {p} Rate-A (Estimated time 1.00 hours, labor $300.00) and "{p} Line B" on {p} Rate-B (Estimated time 1.00 hours, labor $100.00). {p} Ana clocked 1.00 hour into each and both are marked Complete. A $40.00 labor fee is on the work order\'s labor as a whole, not on one line.'],
 [R,O(),('Click the Invoiced tab.',f'The Invoiced tab shows. {p} Ana reads Labor Invoiced $440.00 (300 + 100 + the 40 fee).'),CR,NOR,
 (f'Tick {p} Rate-A.',f'{p} Ana reads Labor Invoiced $330.00 (300 + 3/4 of 40), not $340.00.'),(f'Tick {p} Rate-B.',f'{p} Ana reads Labor Invoiced $440.00.'),
 (f'Untick {p} Rate-A.',f'{p} Ana reads Labor Invoiced $110.00 (100 + 1/4 of 40), not $140.00.','The two rates alone add back to all rates: $330.00 + $110.00 = $440.00.')],
 'C-07','No test narrows Labor Rate on a work order that has a fee for the whole work order, where a wrong report could count the fee twice.',
 ['','AUTOMATION: HOLD - waiting for its records to be put on the test site: a labor fee on a whole work order cannot be made on the screens'])

p='TP-S5-54'
new('S5-54','A link to another location opens for a user who has only one location','SV-13758, S5-N6, S5-N3, S5-R21',[sign2(p,'B'),WIN,STD,
 f"Have a second user, {p} User-B, with 'Page Access → Reports' at {p} Location-A only, signed in in a second browser, where Column Selection is on its default too.",
 f'Have a technician "{p} Ana": active staff member at {p} Location-A with Time Clock on.',cust(p),
 wo(p,1,'Line 1','1.00','100.00',None,'Ana','1.00',loc=f'at {p} Location-A'),wo(p,2,'Line 2','2.00','200.00',None,'Ana',loc=f'at {p} Location-A')],
 [R,O(),CLI,('Click "Clocked lines only".','The chip reads "Lines: Clocked lines only".'),ESC(),('Copy the page link from the address bar.','The link is copied.'),
 ('In the second browser, paste the link.',"The link is in the second browser's address bar."),
 ('Press Enter.',f'The report opens for {p} User-B, with no Location chip.','The line "A location in this link is not available to you." shows.','The rest of the link is kept: the chip reads "Lines: Clocked lines only".',
  f'{p} Ana reads Estimated Hrs 1.00 and Labor Earned $100.00 (Line 1 only).')],
 'C-08','A reader with one location and no Location chip was never tried, nor that the other filters of the link are kept.')

p='TP-S5-55'
new('S5-55','A link with a Custom range opens on the same two dates','SV-13758, S5-R21, S5-R2a',[SIGN,WIN,STD,'Run this test on the 3rd of the month or later.',
 'Use a second browser, signed in as this same user, to open the link.'],
 [R,O(),CDT,('Click the 1st of this month in the calendar.','The start date is set.'),('Click the 2nd of this month in the calendar.','The end date is set.'),
 ('Click "Apply".','The Date chip shows the 1st to the 2nd of this month.'),('Copy the page link from the address bar.','The link is copied.'),
 ('Reload the page.','The Date chip still shows the 1st to the 2nd of this month.'),('In the second browser, paste the link.',"The link is in the second browser's address bar."),
 ('Press Enter.','The report opens with the Date chip on the 1st to the 2nd of this month, not on "This month" and not one day off.')],
 'C-13','Links were only tried with ready ranges, never with two dates picked in the calendar.')

p='TP-S5-56'
new('S5-56','A link copied with nothing selected still opens on the empty state','SV-13758, S5-R21, S5-N5',[SIGN,WIN,STD,tq(p,'Ana'),cust(p),wo(p,1,'Line 1','1.00','100.00',None,'Ana')],
 [R,O(f'The {p} Ana row shows.'),CT,('Click "Clear selection".','No technician is selected.'),ESC(),
 ('Reload the page.',f'The table shows "No record matches these filters". There is no {p} Ana row.'),('Copy the page link from the address bar.','The link is copied.'),
 ('Open a new browser tab.','The new tab is empty.'),('Paste the copied link into its address bar.','The copied link is in the address bar.'),
 ('Press Enter.','The table shows "No record matches these filters", not every technician.'),('Click "Clear all filters".',f'{p} Ana shows again.'),
 CR,('Click "Clear selection".','No labor rate is selected.'),ESC(),('Reload the page.',f'The table shows "No record matches these filters". There is no {p} Ana row.')],
 'C-14','No test reloads the page or opens a link while nothing is selected, where the full report could come back by mistake.')

p='TP-S5-57'
new('S5-57','Labor Rate, Lines and Technician filters together keep the right figures','SV-13758, S5-R7, S5-R11, S5-R15',[SIGN,WIN,STD,tq(p,'Ana','Ben'),cust(p),
 f'Have a labor rate named "{p} Rate-A" at $100.00 per hour at this location, used on no line other than the ones below.',f'Have a labor rate named "{p} Rate-B" at $150.00 per hour at this location.',
 wo(p,1,'Line 1','1.00','100.00','40.00','Ana','1.00',r='Rate-A'),wo(p,2,'Line 2','2.00','200.00',None,'Ana',r='Rate-A'),wo(p,3,'Line 3','1.00','150.00',None,'Ana','1.00',r='Rate-B'),wo(p,4,'Line 4','1.00','100.00',None,'Ben','1.00',r='Rate-A')],
 [R,O(f'{p} Ana reads Estimated Hrs 4.00, Clocked Hrs 2.00, Labor Earned $450.00, Parts Earned $40.00 and Subtotal $490.00.'),CR,NOR,(f'Tick {p} Rate-A.',f'Only {p} Rate-A is selected.'),
 ESC(f'{p} Ana reads Estimated Hrs 3.00, Clocked Hrs 1.00, Labor Earned $300.00, Parts Earned $40.00 and Subtotal $340.00 (Line 1 and Line 2).',f'{p} Ben reads Estimated Hrs 1.00 and Subtotal $100.00.','Totals reads Estimated Hrs 4.00, Clocked Hrs 2.00 and Subtotal $440.00.'),
 CLI,('Click "Clocked lines only".','The chip reads "Lines: Clocked lines only".',f'{p} Ana reads Estimated Hrs 1.00, Clocked Hrs 1.00, Labor Earned $100.00, Parts Earned $40.00 and Subtotal $140.00 (Line 1 only).','Totals reads Estimated Hrs 2.00, Clocked Hrs 2.00 and Subtotal $240.00.'),
 ESC(),CT,(f'Untick {p} Ben.',f'{p} Ben is not selected.'),ESC(f'There is no {p} Ben row. {p} Ana still reads Subtotal $140.00.','Totals reads Estimated Hrs 1.00, Clocked Hrs 1.00, Labor Earned $100.00, Parts Earned $40.00 and Subtotal $140.00.')],
 'C-15','Each filter was checked alone; no test reads the figures and Totals with three of them narrowed together.')

p='TP-S5-58'
new('S5-58','With every technician selected, one new to the list comes in selected','SV-13758, S5-R8, S5-E1',[SIGN,WIN,STD,tq(p,'Ana','Cal'),cust(p),wo(p,1,'Line 1','1.00','100.00',None,'Ana','1.00'),
 wo(p,2,'Line 2','1.00','100.00',None,'Cal')+f' {p} Cal has no other counted line this month.'],
 [R,O(),CLI,('Click "Clocked lines only".','The chip reads "Lines: Clocked lines only".'),ESC(),('Click the Technician chip.',f'{p} Ana is in the list. {p} Cal is not. Every technician in the list is selected.'),ESC(),
 CLI,('Click "All lines".','The chip reads "Lines: All lines".'),ESC(f'The {p} Cal row shows.'),('Click the Technician chip.',f'{p} Cal is in the list and selected. Every technician is selected.')],
 'C-16','The tests only check that a new name comes in unselected when the filter is narrowed; a report that always adds new names unselected would hide people and still pass.')

p='TP-S5-59'
new('S5-59','A labor rate list gets its search box at nine options, not at eight','SV-13758, S5-R20',
 [f'Have a location made for this test, "{p} Location-A", with exactly seven labor rates and no work orders.',f"Sign in as a user whose role has 'Page Access → Reports' and 'Settings → Service', at {p} Location-A only.",WIN,STD,'Have Settings → Labor Rates open in a second browser tab.'],
 [R,O(),('Click the Labor Rate chip.','The list has eight options: "No labor rate" and the seven labor rates. There is no search box.'),ESC(),('Switch to the second tab.','The Labor Rates page shows.'),
 ('Click "New Labor Rate".','The New Labor Rate dialog opens.'),(f'Type "{p} Rate-8" in Name.',f'Name reads "{p} Rate-8".'),('Type 100.00 in Rate.','Rate reads 100.00.'),
 ('Click "Save & Close".',f'The dialog closes and {p} Rate-8 is listed.'),('Go back to the report tab.','The report shows.'),('Reload the page.','The report loads again.'),
 ('Click the Labor Rate chip.','The list now has nine options, and a search box reading "Search labor rates" is above them.')],
 'C-09','The rule is "more than 8 options", but only lists of nine and of two were tried, so a search box that starts too early was not seen.')

p='TP-S5-60'
new('S5-60','Deleted technician is offered only for a location that has such work','SV-13758, S5-R9',[sign2(p),WIN,STD,
 f'Use a {p} Location-A where no deleted technician has a counted line this month (a location made for this test, if yours has one).',
 f'Have a technician "{p} Dan": active staff member at {p} Location-B with Time Clock on.',cust(p),wo(p,1,'Line 1','1.00','100.00',None,'Dan',loc=f'at {p} Location-B').replace('It is assigned to '+p+' Dan,','It is assigned to '+p+' Dan only,'),
 f'After that work, the staff record of {p} Dan was deleted (Settings → Staff, Delete).'],
 [R,O(),('Click the Technician chip.','"Deleted technician" is not in the list.'),ESC(),CL,(f'Tick {p} Location-B.','Both locations are selected.'),ESC(),('Click the Technician chip.','"Deleted technician" is in the list.')],
 'C-11','Only the dates were tested; no test checks that "Deleted technician" follows the chosen locations.')

rng=['This week','Last week','This quarter','Last quarter']
rows=[R,('Click Sales By Customer.','Sales By Customer opens.')]
for x in rng: rows+=[('Click its date chip.','The date panel opens.'),(f'Click "{x}".',f'Sales By Customer shows {x[0].lower()+x[1:]}. Note its Labor total.')]
rows+=[R,O(),('Click the Invoiced tab.','The Invoiced tab shows.')]
for x in rng: rows+=[CDT,(f'Click "{x}".',f'Totals Labor Invoiced equals the Labor total you noted for "{x}", to the cent'+(': both reports start the week on the same day.' if x=='This week' else '.'))]
new('S5-61','Week and quarter ranges cover the same dates as Sales By Customer','SV-13758, S5-R1, S5-R2, S4-R20',[SIGN,WIN,STD,
 'Prepare this test over a weekend and run it from Monday to Friday, in one sitting. Make no invoice at this location while it runs.',
 'Have one work order at this location invoiced last Saturday and one invoiced last Sunday, each with one approved line marked Complete: labor $110.00 on the Saturday one and $130.00 on the Sunday one, no parts. They show whether both reports start the week on the same day.',
 'Have at least one invoice with labor at this location from Monday to today, one in last week and one in last quarter.',
 'Use a location where no work order has two invoices that are not void or was reopened after it was invoiced this quarter or last quarter: the two reports count those differently on purpose.',
 'Sales By Customer shows this same location only, with every other filter as it opens.'],rows,
 'C-27','This week, Last week, This quarter and Last quarter were never clicked in any test; they have to cover the same dates as on the other reports.')

p='TP-S7-30'
new('S7-30','Each figure column sorts the technicians, highest first','SV-13760, S7-R13, S7-R16, S7-R21',[SIGN,WIN,ALL,tq(p,'Ana','Ben','Cal'),cust(p),
 wo(p,1,'Line 1','2.00','200.00',None,'Ana','3.00'),wo(p,2,'Line 2','1.50','75.00','15.00','Ben','0.50'),wo(p,3,'Line 3','1.50','75.00','15.00','Ben','0.50'),wo(p,4,'Line 4','1.00','300.00','10.00','Cal','1.50')],
 [R,O(f'The three are in A to Z order: {p} Ana, {p} Ben, {p} Cal. Other technicians can stand between them; read only the order of these three, top to bottom.'),
 ('Click the Estimated Hrs column header.',f'Top to bottom: {p} Ben (3.00), {p} Ana (2.00), {p} Cal (1.00).'),
 ('Click the Clocked Hrs column header.',f'Top to bottom: {p} Ana (3.00), {p} Cal (1.50), {p} Ben (1.00).'),
 ('Click the Labor Delta column header.',f'Top to bottom: {p} Ben (+2.00), {p} Cal (-0.50), {p} Ana (-1.00).'),
 ('Click the Labor Delta column header again.',f'Top to bottom: {p} Ana (-1.00), {p} Cal (-0.50), {p} Ben (+2.00).'),
 ('Click the ELR column header.',f'Top to bottom: {p} Cal ($200.00/hr = 300 ÷ 1.50), {p} Ben ($150.00/hr = 150 ÷ 1.00), {p} Ana ($66.67/hr = 200 ÷ 3.00).'),
 ('Click the Jobs column header.',f'Top to bottom: {p} Ben (2), then {p} Ana and {p} Cal (1 each, so by name).'),
 ('Click the Labor Earned column header.',f'Top to bottom: {p} Cal ($300.00), {p} Ana ($200.00), {p} Ben ($150.00).'),
 ('Click the Parts Earned column header.',f'Top to bottom: {p} Ben ($30.00), {p} Cal ($10.00), {p} Ana ($0.00).')],
 'FD-12','Only Subtotal was ever used to sort the technicians; the other seven figure columns were not.')

p='TP-S7-31'
new('S7-31',"A technician's lines sort by each figure and a dash stays last",'SV-13760, S7-R18, S7-R21',[SIGN,WIN,STD,tq(p,'Ana'),cust(p),
 wo(p,1,'Line 1','1.00','100.00',None,'Ana','2.00'),wo(p,2,'Line 2','1.00','300.00',None,'Ana'),wo(p,3,'Line 3','1.00','200.00',None,'Ana','0.50')],
 [R,O(),(f'Click the chevron on the {p} Ana row.','The three lines show.'),
 ('Click the ELR column header.',f'Top to bottom: "{p} Line 3" ($400.00/hr = 200 ÷ 0.50), "{p} Line 1" ($50.00/hr = 100 ÷ 2.00), "{p} Line 2" (dash).'),
 ('Click the ELR column header again.',f'Top to bottom: "{p} Line 1" ($50.00/hr), "{p} Line 3" ($400.00/hr), "{p} Line 2" (dash, still last).'),
 ('Click the Labor Delta column header.',f'Top to bottom: "{p} Line 2" (+1.00), "{p} Line 3" (+0.50), "{p} Line 1" (-1.00).'),
 ('Click the Clocked Hrs column header.',f'Top to bottom: "{p} Line 1" (2.00), "{p} Line 3" (0.50), "{p} Line 2" (0.00).'),
 ('Click the Labor Earned column header.',f'Top to bottom: "{p} Line 2" ($300.00), "{p} Line 3" ($200.00), "{p} Line 1" ($100.00).')],
 'FD-13',"A technician's lines were only sorted by Subtotal, and never with a dash among them.")

p='TP-S7-32'
def w32(i,l,L,r,lab,who): return f'Have work order {i} for "{p} Customer" at {p} Location-{L} with one approved line, "{p} {l}", on labor rate {p} {r}: Estimated time 1.00 hours, labor ${lab} and no parts. {p} {who} clocked into it for exactly 1.00 hour today {CLK}, and it is marked Complete today.'
new('S7-32','WO Line, Location and Billed Labor Rate sort lines inside each technician','SV-13760, S7-R13, S7-R17',[sign2(p),WIN,ALL,
 f'Have technicians "{p} Ana", "{p} Ben": active staff members at both locations with Time Clock on.',cust(p),
 f'Have labor rates "{p} Rate-A" at $100.00 per hour and "{p} Rate-C" at $200.00 per hour at {p} Location-A, and "{p} Rate-B" at $150.00 per hour at {p} Location-B.',
 w32(1,'Brake check','A','Rate-A','100.00','Ana'),w32(2,'Alignment','B','Rate-B','150.00','Ana'),w32(3,'Air test','A','Rate-C','200.00','Ben')],
 [R,O(),*LOC3,('Click the double chevron in the column header row.','Every technician is expanded.'),
 ('Click the WO Line column header.',f'Under {p} Ana: "{p} Alignment", then "{p} Brake check".',f'{p} Ana is still above {p} Ben, although the line of {p} Ben ("{p} Air test") is first in the alphabet.'),
 ('Click the Location column header.',f'Under {p} Ana: "{p} Brake check" ({p} Location-A), then "{p} Alignment" ({p} Location-B).',f'{p} Ana is still above {p} Ben.'),
 ('Click the Billed Labor Rate column header.',f'Under {p} Ana: "{p} Alignment" ($150.00), then "{p} Brake check" ($100.00).',f'{p} Ana is still above {p} Ben, although the line of {p} Ben has the highest rate ($200.00).'),
 ('Click the Billed Labor Rate column header again.',f'Under {p} Ana: "{p} Brake check" ($100.00), then "{p} Alignment" ($150.00).',f'{p} Ana is still above {p} Ben.')],
 'FD-14','Sorting by these three columns was never tested.')

p='TP-S7-33'
new('S7-33','Lines finished on the same day sort by work order number, not by time','SV-13760, S7-R19, S7-R21',[SIGN,WIN,STD,tq(p,'Ana'),cust(p),
 f'Have work orders 1, 2 and 3 for "{p} Customer", made in that order at this location so that their numbers go up, with one approved line each: "{p} Line 1", "{p} Line 2" and "{p} Line 3" (each Estimated time 1.00 hours, labor $100.00 and no parts).',
 f'{p} Ana clocked into each line for exactly 1.00 hour today {CLK}.',
 f'All three lines are marked Complete today, a few minutes apart, in this order: "{p} Line 2", "{p} Line 3", "{p} Line 1".'],
 [R,O(),(f'Click the chevron on the {p} Ana row.',"The three lines show, all with today's date."),
 ('Click the Date column header.',f'"{p} Line 1", "{p} Line 2", "{p} Line 3": the smallest work order number first, not the line finished first.')],
 'FD-15','No test has lines with the same date, so a report that sorts by the clock time was not seen.')

p='TP-S7-34'
new('S7-34','Equal lines of one work order keep the newest first','SV-13760, S7-R21, S6-R6',[SIGN,WIN,STD,
 'Prepare this test over two days of the same month, and mark the lines Complete at about midday (12:00) test location time, so none can fall on another day.',tq(p,'Ana'),cust(p),
 f'Have one work order for "{p} Customer" at this location with three approved lines, each Estimated time 1.00 hours and no parts: "{p} Line 1" (labor $100.00, marked Complete yesterday), "{p} Line 2" (labor $100.00, marked Complete today) and "{p} Line 3" (labor $300.00, marked Complete yesterday).',
 f'{p} Ana clocked into each line for exactly 1.00 hour before it was marked Complete {CLK}.'],
 [R,O(),(f'Click the chevron on the {p} Ana row.',f'"{p} Line 2" (today) is above "{p} Line 1" and "{p} Line 3" (yesterday).'),
 ('Click the Subtotal column header.',f'"{p} Line 3" ($300.00), then "{p} Line 2" ($100.00, today), then "{p} Line 1" ($100.00, yesterday): the two equal lines keep the newest first.')],
 'FD-15','No test has two lines with the same amount on one work order, where the usual newest-first order has to decide.')

p='TP-S7-35'
new('S7-35','On Invoiced the Invoice column sorts by the number after the prefix','SV-13760, S7-R17, S7-R20',
 [sign2(p).replace(' Location-B, with',' Location-B, whose number prefixes differ (for example S2 and S3), with'),WIN,STD,f'Have a technician "{p} Ana": active staff member at both locations with Time Clock on.',cust(p),
 f'Have one work order for "{p} Customer" at each location, each with one approved line (Estimated time 1.00 hours, labor $100.00, no parts) that {p} Ana clocked into for exactly 1.00 hour today {CLK}, marked Complete today and invoiced today.',
 'The invoice whose prefix is first in the alphabet has the larger number (for example S2-10000 and S3-9999).'],
 [R,O(),*LOC3,('Click the Invoiced tab.','The Invoiced tab shows.'),(f'Click the chevron on the {p} Ana row.','The two lines show.'),
 ('Click the Invoice column header.','The smaller number (for example S3-9999) is above the larger (for example S2-10000): the prefix does not change the order.'),
 ('Click the Invoice column header again.','The larger number is above the smaller.')],
 'FD-16','Only the Work Order column was sorted by number; the Invoice column was never clicked.')

REJECTED+= [
 dict(finding='B-22 / G-21 for step 11 of 10006301',reason='Left as "Save & Close": that is the New Labor Rate dialog, and only the Edit Line button is confirmed as "Save & close".'),
 dict(finding='C-28, C-30, FD-18, FD-19, FD-20, FD-21, FD-22',reason='Questions for the PO, not drafted.'),
 dict(finding='C-29 (question part)',reason='Only the wording was changed; which spelling shows stays open.'),
 dict(finding='C-27 (question and line-by-line boundary test)',reason='Replaced by S5-61, the comparison with Sales By Customer.'),
 dict(finding='C-01, FD-02, FD-03, FD-04 (except its text change in 10006310), C-21',reason='Left to the lead.'),
 dict(finding='FD-07 for 10006235 (S3-11)',reason='Not drafted: closing and reopening the browser is now checked in 10006354 for tab, sort and columns together; one test is enough.'),
 dict(finding='FD-14, FD-16: Full View in the sign-in line of the new tests',reason='Left out: no step of these tests needs it.'),
 dict(finding='C-14: "The Technician chip reads Technician: No technicians"',reason='Left out of the new test: the PRD gives such a text for Location only, and the design test D-100 already checks the chip.'),
]

# ---------------------------------------------------------------- checks
TWO=re.compile(r'\b(and|then)\s+(click|tick|untick|press|type|open|close|turn|choose|pick|select|scroll|hover|paste|reload)\b',re.I)
def check(d,name):
    assert len(d['steps'])==len(d['exp']),(name,len(d['steps']),len(d['exp'])); assert all(d['exp']) and all(x.strip() for r in d['exp'] for x in r)
    assert len(d['title'])<=80 and ';' not in d['title'],(name,len(d['title']))
    for s in d['steps']: assert not TWO.search(s),(name,s); assert 'leave only' not in s,(name,s); assert len(re.findall(r'\.\s',s))==0,(name,s)
    txt=' '.join(d['pre']+d['steps']+[x for r in d['exp'] for x in r]); assert 'mark this test Blocked' not in txt and not re.search(r'\bC?100\d{5}\b',txt),name
    assert d['tail'][-1].startswith('AUTOMATION: '),name
    pfx=set(re.findall(r'TP-(S\d+-\d+)',txt)); key=d['key']; a,b=key.split('-'); assert pfx<= {f'{a}-{int(b)}'},(name,pfx)
for i,d in E.items():
    check(d,i); o=load(i); assert any(d[k]!=o[k] for k in('title','pre','steps','exp')),i; assert d['pics']==o['pics'] and d['kind'] in('content','wording') and d['why'] and i not in(10008171,10008172,10008173)
    if d['kind']=='wording': assert d['tail']==o['tail'],i
    dump(d)
for d in N: check(d,d['key']); assert d['key'] not in KEY.values()
assert len({d['title'] for d in N}|{c['title'] for c in LIVE.values()})==len(N)+len({c['title'] for c in LIVE.values()})
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'drafts-W3.json')
json.dump(dict(edits=E,new=N,rejected=REJECTED),open(out,'w'),ensure_ascii=False,indent=1)
k=[d['kind'] for d in E.values()]
print('content',k.count('content'),'wording',k.count('wording'),'new',len(N),'rejected',len(REJECTED))
