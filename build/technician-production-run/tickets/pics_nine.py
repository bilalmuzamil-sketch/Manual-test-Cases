"""pics_nine.py — pictures of the Passed comments of the nine stories of 31 Dec 2026 (SV-13754, 13755, 13756, 13758 to 13763), out of the newest finished run of each test. Run with /usr/bin/python3 in this folder; a key as argument makes only that story."""
import glob, json, os, sys
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); R='/tmp/claude-0/tp/final/nine/out/'; T='Technician Production, '; ONLY=sys.argv[1:]
def st(i,s): return max((os.path.dirname(x) for x in glob.glob(R+f'*/*{i}*/result.json') if not json.load(open(x)).get('stopped')),key=os.path.getmtime)+f'/step-{s}.png'
def P(i,s,box,cap,*marks): return panel(st(i,s),box,cap,GREEN,[(*m,GREEN) for m in marks])
def go(k,n,title,f):
    if ONLY and k not in ONLY: return
    stack(f(),T+title,f'passed-1231/{k}-{n}.png')
go('13754',1,'where it stands and who can open it',lambda:[
 P('10006426',2,(0,180,1500,1130),'Third in Performance, with its own icon: a briefcase with a clock.',(40,505,460,68)),
 P('10006428',3,(480,130,2300,520),'The info icon says what the report shows.',(675,215,600,198)),
 P('10006204',3,(0,0,3400,420),'A user without the Reports permission: no Reports in the top menu, and the link of the report stays on Work Orders.',(470,18,880,88))])
go('13755',1,'the rows and the Totals',lambda:[
 P('10006427',2,(480,130,3400,960),'First opening: Completed tab, default filters, one row for each technician, Totals last.',(540,540,2830,362)),
 P('10006212',7,(480,430,3400,1010),'Unassigned first, then one row "Deleted technician", then the names.',(540,545,2830,165)),
 P('10006218',7,(480,430,3400,840),'Two technicians selected: Totals adds up exactly these two rows.',(540,735,2830,85))])
go('13756',1,'the two tabs',lambda:[
 P('10006226',3,(480,130,3400,700),'Invoiced is the active tab: blue and underlined, and the money columns read Invoiced.',(550,248,330,70),(2640,455,450,62)),
 P('10006230',5,(480,130,3400,960),'Completed yesterday, invoiced today: on Completed the line has the date of yesterday.'),
 P('10006230',9,(480,130,3400,960),'The same line on Invoiced: it has the date of today, the day of the invoice.',(540,645,2830,78))])
go('13758',1,'the filters',lambda:[
 P('10006431',3,(480,130,3400,1230),'Date: a calendar beside ten ready ranges.',(575,395,985,800)),
 P('10006433',3,(480,130,3400,1440),'Technician: search box, Select all with the number of ticked names, Clear selection.',(1755,395,450,1030))])
go('13758',2,'links',lambda:[
 P('10006298',23,(480,130,3400,800),'A shared link opened in a second browser: tab, dates and every filter are the same.'),
 P('10008087',5,(480,130,3400,800),'A link with a location this user may not open: the report says so and shows the user\'s own location.',(500,425,900,68))])
go('13759',1,'the lines under a technician',lambda:[
 P('10006439',4,(480,1290,3400,1760),'Opened technician: one row for each line, blue links, "Not clocked" tag; pointing at a cut name shows it in full.',(1290,1685,815,68)),
 P('10008088',4,(150,430,3400,1010),'A clock-in open for more than 24 hours: orange "Forgotten" tag that explains itself.',(180,915,1100,68),(640,832,180,68)),
 P('10006446',6,(480,1530,3400,1790),'Two locations: the line of the active location has a link, the line of the other location is plain text.',(530,1595,2850,185))])
go('13760',1,'the columns and the order',lambda:[
 P('10006443',3,(1500,130,3400,1560),'Column Selection: Jobs and Billed Labor Rate start off, the others on.',(2900,210,440,1320)),
 P('10006447',3,(480,430,3400,920),'Sorted by Subtotal, high to low: Unassigned stays first.',(3180,445,170,64)),
 P('10006447',4,(480,430,3400,920),'Second click: low to high, Unassigned still first.',(3180,445,170,64)),
 P('10006445',3,(480,430,3400,1000),'Scrolled sideways: Subtotal stays in view at the right edge.',(3150,445,205,550))])
go('13761',1,'the downloads',lambda:[
 P('10006449',3,(1500,130,3400,800),'Four downloads under the three dots.',(2725,210,475,395)),
 P('10006453',6,(480,1700,3400,2000),'A PDF of more than 1,000 rows is refused with a clear message.',(2385,1820,820,168))])
go('13762',1,'when there is nothing or too much to show',lambda:[
 P('10006457',5,(480,130,3400,1080),'Nothing matches: a plain message and "Clear all filters".',(1650,680,590,370)),
 P('10008815',11,(480,130,3400,720),'More than 4,000 work orders: the report says so and offers Retry.',(540,512,1310,78)),
 P('10008817',16,(480,130,3400,900),'A shorter date range: the message is gone and the report loads.')])
go('13763',1,'dark mode',lambda:[
 P('10006460',5,(480,130,3400,1500),'Dark mode: page, chips, table and the open panel are dark and easy to read.'),
 P('10008060',4,(480,430,3400,900),'Dark mode: the name of the opened technician stays readable while the lines scroll under it.')])
