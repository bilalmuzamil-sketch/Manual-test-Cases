#!/usr/bin/env python3
"""FM - Sales by Technician: change list for PRD v29 (15 Dec..25 Dec 2026), Chris Ward's answers 4 and 14, and the design of 14 Dec 21:37 UTC.
Base: authoring/FINAL-DRAFTS.json (v23). Writes CHANGE-LIST.json {update:[case], create:[case], remove:[...], why:{}} and changes nothing else."""
import json, os, copy, re
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
B=json.load(open(P+'/authoring/FINAL-DRAFTS.json')); D={d['key']:d for d in B}
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/25/2026'
AUTOTESTS='AUTOMATION: HOLD - covered by automated tests, no hand test (Chris Ward, answer 14, 24 Dec 2026)'
DESK='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
CLK=' (clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record so it runs exactly the time given)'
U,C,WHY={},{},{}; PICONLY=set()
def exp(steps): return [s for s,_ in steps],[{'step':i+1,'results':(r if isinstance(r,list) else [r])} for i,(_,r) in enumerate(steps)]
def upd(k,why,**kw):
    d=U.get(k) or copy.deepcopy(D[k]); d.update(kw); d['action']='update'
    if 'automation' not in kw and 'HOLD' not in d['automation']: d['automation']=AUTO
    U[k]=d; WHY[k]=(WHY[k]+' ' if k in WHY else '')+why; return d
def new(k,folder,title,pre,steps,refs,basis,why,held=False,pictures=(),automation=AUTO):
    s,e=exp(steps); C[k]=dict(key=k,action='create',folder_path=folder,title=title,preconditions=pre,steps=s,expected=e,automation=automation,refs=refs,pictures=list(pictures),basis=basis,held=held); WHY[k]=why
def fol(k): return D[k]['folder_path']
OPEN=[('Click Reports in the top menu.','The Reports menu opens.'),('Click Technician Production in the Performance group.','The "Technician Production" report opens on the Completed tab.')]
def sub(k,why,pairs,**kw):
    d=copy.deepcopy(U.get(k) or D[k]); t=json.dumps(d,ensure_ascii=False)
    for a,b in pairs:
        a2,b2=json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]
        assert a2 in t,(k,a); t=t.replace(a2,b2)
    d=json.loads(t); d.update(kw); return upd(k,why,**d)

# --- PRD S5-R3, S6-R8: each line counts on the day at its own location -------------------------------------------------
LOC=["Sign in as a user whose role has 'Page Access → Reports' and 'Work Orders → View mode → Full View', at two locations, {k} Location-A with time zone UTC+14 (for example Pacific/Kiritimati) and {k} Location-B with time zone UTC-11 (for example Pacific/Pago_Pago).",DESK,
 'Run the whole test, setup included, between 12:00 and 09:00 UTC on one stretch, so that no day changes at either location while you work. At any moment in that window the date at {k} Location-A is one day later than at {k} Location-B.',
 'Have a technician "{k} Ana": active staff member at both locations with Time Clock on.','Have a customer named "{k} Customer".',
 'Have work order 1 for "{k} Customer" at {k} Location-A with one approved line, "{k} Line 1", and work order 2 at {k} Location-B with one approved line, "{k} Line 2": each Estimated time 1.00 hours, labor $100.00 and no parts.',
 '{k} Ana clocked into each line for exactly 1.00 hour just now'+CLK+'.']
def loc(k,*extra): return [x.replace('{k}',k) for x in LOC+list(extra)]
k='TP-S5-3'
steps=[('Switch to TP-S5-3 Location-A in the top bar.','TP-S5-3 Location-A is the active location.')]+OPEN+[
 ('Click the Location chip.','The Location panel opens.'),('Click "Select all".','Both locations are selected.'),('Press Escape to close the panel.','The panel closes.'),
 ('Click the Date chip.','The Date panel opens.'),('Click "Today".','The Date chip reads Today.'),
 ('Click the chevron on the TP-S5-3 Ana row.','Only "TP-S5-3 Line 1" is listed: at its own location, TP-S5-3 Location-A, it was finished today.'),
 ('Click the Date chip.','The Date panel opens.'),('Click "Yesterday".','The Date chip reads Yesterday.'),
 ('Click the chevron on the TP-S5-3 Ana row.','Only "TP-S5-3 Line 2" is listed: at its own location, TP-S5-3 Location-B, it was finished on the day that is yesterday at TP-S5-3 Location-A.'),
 ('Switch to TP-S5-3 Location-B in the top bar.','TP-S5-3 Location-B is the active location.'),('Click the Date chip.','The Date panel opens.'),
 ('Click "Today".','The Date chip reads Today.'),
 ('Click the Location chip.','The Location panel opens.'),('Make sure both locations are ticked.','Both locations are ticked.'),('Press Escape to close the panel.','The panel closes.'),
 ('Click the chevron on the TP-S5-3 Ana row.','Only "TP-S5-3 Line 2" is listed: "Today" now takes its date from TP-S5-3 Location-B. "TP-S5-3 Line 1" is not listed, because it still counts on its own location\'s day.')]
