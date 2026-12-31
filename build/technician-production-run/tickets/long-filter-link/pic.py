"""pic.py — picture of the defect "reload or link shows an error page" (31 Dec 2026). Run with /usr/bin/python3."""
import os; os.chdir('/home/user/Manual-test-Cases/build/technician-production-run/tickets')
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); D='long-filter-link/'
stack([panel(D+'raw-1.png',(480,130,3400,900),'1. One labor rate of 336 is ticked, 335 are left out: the report loads.',GREEN,[(2270,325,475,76,GREEN)]),
 panel(D+'raw-2.png',(0,0,2920,212),'2. The same page after F5, or its link in a new tab: an error page instead of ShopView.',RED,[(30,88,1330,122,RED)])],'A long Labor Rate list, one ticked',D+'error-page.png')
