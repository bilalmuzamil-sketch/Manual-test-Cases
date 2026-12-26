#!/usr/bin/env python3
"""Questions 27-30 for Chris Ward (FM - Sales by Technician): PRD v37 against the new version he announced on 26 Dec 2026. QA lead's yes 26 Dec 2026."""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__)); PRD='PRD "Technician Production Report" (Confluence, v37) '; V='version v26.52.3-c7d8395 on the QA site'
N=' No test waits: a test is added with your answer.'; OT=("d","Something else (please say).",False,"")
Q=[dict(n=27,story="Rollout and Story 1",title="Will every shop have the report on release day, now that it has an on/off switch?",held=['10006205'],keys=['S1-09'],
 stem="The PRD gives the report to every shop on release, with no feature flag. The new version has an on/off switch, on only for the QA shop. Example: we make a new shop on the QA site and open the Reports menu; Technician Production is not there, because a new shop starts with the switch off. Will every shop have the report on release day?",
 options=[("a","Yes. The switch is only for the rollout: every shop, new ones too, has the report from release day, and the PRD says so in one line.",True,"what the PRD promises to shops then stays as written."),("b","No. Shops are switched on one by one, and the PRD says who does it and when.",False,""),OT],
 context='PRD section 2: "Available on release to every shop, for every user with \'Page Access → Reports\', with no feature flag." Your message of 26 Dec 2026 says the feature now has an on/off switch. One test waits for your answer: "Every shop has the report with no setting to turn on".',
 where=PRD+'section 2 (Rollout), S1-R1; '+V),
dict(n=28,story="Story 6 (technician lines) and Story 9 (states)",title="When should \"Too many lines to show\" appear, and will the new messages be in the PRD?",held=[],keys=[],
 stem="Your message says Expand all can show \"Too many lines to show. Narrow the date range or filters.\" In the new version, Expand all with more than 10,000 lines still opens every technician and loads their lines one technician at a time, without that message. It appears only for one technician with more than 50,000 lines. The PRD has neither this text, nor \"Too many reports are running at once\", nor the message with the Retry button. Is this how it should work?",
 options=[("a","Yes, keep it as the new version does it, and the PRD gets the three messages and when each one shows.",True,"Expand all then still works on a long date range, and testers have the exact texts to check."),("b","No, Expand all itself must show \"Too many lines to show\" above a number of lines you name.",False,""),OT],
 context='The two limits (10,000 lines for all technicians together, 50,000 for one technician) were read in the code of the new version.'+N,
 where=PRD+'Story 6 and Story 9; '+V),
dict(n=29,story="Story 6 (Expand all)",title="How fast must Expand all be, now that lines load after the click?",held=['10006320'],keys=['S6-17'],
 stem="The PRD asks for one second when all technicians are expanded for a year at one location. Until now the lines were already on the page; in the new version they load after the click. Example: Date is \"Last year\" at a location with about 8,600 lines and someone clicks Expand all. How fast must the lines be there?",
 options=[("a","Every technician opens within 1 second, and all their lines show within 5 seconds.",True,"5 seconds is what the PRD already allows for loading the report itself (S2-R13)."),("b","All lines must show within 1 second, as the PRD says now.",False,""),OT],
 context='PRD S6-R18: "Expand all on a year at one location (about 8,600 rows) shows the table within 1 second." PRD S2-R13: "A year at one location (about 8,600 lines, section 6) loads within 5 seconds." One test waits for your answer: the one that times Expand all on a year.',
 where=PRD+'S6-R18, S2-R13; '+V),
dict(n=30,story="Story 4 (deleted technicians)",title="A technician is deleted while a line is still open. Who gets the line when it is finished?",held=[],keys=[],
 stem="Your message covers lines that were already finished. Example: a 2.00-hour line is assigned to Ana and Dan. Dan is deleted while the line is still open. Later the line is marked Complete, and nobody clocked it. The new version takes Dan off open lines, so Ana gets all 2.00 hours; if Dan had been the only one on it, the line goes to Unassigned. Which do you want?",
 options=[("a","The technicians still on the line get all of it. If the deleted technician was the only one, it goes to \"Deleted technician\".",True,"the deleted technician did not finish that work, and a line that had only them stays out of Unassigned, as S4-E5 says."),("b","As the new version does it: the technicians still on the line get all of it; if nobody is left, it goes to Unassigned.",False,""),("c","The deleted technician's share always goes to \"Deleted technician\", also when the line was still open.",False,""),OT],
 context='PRD S4-E5: "A line nobody clocked that is assigned to a deleted technician goes to "Deleted technician", not Unassigned." PRD S4-E6: "In an even split, each deleted technician counts as one technician, and their shares then add up on the "Deleted technician" row." Neither says whether the line was finished before the technician was deleted.'+N,
 where=PRD+'S4-E5, S4-E6; '+V)]
T=lambda s:' '.join(s.replace('**','').split()); prd=T(open(H+'/../sources/CONFLUENCE-1042710552-v37-read-2026-12-25.md').read()); bad=0
for q in Q:
    for m in re.finditer(r'PRD [^:"]*: "(.*?\.)"(?= |$)',q['context']):
        ok=m[1] in prd; bad+=not ok; print(q['n'],'quote ok' if ok else 'QUOTE NOT WORD FOR WORD '+m[1])
    json.dump({"area":"Technician Production (Sales By Technician)","story":q["story"],"title":q["title"],"stem":q["stem"],"options":[{"k":k,"t":t,"rec":r,"why":w} for k,t,r,w in q["options"]],
      "context":q["context"],"where":q["where"],"waiting":len(q['held']),"n":q["n"],"pictures":[],"held_cases":q['held'],"held_keys":q['keys']},open(f"{H}/seed/q{q['n']}.json","w"),ensure_ascii=False,indent=1)
print(len(Q),'bad',bad)