s,e=exp(steps)
upd('S5-03','PRD v29 S5-R3 changed: each line counts on the day at its work order\'s own location; only presets such as Today use the signed-in location. The old test expected the opposite.',title="Each line counts on the day at its own location, whoever runs the report",preconditions=loc(k,'"TP-S5-3 Line 1" and "TP-S5-3 Line 2" are both marked Complete just now, one right after the other.'),steps=s,expected=e,refs='SV-13758, S5-R3')
k='TP-S5-37'
new('S5-37',fol('S5-03'),'An invoice counts on the day at its own location',loc(k,'Both lines are marked Complete, and work orders 1 and 2 are both invoiced just now, one right after the other.'),
 [('Switch to TP-S5-37 Location-A in the top bar.','TP-S5-37 Location-A is the active location.')]+OPEN+[('Click the Invoiced tab.','The Invoiced tab shows.'),
 ('Click the Location chip.','The Location panel opens.'),('Click "Select all".','Both locations are selected.'),('Press Escape to close the panel.','The panel closes.'),
 ('Click the Date chip.','The Date panel opens.'),('Click "Today".','TP-S5-37 Ana reads Labor Invoiced $100.00: only work order 1 was invoiced today at its own location.'),
 ('Click the Date chip.','The Date panel opens.'),('Click "Yesterday".','TP-S5-37 Ana reads Labor Invoiced $100.00: only work order 2, invoiced on the day that is yesterday at TP-S5-37 Location-A.'),
 ('Click the chevron on the TP-S5-37 Ana row.','Only "TP-S5-37 Line 2" is listed.')],'SV-13758, S5-R3',['S5-R3'],'New: PRD v29 S5-R3, the same rule on the Invoiced tab.')
k='TP-S6-30'
new('S6-30',fol('S6-07'),"A line's Date shows the day at its own location",loc(k,'"TP-S6-30 Line 1" and "TP-S6-30 Line 2" are both marked Complete just now, one right after the other.'),
 [('Switch to TP-S6-30 Location-A in the top bar.','TP-S6-30 Location-A is the active location.')]+OPEN+[
 ('Click the Location chip.','The Location panel opens.'),('Click "Select all".','Both locations are selected.'),('Press Escape to close the panel.','The panel closes.'),
 ('Click the Date chip.','The Date panel opens.'),('Click yesterday\'s date in the calendar.','The start date is set.'),('Click today\'s date in the calendar.','The end date is set.'),('Click "Apply".','The Date chip shows the two days.'),
 ('Click the chevron on the TP-S6-30 Ana row.',['"TP-S6-30 Line 1" shows today\'s date at TP-S6-30 Location-A, for example "Oct 27 2025".','"TP-S6-30 Line 2" shows the day before, for example "Oct 26 2025": the date at TP-S6-30 Location-B when it was finished.'])],
 'SV-13759, S6-R8, S5-R3',['S6-R8','S5-R3'],'New: PRD v29 S6-R8, the Date column is in the time zone of the line\'s location.')

# --- Filter panels: "Select all", grey count, "Clear selection" (answer 4, PRD v29 S5-R8/R12/R18) ------------------------
W4='Chris\'s answer 4 and PRD v29: the panels have "Select all" and "Clear selection" (was "All technicians", "All labor rates", "All locations").'
CL=('Clear every technician.','Click "Select all" to untick every technician.')
sub('S5-11',W4,[CL,('Click \\"All technicians\\".'.replace('\\',''),'Click "Select all".')])
sub('S5-15',W4,[CL])
sub('S5-17',W4,[('Clear every labor rate.','Click "Select all" to untick every labor rate.'),('Click "All labor rates".','Click "Select all".')],title='Select all in the Labor Rate panel selects every labor rate')
for k in ('S5-23','S5-24','S6-19','S6-26','S7-03','S7-13','S8-06','S8-11','S9-05'): sub(k,W4,[('Click "All locations".','Click "Select all".')])
sub('S9-01',W4,[CL]); sub('S9-03',W4,[('Click "All locations".','Click "Select all".'),CL])
d=copy.deepcopy(D['D-93'])
s,e=exp(OPEN+[('Click the Technician chip.',['The Technician panel opens. Its top row reads "Select all", with a grey count of the ticked names on the right, for example "9 selected".','A "Clear selection" link sits at the bottom of the panel, as on every other report\'s filter panels.']),
 ('Untick "TP-D-93 Ivy".','The grey count goes down by one.'),
 ('Press Escape to close the panel.','The panel closes.'),('Click the Labor Rate chip.',['The Labor Rate panel opens. Its top row reads "Select all", with a grey count of the selected labor rates on the right.','A "Clear selection" link sits at the bottom of the panel.'])])
