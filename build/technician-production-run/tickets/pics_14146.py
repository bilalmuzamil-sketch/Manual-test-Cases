"""pics_14146.py — pictures of the Passed comment of SV-14146 (My Timesheets summary), 31 Dec 2026. Run with /usr/bin/python3 in this folder."""
import glob, json, os
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); R='/tmp/claude-0/tp/final/s4s11/out/'; t='My Timesheets: '
one=lambda p: max(glob.glob(R+p),key=os.path.getmtime)
a=one('cS91-*/*10006400*/step-2.png'); b=one('cS91-*/*10006400*/step-7.png'); c=one('re-late2-*/*10008627*/step-4.png'); d=one('re-late2-*/*10008627*/step-10.png'); e=one('sw-407-*/sw-10008407/step-2.png')
stack([panel(a,(0,230,3400,700),'The card above the table: Clocked, Completed and Invoiced Hours.',GREEN,[(50,236,3300,272,GREEN)]),
 panel(b,(480,130,3400,640),'Technician Production shows the same Completed hours for this technician: 2.00 estimated.',GREEN,[(1790,458,215,84,GREEN)])],t+'the summary card','passed-1231/14146-1.png')
stack([panel(c,(0,230,3400,1360),'My Timesheets: forgotten clock-ins are struck through, "Not counted". Totals: 3.25, 2.25 and 1.00.',GREEN,[(1340,843,880,198,GREEN),(1545,1150,570,76,GREEN)]),
 panel(d,(480,130,3400,960),'Timesheet Activities, same technician and month: the same totals (1 is 1.00).',GREEN,[(1850,865,480,90,GREEN)]),
 panel(e,(0,110,3400,560),'A new shop has no card until ShopView turns it on.',GREEN,[])],t+'totals and forgotten clock-ins','passed-1231/14146-2.png')
