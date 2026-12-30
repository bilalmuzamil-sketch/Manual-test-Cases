"""make_limit.py — writes failed/<id>.json for the 14 tests of the 4,000 work order limit (30 Dec 2026) from onhold/result-limit.json; then post_failed90.py posts them."""
import json, glob, os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); R=json.load(open(H+'/../onhold/result-limit.json'))
T={'msg':('SV-15337','S9, error handling: "If the report is refused under S9-N4, that message shows above the table with the "Retry" button."'),
'down':('SV-15338','Story 8, error handling: "If the export covers more than 4,000 work orders (S9-N4), an error toast shows "This report covers more than 4,000 work orders. Pick a shorter date range or fewer locations." … This message wins over "Empty export" (S8-N1)"'),
'clock':('SV-15339','S9-N4: "The count is every work order with a counted line on the open tab for the chosen dates and locations, before the Lines, Technician and Labor Rate filters."'),
'empty':('SV-15340','S9-N4: "When every technician or every labor rate is deselected, the empty state shows instead (S5-N5)."')}
Y='open Technician Production, tab Completed, tick South Dallas Service Center and Fort Worth Fleet Center, and pick May 9, 2025 to May 9, 2026.'
NOW='The message is inside the empty table, under the column headings, and there is no "Retry" button. It should stand above the table with "Retry".'
RED='The same text also comes as a red message at the bottom right for about 5 seconds.'
D={ # id: (causes, bold failing bullets [(steps, text, picture step)], extra bullet)
'10008815':(['msg'],[('11',NOW,11),('12','"Retry" cannot be clicked, because it is not there.',None)],None,Y),
'10008816':(['msg'],[('20',NOW,20)],None,'open Technician Production, tab Completed, tick both locations, and pick June 25, 2025 to June 20, 2026 as the test says.'),
'10008817':(['msg'],[('11',NOW,11)],None,Y),'10008818':(['msg'],[('11',NOW,11)],None,Y),
'10008819':(['msg'],[('20',NOW,20)],None,Y+' Only one technician is ticked.'),
'10008820':(['clock'],[('23','the report of the whole year loads, with rows and Totals. The message about more than 4,000 work orders does not show.',23)],'With one labor rate and "All lines" the report is refused, which is right. So "Clocked lines only" is the cause.',Y+' Then choose one labor rate and Lines "Clocked lines only".'),
'10008821':(['empty'],[('19','the message about more than 4,000 work orders shows in place of "No record matches these filters". The Technician filter changes to "All technicians".',19)],'With January to March 2026 the same click shows "No record matches these filters", which is right.',Y+' No technician is ticked.'),
'10008822':(['empty'],[('19','the message about more than 4,000 work orders shows in place of "No record matches these filters".',19)],'With January to March 2026 the same click shows "No record matches these filters", which is right.',Y+' No labor rate is ticked.'),
'10008823':(['msg'],[('11',NOW,11)],None,Y),
'10008824':(['msg'],[('13','the red message about more than 4,000 work orders still shows at the bottom right, over the report of this month.','late')],'It goes away by itself after about 5 seconds. The PRD asks for the message above the table only, so this red message should not be there.','open Technician Production, tick both locations, pick May 9, 2025 to May 9, 2026, and pick this month at once, before the first answer comes.'),
'10008825':(['msg'],[('11 and 13',NOW+' It is the same in the new browser tab.',11)],None,Y+' Then open the link of the page in a new browser tab.'),
'10008826':(['down','msg'],[('11',NOW,11),('13, 15, 17 and 19','each of the four downloads says "Empty export" instead of the message about more than 4,000 work orders.',13)],None,Y+' Then click each of the four downloads.'),
'10008827':(['down','msg'],[('12',NOW,12),('14','the download says "Empty export" instead of the message about more than 4,000 work orders.',14)],None,'open Technician Production, tick the locations and pick the dates as the test says, then click the download.'),
'10008828':(['clock','down'],[('23','no message shows. The table says "No record matches these filters", because "Clocked lines only" is taken off before the work orders are counted. The Technician filter reads "No technicians", because Unassigned has no clocked lines.',23),('25','the download says "Empty export" instead of the message about more than 4,000 work orders.',25)],None,Y+' Then choose the filters of the test and Lines "Clocked lines only", and click the download.')}
for c,(ca,bad,ex,setup) in D.items():
    F=R[c]['folder']; pics=[]; bl=[]
    for st,t,n in bad:
        num=''
        if n:
            f=F+(f'/step-{n}.png' if n!='late' else '/late-message.png')
            if not os.path.exists(f): f=sorted(glob.glob(f'/tmp/claude-0/tp/final/final1/out/*/*{c}*/'+f.split('/')[-1]))[-1]
            im=Image.open(f).convert('RGB'); red=lambda p:p[0]>150 and p[1]<110 and p[2]<120; org=lambda p:p[0]>200 and 90<p[1]<150 and p[2]<60
            m=[]; 
            if 'Empty export' in t and org(im.getpixel((2600,1900))): m=['2390,1862,820,122:bad:The message about more than 4,000 work orders should show here']
            elif 'loads, with rows' in t: m=['1620,325,460,76:bad:Clocked lines only is chosen, the report still has to be refused']
            elif 'No record' in t and c=='10008828': m=['1540,720,820,360:bad:The message about more than 4,000 work orders should show here']
            else:
                if n!='late': m=[f'1590,{675 if c=="10008827" else 745},720,310:bad:'+('No record matches these filters should show here' if 'empty' in ca else 'This belongs above the table, with Retry')]
                if red(im.getpixel((2420,1960))) or n=='late': m.append('2390,1788,820,206:bad:'+('This red message belongs to the dates picked before' if n=='late' else 'The same text a second time'))
            pics.append({'src':f,'title':f'Step {n if n!="late" else 13} · What the screen shows','marks':m}); num=f' (Screenshot {len(pics)})'
        bl.append(f'- **Step{"s" if " " in st else ""} {st}: {t}**{num}')
    S=', '.join(x[0] for x in bad).replace(' and',',') ; L=S.replace(',','').split(); S=L[0] if len(L)==1 else ', '.join(L[:-1])+' and '+L[-1]
    ks=[T[x][0] for x in ca]; urls=' and '.join('https://shopview.atlassian.net/browse/'+k for k in ks)
    lines=[f"**Failed at step{'s' if len(L)>1 else ''} {S}** - Technician Production test site (sv13755.qa.shopview.com), build v26.52.5-6d91f64, 30 Dec 2026.",'**Fails against:** Technician Production Report PRD, version 47, '+' and '.join(T[x][1] for x in ca),'- What to do: '+setup]+bl+([f'- {RED}'] if 'msg' in ca and c!='10008824' else [])+([f'- {ex}'] if ex else [])+['- It was the same each time it was tried again.','- What to do next: nothing new to report. Run this test again when the ticket is fixed.','Follow the status here '+urls]
    json.dump({'case':c,'status':5,'defects':', '.join(ks),'lines':lines,'pics':pics},open(f'{H}/{c}.json','w'),indent=1,ensure_ascii=False)