upd('D-93',W4,title='Design: Filter panels have Select all, a grey count and Clear selection',steps=s,expected=e)

# --- Clearing every location / labor rate (S5-N5) ------------------------------------------------------------------------
pre=[x.replace('TP-S5-24','TP-S5-38') for x in D['S5-24']['preconditions']]
new('S5-38',fol('S5-24'),'Clearing every location shows the empty state and No locations',pre,OPEN+[('Click the Location chip.','The Location panel opens.'),('Untick TP-S5-38 Location-A.','No location is ticked.'),
 ('Press Escape to close the panel.',['The Location chip reads "Location: No locations".','The table shows "No record matches these filters" and "Try changing filters to widen your results.", and no technician row shows.','A "Clear all filters" button shows.']),
 ('Click "Clear all filters".','The Location chip is back on the active location, and TP-S5-38 Ana shows again.')],'SV-13758, S5-N5, S9-R1, S9-R3',['S5-N5','S9-R1','S9-R3'],'New: PRD v29 S5-N5 (every location deselected). Sales By Customer shipped a bug here (SV-14364: the chip said No locations while figures still showed).')
pre=[x.replace('TP-S5-15','TP-S5-39') for x in D['S5-15']['preconditions']]
new('S5-39',fol('S5-17'),'Clearing every labor rate shows the empty state',pre,OPEN+[('Click the Labor Rate chip.','The Labor Rate panel opens.'),('Click "Select all" to untick every labor rate.','No labor rate is selected.'),
 ('Press Escape to close the panel.','The table shows "No record matches these filters" and "Try changing filters to widen your results.", and no technician row shows.')],'SV-13758, S5-N5, S9-R1',['S5-N5','S9-R1'],'New: S5-N5 also names every labor rate; no test cleared them and checked the table.')

# --- Fees as well as discounts (S4-R15, S4-R17, S4-E9) ---------------------------------------------------------------------
pre=[x.replace('TP-S4-15','TP-S4-29') for x in D['S4-16']['preconditions'][:2]+D['S4-15']['preconditions'][2:]]
pre=[x for x in pre if 'part discount' not in x and 'is invoiced today' not in x]+['A $25.00 part fee is put on "TP-S4-29 Line A"\'s part.','Work order 1 is not invoiced yet.','Have work order 1 open in a second browser tab.']
new('S4-29',fol('S4-15'),'A part fee on one line stays on that line once it is invoiced',pre,OPEN+[
 ('Click the chevron on the TP-S4-29 Ana row.','"TP-S4-29 Line A" reads Parts Earned $325.00 ($300.00 plus its own $25.00 fee) and "TP-S4-29 Line B" reads $100.00.'),
 ('Switch to the second tab.','Work order 1 shows.'),('Open the Finance tab.','The Finance tab opens.'),('Click "Create invoice".','Work order 1 is invoiced.'),
 ('Go back to the report tab.','The report shows.'),('Click the Invoiced tab.','The Invoiced tab shows.'),('Reload the page.','The Invoiced tab shows again with the new invoice.'),
 ('Click the chevron on the TP-S4-29 Ana row.','"TP-S4-29 Line A" reads Parts Invoiced $325.00 and "TP-S4-29 Line B" reads $100.00.')],
 'SV-13757, S4-R15, S4-R17, S4-E9',['S4-R15','S4-R17','S4-E9'],'New: PRD v29 now names part-line fees as well as discounts; only a discount was tested.')

# --- One-cent difference between daily reports (S4-E10) -----------------------------------------------------------------------
new('S4-30',fol('S4-15'),'Daily reports can differ by one cent from the report for both days',[D['S4-11']['preconditions'][0],DESK,'Prepare this case over two days.','Make each Complete mark named below at about midday (12:00) test location time.',
 'Have a technician "TP-S4-30 Ana": active staff member at this location with Time Clock on.','Have a customer named "TP-S4-30 Customer".',
 'Have work order 1 for "TP-S4-30 Customer" at this location with two approved lines, "TP-S4-30 Line A" and "TP-S4-30 Line B": each Estimated time 1.00 hours, labor $100.00 and no parts, each assigned to TP-S4-30 Ana, nobody clocked into them.',
 "A $25.01 labor fee is put on work order 1's labor as a whole, not on one line.",'"TP-S4-30 Line A" was marked Complete yesterday and "TP-S4-30 Line B" is marked Complete today. Work order 1 is not invoiced.'],
 OPEN+[('Click the Technician chip.','The Technician panel opens.'),('Click "Select all" to untick every technician.','No technician is selected.'),('Tick "TP-S4-30 Ana".','Only TP-S4-30 Ana is selected.'),('Press Escape to close the panel.','Only the TP-S4-30 Ana row and Totals show.'),
 ('Click the Date chip.','The Date panel opens.'),('Click "Yesterday".','TP-S4-30 Ana reads Labor Earned $112.50 or $112.51. Note it.'),('Click the Date chip.','The Date panel opens.'),('Click "Today".','TP-S4-30 Ana reads Labor Earned $112.50 or $112.51. Note it.'),
 ('Click the Date chip.','The Date panel opens.'),('Click yesterday\'s date in the calendar.','The start date is set.'),('Click today\'s date in the calendar.','The end date is set.'),('Click "Apply".',['TP-S4-30 Ana reads Labor Earned $225.01, exactly the two lines plus the whole fee ($200.00 + $25.01).','The two amounts you noted add up to $225.00, $225.01 or $225.02: at most one cent away.'])],
 'SV-13757, S4-E10, S4-R19',['S4-E10','S4-R19'],'New: PRD v29 S4-E10.')

