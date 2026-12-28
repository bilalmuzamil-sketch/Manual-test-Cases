"""Corrections from REVIEW-new.md and REVIEW-changed.md (28 Dec 2026), applied to the merged tests by key."""
def apply(A):
    def sub(k,f,old,new):
        d=A[k]; v=d[f]; n=0
        if f=='exp':
            n=sum(old in x for r in v for x in r); d[f]=[[x.replace(old,new) for x in r] for r in v]
        else: n=sum(old in x for x in v); d[f]=[x.replace(old,new) for x in v]
        if not n and f!='any':   # the reviewer's text can sit in another field
            for g in ('pre','steps','exp'):
                if g!=f and any(old in x for x in (sum(d[g],[]) if g=='exp' else d[g])): return sub(k,g,old,new)
        assert n,(k,f,old)
    def ins(k,after,rows):   # rows go in after step number "after"
        d=A[k]; d['steps'][after:after]=[a for a,_ in rows]; d['exp'][after:after]=[[b] if isinstance(b,str) else b for _,b in rows]
    sub('D-31','pre','TP-D-31 Dan clocked into it for exactly 1.00 hour yesterday (Reports → Timesheet Activities → New, with Start and End exactly that long apart), and it was marked Complete yesterday.','Only TP-D-31 Dan is assigned to it, nobody clocks into it, and it was marked Complete yesterday.')
    sub('D-31','exp','The Technician cell reads "Not clocked" on "TP-D-31 Line 2" and is blank on "TP-D-31 Line 4".','The Technician cell reads "Not clocked" on both lines.')
    assert A['S5-49']['steps'][20]=='Click "All lines".'; ins('S5-49',20,[('Click the Lines chip.','The Lines panel opens.')])
    d=A['D-104']; assert d['steps'][1]=='Click My Timesheets.' and len(d['steps'])==2; e=d['exp'][1]; d['exp'][1]=['My Timesheets opens.']; ins('D-104',2,[('Click the Date Range chip.','The Date Range panel opens.'),('Click "This month".',e)])
    sub('INV-11','pre','Estimated time 2.50 hours, labor $250.00','Estimated time 2.50 hours, Tech time 2.50 hours, labor $250.00')
    sub('INV-11','exp','reads Invoiced Tech Hrs 2.5, the same 2.50 hours.',"reads Invoiced Tech Hrs 2.5: the line's Tech time, set here to the same 2.50 hours as the estimate.")
    sub('S4-19','steps','Note its Labor and Parts totals for today.','Note its Labor and Parts totals for today, and the Labor and Parts of the "TP-S4-19 Customer" row.')
    sub('S4-19','exp','Work order 1 is in both: $250.00 labor ($300.00 less $50.00) and $125.00 parts ($100.00 plus $25.00).','The "TP-S4-19 Customer" row you noted reads Labor $250.00 ($300.00 less $50.00) and Parts $125.00 ($100.00 plus $25.00).')
    sub('INV-09','exp','Sales takes the $40.00 credit memo off, which leaves $375.00 for this work (415.00 - 40.00).','The credit memo has a row of its own that takes $40.00 off. The two rows together make $375.00 (415.00 - 40.00).')
    sub('S6-07','pre','A $20.00 labor discount is put on "TP-S6-7 Line 1".','A $20.00 labor discount is put on "TP-S6-7 Line 1" (the three-dot menu on the line\'s Labor row → Add Labor Fee / Discount, Flat Amount).')
    sub('S10-07','pre','Use a browser window about 900 px wide, in light mode.','Use a browser window about 700 px wide, in light mode. If all the chips still fit in one row, make it narrower.')
    sub('D-27','exp','The first line starts with "Date Range:"','The first line starts with "Date Range:" (a quote mark before it is fine)')
    assert len(A['S3-16']['steps'])==5; ins('S3-16',5,[('Click the three dots at the top right of the report.','The menu opens.'),('Click "Download Expanded View (CSV)".','A CSV downloads.'),('Open the downloaded file and search for "TP-S3-16 Customer".','It is found on one line only, "TP-S3-16 Line 1": the part sale is not credited to anyone.')])
    sub('S11-26','pre','Sign in as Admin Shopview, whose role has','Sign in as Admin Shopview, whose staff record has Time Clock on and whose role has')
    d=A['S5-32']; d['pre']=['All of the records below are dated Dec 26, 2026.' if x.startswith('All of them are dated Dec 26, 2026.') else x for x in d['pre']]; p=d['pre'].pop(d['pre'].index('All of the records below are dated Dec 26, 2026.')); d['pre'].insert([i for i,x in enumerate(d['pre']) if 'already on the test site' in x][0]+1,p)
    ins('S5-32',2,[('Click the Date chip.','The Date panel opens.'),('Click the choice that covers Dec 26, 2026 (This month in December 2026, Last month in January 2027, Last year later in 2027).','The report shows that period.')])
    for k,dt in [('INV-17','dates December 1, 2026 to December 26, 2026')]+[(f'INV-{n}','"As of" 11/30/2026') for n in range(23,29)]:
        sub(k,'pre',f'location Staging Heavy Duty - 9919, {dt}, every other filter as the report opens.',f'signed in at Staging Heavy Duty - 9919 with a user who can open every location, the Location chip on "All locations" as the report opens, {dt}, every other filter as the report opens. Leave the Location chip on "All locations".')
    R='open its row and look for a record changed after 28 Dec 2026'
    def anyf(k,old,new):
        n=0
        for f in('pre','steps','exp'):
            try: sub(k,f,old,new); n+=1
            except AssertionError: pass
        assert n,(k,old)
    anyf('INV-15',R,'look in Reports → Timesheet Activities and Reports → Sales, both set to November 1, 2026 to November 30, 2026, for a clock record or an invoice added or changed after 28 Dec 2026')
    anyf('INV-15','They show every row and the totals.','They show the Totals row, the only row of this report.'); anyf('INV-15','What the pictures show (every row and the totals)','What the pictures show (the Totals row)')
    anyf('INV-20',R,'find that part under Parts and look for a sale, a receipt or a change made after 28 Dec 2026')
    anyf('INV-21',R,'find that part under Parts and look for a change of its quantity or cost made after 28 Dec 2026')
    anyf('S5-61','Note its Labor total.','Note the Labor Invoiced figure in its Totals row.'); anyf('S5-61','equals the Labor total you noted for','equals the Labor Invoiced figure you noted for')
    ins('S5-59',9,[('Wait 30 seconds.','30 seconds have passed.')]); d=A['S5-59']; d['pre'][0],d['pre'][1]=d['pre'][1],d['pre'][0]
    sub('S7-35','pre','(for example S2-10000 and S3-9999).','(for example S2-10000 and S3-9999). The app gives the numbers, so use as Location-A the location whose prefix comes first and whose newest invoice number is already the higher of the two.')
    for k in('S2-17','S3-16','INV-11','INV-09','D-104','S5-32'):
        if 'kind' in A[k]: A[k]['kind']='content'
    A['S2-17']['steps']=[x.replace('Start the stopwatch and click "Last year" at the same moment.','Click "Last year" and time how long the report takes with a stopwatch.') for x in A['S2-17']['steps']]
