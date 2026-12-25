#!/usr/bin/env python3
"""Questions 21-25 for Chris Ward (FM - Sales by Technician): PRD v33 against technical plan v1. QA lead's yes 25 Dec 2026."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); PRD='PRD "Technician Production Report" (Confluence, v33)'; PL='; technical implementation plan (Confluence 1102970919, v1) '
S=' No test waits: our tests follow the PRD and will be changed if you answer otherwise.'
OT=("d","Something else (please say).",False,"")
Q=[dict(n=21,story="Story 11 (My Timesheets)",title="Do old forgotten clock-outs still count on My Timesheets?",
 stem="The PRD leaves out every clock-in that was clocked out after 24 hours or more. The technical plan follows the saved \"Forgotten\" mark, so an entry closed before ShopView began saving that mark still counts. Example: a technician looks at an old month with a 30-hour clock-in from before the mark existed; WO Hours includes the 30.00 hours. Is that all right?",
 options=[("a","Yes, for those old entries only. The PRD gets one line that says so.",True,"My Timesheets then matches Timesheet Activities, which reads the same saved mark, and only old months are affected."),("b","No, leave them out as well, whether or not the mark was saved.",False,""),OT],
 context="PRD S11-E1: \"A clock-in still open after 24 hours, or clocked out after 24 hours or more, is listed in the table but not counted in WO Hours or the Totals row, as on Timesheet Activities.\" Plan, D23: \"My Timesheets follows the stored flag, as Timesheet Activities does, leaves the hours out and tags the row.\" Its reason column adds: \"Length also covers entries closed before the stored flag existed.\" Length is how the report decides, not My Timesheets."+S,
 where=PRD+" S11-E1"+PL+"D23 and Known limits"),
dict(n=22,story="Story 6 (Forgotten tag) and Story 4",title="Does a clock-in of 24 hours or more keep the \"Forgotten\" tag after a manager corrected it?",
 stem="On Timesheet Activities, correcting the times of a forgotten clock-out removes its \"Forgotten\" tag. In the technical plan, the Technician Production report goes by length alone, so it still shows the tag when the corrected times are 24 hours or more apart. Example: a manager corrects an entry to 26 hours; Timesheet Activities shows no tag, the report does. Is that intended?",
 options=[("a","No: once a manager has corrected the times, the report shows no \"Forgotten\" tag either.",True,"the tag's tooltip says \"Edit the timesheet to fix it.\", so the tag should go once that is done."),("b","Yes: every clock-in of 24 hours or more keeps the tag on the report.",False,""),OT],
 context="PRD S4-E2: \"A clock-in flagged as a forgotten clock-out counts in full, from clock-in to the recorded clock-out.\" PRD S6-R14a: \"A line where the technician clocked out 24 hours or more after clocking in shows the \"Forgotten\" tag in its Technician cell, styled as on Timesheet Activities.\" Plan, D23: \"The report decides \"Forgotten\" by length: a clock-in closed 24 hours or more after it started.\""+S,
 where=PRD+" S4-E2, S6-R14a"+PL+"D23"),
dict(n=23,story="Story 4 (clocked time)",title="Can the report ignore a clock record with a missing or foreign location?",
 stem="The PRD counts every clock record on a line, whatever location it was made at. The technical plan ignores a clock record whose location is missing or belongs to another organization. Such records are faults in the data and cannot be made on screen. May the report leave them out?",
 options=[("a","Yes, leave them out, and the PRD names this as an exception.",True,"it only touches faulty records, and nobody can make one on screen."),("b","No, count them like any other clock record.",False,""),OT],
 context="PRD S4-R8: \"Every clock record on it counts for the technician who clocked it, whatever location they clocked in at.\" PRD S4-E7: \"Work whose clock record or assignment names a staff member of another organization goes to Unassigned\". Plan, Known limits: \"A clock record whose location is missing or belongs to another organization is ignored.\""+S,
 where=PRD+" S4-R8, S4-E7"+PL+"Known limits"),
dict(n=24,story="Story 9 (current data)",title="May a reopened report show figures up to 30 seconds old?",
 stem="The PRD says the report always shows current data. In the technical plan, a report opened again within 30 seconds can show the figures it had the first time. Example: someone marks a line Complete, goes back to the report within 30 seconds, and the line is not there yet. Is that all right?",
 options=[("a","Yes, up to 30 seconds is fine, and the PRD says so.",True,"the figures correct themselves within half a minute, and the report opens faster."),("b","No, opening the report must always load fresh figures.",False,""),OT],
 context="PRD S9-E1: \"The report always shows current data: a line reopened and completed again moves to its new completion date.\" Plan, D1: \"The app keeps a response for 30 seconds\". Plan, Known limits: \"A screen opened again within 30 seconds can show the previous response.\""+S,
 where=PRD+" S9-E1"+PL+"D1 and Known limits"),
dict(n=25,story="Story 6 and Story 8 (work order and invoice numbers)",title="May an old number show without its location prefix?",
 stem="The PRD shows work order and invoice numbers with their location prefix, for example \"S2-12305\". In the technical plan, a work order or invoice that was saved without a prefixed number shows the number alone, for example \"12305\". Is that all right?",
 options=[("a","Yes, for those records only, and the PRD says so.",True,"it shows the number that was saved with the record."),("b","No, the report must add the prefix.",False,""),OT],
 context="PRD S6-R9: \"On Invoiced, Invoice shows the invoice number with its location prefix, e.g. \"S2-12305\".\" PRD S8-R4: \"Expanded's number column is \"Work Order\" with the location-prefixed work order number on Completed, and \"Invoice\" with the location-prefixed invoice number on Invoiced.\" Plan, Known limits: \"A document without a stored prefixed number shows its bare number.\""+S,
 where=PRD+" S6-R9, S8-R4"+PL+"Known limits")]
T=lambda s:' '.join(s.replace('**','').split())
prd=T(open(H+'/../sources/CONFLUENCE-1042710552-v33-read-2026-12-25.md').read()); plan=T(open(H+'/../sources/TECH-PLAN-1102970919-read-2026-12-25.md').read())
import re
for q in Q:
    for m in re.finditer(r'(PRD|Plan)[^:"]*: "(.*?)"(?= PRD| Plan| \(The| No test|\.)',q['context']):
        if m[2] not in (prd if m[1]=='PRD' else plan): print('QUOTE NOT WORD FOR WORD',q['n'],m[2][:120])
    json.dump({"area":"Technician Production (Sales By Technician)","story":q["story"],"title":q["title"],"stem":q["stem"],"options":[{"k":k,"t":t,"rec":r,"why":w} for k,t,r,w in q["options"]],
      "context":q["context"],"where":q["where"],"waiting":0,"n":q["n"],"pictures":[],"held_cases":[],"held_keys":[]},open(f"{H}/seed/q{q['n']}.json","w"),ensure_ascii=False,indent=1)
print(len(Q))