# --- Records today's app cannot make (answer 14) ------------------------------------------------------------------------------
W14='Chris\'s answer 14 (24 Dec): keep the test written, mark it "Covered by automated tests", skip it on QA and staging.'
for k in ('S3-13','S4-20'): upd(k,W14,automation=AUTOTESTS,held=True)
pre=D['S3-13']['preconditions'][:2]+['Have a technician "TP-S4-31 Ana": active staff member at this location with Time Clock on.','Have a customer named "TP-S4-31 Customer".',
 'Have work order 1 for "TP-S4-31 Customer" at this location with one approved line, "TP-S4-31 Line A": Estimated time 1.00 hours, labor $100.00 and parts $80.00, clocked by TP-S4-31 Ana for exactly 1.00 hour, marked Complete and invoiced today.',
 'After that, a second approved line, "TP-S4-31 Line B" (Estimated time 1.00 hours, labor $50.00 and parts $40.00), was added to work order 1, clocked by TP-S4-31 Ana for exactly 1.00 hour and marked Complete today. The invoice does not include it.']
new('S4-31',fol('S4-20'),'A line added after invoicing gets nothing from that invoice',pre,OPEN+[('Click the Invoiced tab.','TP-S4-31 Ana reads Labor Invoiced $100.00 and Parts Invoiced $80.00.'),
 ('Click the chevron on the TP-S4-31 Ana row.','"TP-S4-31 Line A" reads Labor Invoiced $100.00 and Parts Invoiced $80.00, and "TP-S4-31 Line B" reads $0.00 for both.')],
 'SV-13757, S4-E8, S4-R15',['S4-E8'],'New: Chris\'s answer 14: "The S4-E8 case can be written the same way", marked as covered by automated tests.',held=True,automation=AUTOTESTS)


# ===== Design of 14 Dec 21:37 UTC: exact edits from DESIGN-PART-A.md / DESIGN-PART-B.md =====================================
def steps_of(d): return [[t,d['expected'][i]['results']] for i,t in enumerate(d['steps'])]
def put(k,why,S,**kw):
    s,e=exp([(a,b) for a,b in S]); upd(k,why,steps=s,expected=e,**kw)
def cur(k): return copy.deepcopy(U.get(k) or D[k])
WD='Design of 14 Dec: the Date panel is a calendar with ready ranges and Apply; there is no "Custom" button to click.'
NEXTM=[['With the arrow beside the month, show next month in the calendar.',['The calendar shows next month.']],['Click the first day of next month.',['The start date is set.']],['Click the last day of next month.',['The end date is set.']]]
for k in ('D-29','S2-18','S8-20','S9-02'):
    S=steps_of(cur(k)); i=S.index(next(x for x in S if x[0]=='Click "Custom".'))
    j=next(n for n in range(i,len(S)) if 'No record matches' in ' '.join(S[n][1]))
    put(k,WD,S[:i]+NEXTM+[['Click "Apply".',S[j][1]]]+S[j+1:])
def years(k,endtext,endres,after):
    S=steps_of(cur(k)); i=next(n for n,x in enumerate(S) if x[0]=='Click "Custom".')
    return S[:i]+[['With the arrows beside the month and the year, show January 2025 in the calendar.',['The calendar shows January 2025.']],['Click January 1, 2025.',['The start date is set.']],
      ['With the arrow beside the year, show January 2026 in the calendar.',['The calendar shows January 2026.']],[endtext,endres]]+after,S
S,o=years('S5-04','Click January 1, 2026.',['The panel reads "Range: 366 days", with no "(max 366)" beside it.'],[]); put('S5-04',WD,S+[['Click "Apply".',o[5][1]]]+o[6:])
S,o=years('S5-05','Click January 2, 2026.',['The panel shows "Range: 367 days (max 366)".'],[['Try to click "Apply".',['The range is not applied: the Date chip still reads "This month".']]]); put('S5-05',WD,S)
S,o=years('S9-08','Click January 1, 2026.',['The end date is set.'],[]); put('S9-08',WD,S+[['Click "Apply".',['The range is applied.']]]+o[6:])
d=cur('S8-17'); S=steps_of(d); i=next(n for n,x in enumerate(S) if x[0]=='Click "Custom".')
put('S8-17',WD,S[:i]+[['Click the first day of this month in the calendar.',['The start date is set.']],['Click today\'s date in the calendar.',['The end date is set.']],['Click "Apply".',['The range is applied.']]]+S[i+3:],preconditions=d['preconditions'][:2]+['Run this test on the 2nd day of the month or later, so the start and end dates differ.']+d['preconditions'][2:])
PRESETS='Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year, Last year'
S=steps_of(cur('S5-02')); S[2]=['Click the Date chip.',['The Date panel lists these ready ranges, in this order: '+PRESETS+'.','A calendar beside them lets you pick a custom range.']]
put('S5-02',WD+' The entry "Custom" in the list waits on new question 15; the ready ranges are tested now.',S,title='Date offers ten ready ranges and a calendar, and starts on This month')
S=steps_of(cur('D-06')); S[2][1]=[S[2][1][0],'On the left, under "Select a date range", are the month and the year, each between two small arrows, and a Sunday to Saturday calendar with a thin circle around today.','On the right are the ready ranges as plain grey text, with no radio circles, top to bottom: '+PRESETS+'. "This month" is blue on a light blue band.','Under a thin line are a grey "Range:" count of days on the left, and "Today" and a blue "Apply" button with white text on the right.']
put('D-06',WD,S,title='Design: The Date panel has a calendar beside a list of ready ranges')
S=steps_of(cur('D-08')); S[2][1]=[S[2][1][0],'Under the search box a "Select all" row, ticked, shows a grey count of the ticked names on the right.','Under it, the nine technicians are listed A to Z, each with a square checkbox with a blue outline and a blue tick; the list scrolls inside the panel.','A "Clear selection" link stays at the bottom of the panel, under a thin line.']; put('D-08',W4,S)
S=steps_of(cur('D-10')); S[2][1]+=['The top row reads "Select all", unticked, with a grey "1 selected" on the right.','A "Clear selection" link sits at the bottom of the panel.']; put('D-10',W4,S)
sub('D-30','Design: every technician is cleared with the Select all row.',[('Untick every technician in the list.','Click "Select all" to untick every technician.')])
WW='Window width: measured on the design pictures, the chips cannot sit as the test says at the old width.'
W1700=DESK
sub('S5-01',WW,[(W1700,W1700.replace('1,700','1,920')),(steps_of(D['S5-01'])[1][1][0],'On the same row as the Invoiced and Completed tabs, at its right end, the chips read in this order: Date, Hours, Lines, Technician, Labor Rate, Location.')])
sub('S3-01',WW,[(W1700,W1700.replace('1,700','1,920'))])
sub('S5-31',WW+' At 1,000 px the phone layout shows instead (S10-N1).',[('about 1,000 px wide','about 1,600 px wide')])
d=cur('D-05'); d['preconditions'][0]="Sign in as a user whose role has 'Page Access → Reports' and 'Work Orders → View mode → Full View', at two locations, TP-D-5 Location-A and TP-D-5 Location-B."
S=steps_of(d); S[1][1][1]=S[1][1][1].split(' (or every chip')[0]+'.'; put('D-05','The look needs six chips, so the account needs two locations.',S,preconditions=d['preconditions'])
sub('D-12','Design: every chevron is blue, open or closed.',[("TP-D-12 Ana's chevron turns blue and points down.","TP-D-12 Ana's chevron points down; it is blue, like the chevron on every other row.")])
sub('D-33','Design: no visible border, blue ticks, Select all and Clear selection.',[('A dark card with white text and a faint border opens;','A dark card with white text opens;'),('A dark card opens; the search box has a light grey outline and the checkboxes are blue with white ticks.','A dark card opens; the search box has a light grey outline, and each checkbox has a blue outline and a blue tick. The top row reads "Select all" with a grey count on the right, and "Clear selection" sits at the bottom.')])
sub('S6-03','PRD S6-R3 and the new picture: the pinned row shows only the chevron and the name.',[('while the lines scroll under it.','while the lines scroll under it. It shows only the chevron and the name in bold, with no figures.')])
S=steps_of(cur('D-18')); S[2][1]+=['The list reads, top to bottom: Date, Work Order, Customer, WO Line, Jobs, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Billed Labor Rate, Labor Earned, Parts Earned, Subtotal (scroll the list to see the last ones).']; put('D-18','The new picture shows the order of the list; no test checked it.',S)
sub('D-28','The new picture shows where the message sits and its "Close".',[('A solid red toast with white text and a white warning triangle on its left shows','A solid red toast at the bottom right, with white text, a white warning triangle on its left and "Close" in white on its right, shows')])
sub('D-26','The new PDF picture shows the words in normal text, the PRD says the PDF reads like the screen (small muted text). The colour is left out until new question 18 is answered.',[('"Not clocked" shows in regular grey text in the Technician column','"Not clocked" shows in the Technician column')])
WF='Fault in our own test, found while comparing.'
sub('S5-19',WF+' The option is called only "Deleted labor rate".',[('leave only TP-S5-19 Deleted labor rate selected','leave only "Deleted labor rate" selected')])
sub('S5-22',WF+' The option is called only "No labor rate".',[('leave only TP-S5-22 No labor rate selected','leave only "No labor rate" selected')])
sub('S4-03',WF+' The row is called only "Unassigned".',[('Click the chevron on the TP-S4-3 Unassigned row.','Click the chevron on the Unassigned row.')])
sub('S4-27',WF+' The row is called only "Deleted technician".',[('Click the chevron on the TP-S4-27 Deleted technician row.','Click the chevron on the "Deleted technician" row.')])
WC=WF+' Changing the tab or Hours, or a reload, closes the open lines (S6-E1, S7-R22), so the line must be opened again.'
S=steps_of(cur('S6-19')); r=S[6][1]; put('S6-19',WC,S[:6]+[[S[6][0],['The Invoiced tab shows.']],['Click the chevron on the TP-S6-19 Ana row.',r]])
S=steps_of(cur('S4-21')); r=S[4][1]; put('S4-21',WC,S[:4]+[[S[4][0],['The hours column reads "Tech Hrs".']],['Click the chevron on the TP-S4-21 Ana row.',r]])
S=steps_of(cur('S4-16')); r=S[7][1]; put('S4-16',WC,S[:7]+[[S[7][0],['The report shows on Completed.']],['Click the chevron on the TP-S4-16 Ana row.',r]]+S[8:])
for k in ('S11-05','S11-06'):
    S=steps_of(cur(k)); S[1][1]=S[1][1]+S[2][1]; S[2][1]=['The Reports menu opens.']; put(k,WF+' The card is read on My Timesheets, one step earlier.',S)
S=steps_of(cur('S11-12')); S[0]=['Open the menu with the three-line icon at the top left.',['The menu opens.']]; put('S11-12',WF+' A phone shows a three-line icon, not the user\'s name.',S)
for k,n in (('S7-26','26'),('S7-27','27')): sub(k,WF+' The customer name was 36 characters and the column fits about 28 (S7-R23).',[('TP-S7-%s Customer Name Of 28 Letters'%n,'TP-S7-%s Harbor Trucks'%n)])
S=steps_of(cur('S11-16')); S=S[:3]+[['Click one day in the calendar and no second day.',['The card is not shown, and the table shows no rows.']]]
put('S11-16',WD+' The result stays the PRD\'s; question 15 also asks whether My Timesheets has this panel.',S)

# --- New design tests ------------------------------------------------------------------------------------------------------
R="Sign in as a user whose role has 'Page Access → Reports', at the test location."
NC='New: design of 14 Dec. '
def three(k,names):
    return [R,DESK]+['Have technicians %s: active staff members at this location with Time Clock on.'%', '.join('"%s %s"'%(k,n) for n in names),'Have a customer named "%s Customer".'%k]
k='TP-D-98'
new('D-98',fol('D-08'),'Design: The grey count in the Technician panel follows the ticks',three(k,['Ana','Ben','Cal'])+['Have work order 1 for "TP-D-98 Customer" at this location with three approved lines (Estimated time 1.00 hours, labor $100.00 each), each assigned to a different one of the three technicians, nobody clocked into them, all marked Complete today.'],
 OPEN+[('Click the Technician chip.','"Select all" is ticked, and the grey count beside it equals the number of names in the list. Note it.'),('Untick TP-D-98 Ana.','The count goes down by one, and "Select all" no longer shows a full tick.'),('Tick TP-D-98 Ana.','The count is back to the first number, and "Select all" is ticked again.')],
 'SV-13758, S5-R8',['S5-R8'],NC+'No test checked that the count changes.',pictures=['NEW:fl_tech.png'])
k='TP-D-99'
new('D-99',fol('D-34') ,'Design: In dark mode the pinned technician name stays readable',[R,'Use a desktop browser window about 1,700 px wide with the sidebar open, in dark mode.','Have a technician "TP-D-99 Ana": active staff member at this location with Time Clock on.','Have a customer named "TP-D-99 Customer".','Have work order 1 for "TP-D-99 Customer" at this location with 30 approved lines (Estimated time 1.00 hours, labor $100.00 each) assigned to TP-D-99 Ana, nobody clocked into them, all marked Complete today.'],
 OPEN+[('Click the chevron on the TP-D-99 Ana row.',"TP-D-99 Ana's lines show."),("Scroll down through TP-D-99 Ana's lines.",["TP-D-99 Ana's row stays under the column headers on the dark background, with a blue chevron and the name in bold white, and no figures.",'No line shows through it.'])],
 'SV-13763, S6-R3, S10-R4',['S6-R3','S10-R4'],NC+'The pinned row was checked in light mode only.',pictures=['NEW:d_expand.png'])
new('S2-19',fol('S2-13'),'A credited part is taken off the Totals row',three('TP-S2-19',['Ana','Ben'])+['Have work order 1 for "TP-S2-19 Customer" at this location with one approved line, "TP-S2-19 Line 1": Estimated time 1.00 hours, no labor and parts $100.00.','TP-S2-19 Ana clocked into "TP-S2-19 Line 1" for exactly 1.00 hour today'+CLK+'.',
 'Have work order 2 for "TP-S2-19 Customer" at this location with one approved line, "TP-S2-19 Line 2": Estimated time 1.00 hours, no labor, and one part credited back (quantity -1 at $17.61), so the work order\'s parts net -$17.61.','TP-S2-19 Ben clocked into "TP-S2-19 Line 2" for exactly 1.00 hour today'+CLK+'.','"TP-S2-19 Line 1" and "TP-S2-19 Line 2" are marked Complete today.'],
 OPEN+[('Click the Technician chip.','The Technician panel opens.'),('Click "Select all" to untick every technician.','No technician is selected.'),('Tick TP-S2-19 Ana.','TP-S2-19 Ana is selected.'),('Tick TP-S2-19 Ben.','Only TP-S2-19 Ana and TP-S2-19 Ben are selected.'),('Press Escape to close the panel.',["TP-S2-19 Ana's Parts Earned reads $100.00.","TP-S2-19 Ben's Parts Earned reads (-$17.61).",'Totals Parts Earned reads $82.39 ($100.00 less $17.61).'])],
 'SV-13755, SV-13757, S4-R18, S2-R10',['S4-R18','S2-R10'],NC+'The board says the credit comes off the totals; only the technician\'s own row was checked.',pictures=['NEW:e_negative.png'])
new('D-100',fol('D-08'),'Design: Clear selection works the same in all three filter panels',[R.replace(", at the test location"," and 'Work Orders → View mode → Full View', at two locations, TP-D-100 Location-A and TP-D-100 Location-B"),DESK],
 OPEN+[('Click the Technician chip.','The Technician panel opens.'),('Click "Clear selection".','What the link does will be written in once the PO answers.'),('Press Escape to close the panel.','The panel closes.'),
 ('Click the Labor Rate chip.','The Labor Rate panel opens.'),('Click "Clear selection".','The same as in the Technician panel.'),('Press Escape to close the panel.','The panel closes.'),
 ('Click the Location chip.','The Location panel opens.'),('Click "Clear selection".','The same as in the Technician panel.')],'SV-13758, S5-R8',['S5-R8'],NC+'On hold for new question 16.',held=True,automation='AUTOMATION: HOLD - waiting on the PO (question 16)',pictures=['NEW:fl_tech.png','NEW:fl_rate.png','NEW:fl_loc.png'])

new('D-101',fol('D-36'),'Design: Hours of 1,000 or more on the card show a comma',["Sign in as a technician whose staff record has Time Clock on, whose role has 'Work Orders → View mode → Full View', and who clocked more than 1,000 hours on work orders at this location last year.",'Use a desktop browser window about 1,700 px wide, in light mode.'],
 [('Click your name at the top right.','The profile menu opens.'),('Click My Timesheets.','My Timesheets opens.'),('Click the Date Range chip.','The Date Range panel opens.'),('Click "Last year".','WO Hours on the card has a comma and two decimals, for example 1,668.56.'),('Scroll to the bottom of the table.','WO Hours in the Totals row reads the same, comma included.')],
 'SV-14146, S11-R10',['S11-R10'],NC+'The design draws the comma, the PRD does not name it. On hold for new question 17.',held=True,automation='AUTOMATION: HOLD - waiting on the PO (question 17)',pictures=[p for p in D['D-36']['pictures']][:1])
new('S4-32',fol('S4-20'),'An invoice whose line was later deleted is shared among the older lines',[R,DESK,'Have a technician "TP-S4-32 Ana": active staff member at this location with Time Clock on.','Have a customer named "TP-S4-32 Customer".',
 'Have work order 1 for "TP-S4-32 Customer" at this location with two approved lines, each Estimated time 1.00 hours, no parts: "TP-S4-32 Line A" (labor $100.00) and "TP-S4-32 Line B" (labor $50.00). TP-S4-32 Ana clocked into each for exactly 1.00 hour, and both are marked Complete.',
 'Have an invoice made today for "TP-S4-32 Line A" only, at $100.00. After that, "TP-S4-32 Line A" was deleted, and a new approved line, "TP-S4-32 Line C" (Estimated time 1.00 hours, labor $70.00), was added, clocked by TP-S4-32 Ana for exactly 1.00 hour and marked Complete.'],
 OPEN+[('Click the Invoiced tab.','TP-S4-32 Ana reads Labor Invoiced $100.00, the same as Sales By Customer shows for this customer.'),('Click the chevron on the TP-S4-32 Ana row.','"TP-S4-32 Line B" reads Labor Invoiced $100.00, and "TP-S4-32 Line C" reads $0.00.')],
 'SV-13757, S4-E11, S4-E8, S4-R20',['S4-E11'],'New: PRD v29 added S4-E11. The app does not let a tester make this record on screen, so I propose the same handling as answer 14. On hold for new question 19.',held=True,automation='AUTOMATION: HOLD - waiting on the PO (question 19)')

# --- Pictures: old -> new ------------------------------------------------------------------------------------------------------
IMG='build/technician-production/sources/design-7XW1BTKe-2026-12-14b/img/'
def picmap():
    m={}; A=open(H+'/DESIGN-PART-A.md').read().split('## 6.')[1].split('## 7.')[0]; Bm=open(H+'/DESIGN-PART-B.md').read().split('## 4.')[1].split('## 5.')[0]
    for a,b in re.findall(r'\| ([0-9a-f]{8})….png \| (\S+\.png) \|',Bm): m[a]=b
    for row in A.splitlines():
        c=[x.strip() for x in row.strip('|').split('|')]
        if len(c)==4 and re.match(r'^[0-9a-f]{8}',c[2]):
            old=[x.strip() for x in c[2].split(',')]; nw=[x.strip() for x in re.sub(r'\(.*?\)|only','',c[3]).split(',')]
            if len(old)==len(nw):
                for o,n in zip(old,nw):
                    f=re.search(r'`(\S+\.png)`',n)
                    if f and c[0] not in('S3-01','S5-01'): assert m.get(o,f[1])==f[1],(c[0],o,m[o],f[1]); m[o]=f[1]
    return m
PM=picmap()
OV={'S3-01':['k_customer_width.png'],'S5-01':['k_customer_width.png'],'D-29':['g_empty.png'],'D-95':['g_empty.png','g_empty_filtered.png'],'S9-01':['g_empty_filtered.png'],'S6-13':['td_invoiced.png'],'S7-21':['c_loc_lines.png'],'S8-04':['x_pdf_invoiced_summary-1.png'],'S8-06':['c_loc.png'],'S8-13':['x_pdf_completed_expanded-1.png'],'S8-15':['x_csv_expanded.png'],'S10-07':[],'S5-04':['g_empty.png']}
NEWP={'S5-38':['g_no_locations.png'],'S5-39':['g_empty_filtered.png'],'S6-30':['c_loc_lines.png']}
KEEP=set(); GONE=set()
for d in B:
    k=d['key']; now=(U.get(k) or d)['pictures']; out=[]
    for p in now:
        o=p.split('/')[-1][:8]
        if o in PM: out.append(IMG+PM[o])
        else: out.append(p); KEEP.add((k,o))
    if k in OV: out=[IMG+x for x in OV[k]]
    if out!=d['pictures']:
        if k in U: U[k]['pictures']=out
        else: upd(k,'Picture only: the design was redrawn on 14 Dec; the words stay.',pictures=out); PICONLY.add(k)
for k,v in NEWP.items(): C[k]['pictures']=[IMG+x for x in v]
for c in C.values(): c['pictures']=[IMG+p[4:] if p.startswith('NEW:') else p for p in c['pictures']]

if __name__=='__main__':
    for x in list(U.values())+list(C.values()):
        for p in x['pictures']: assert os.path.exists(P+'/../../'+p),(x['key'],p)
        assert len(x['title'])<=80 and len(x['steps'])==len(x['expected']),x['key']
        if x['key'] in D and x['key'] not in PICONLY: assert any(x[f]!=D[x['key']][f] for f in('title','preconditions','steps','expected','automation')),x['key']
    json.dump({'update':list(U.values()),'create':list(C.values()),'picture_only':sorted(PICONLY),'why':WHY},open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1)
    print('words change',len(U)-len(PICONLY),'| picture only',len(PICONLY),'| new',len(C),'| held new',[k for k in C if C[k]['held']],'| old pictures kept',sorted({o for _,o in KEEP}))
    print('words:',sorted(set(U)-PICONLY)); print('new:',[(k,c['title']) for k,c in C.items()])
