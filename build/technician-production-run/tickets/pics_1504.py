"""pics_1504.py — pictures of the Passed comments of SV-15404 (ticked technician stays) and SV-15405 (message over one year), 31 Dec 2026. Run with /usr/bin/python3."""
import os; os.chdir('/home/user/Manual-test-Cases/build/technician-production-run/tickets')
import glob
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); R='/tmp/claude-0/tp/final/r1231b/out/'; A=glob.glob(R+'re-10006385c-*/*')[0]+'/'; Y=glob.glob(R+'re-10006387-*/*')[0]+'/'; O='passed-1231/'
join([panel('selection-forgotten/raw-3.png',(480,130,3400,1420),'Before the fix, back to "Today": nobody is ticked and the table is empty.',RED,[(1765,325,460,76,RED),(1692,415,735,990,RED)]),
 panel(A+'step-15.png',(480,130,3400,1420),'Now, back to "Today": the technician is ticked again and the row is there.',GREEN,[(1698,325,485,76,GREEN),(1700,408,412,665,GREEN),(560,545,1100,170,GREEN)])],'One technician ticked, "Yesterday" (only others worked), then "Today"',O+'15404-1.png')
join([panel('/tmp/claude-0/tp/final/nine/out/rp1-022634/100-final-run-10006387-A-d-0934f-r-sent-in-a-link-is-refused/step-10.png',(480,130,3400,900),'Before the fix: only "Something went wrong", without the reason.',RED,[(530,520,970,72,RED)]),
 panel(Y+'step-10.png',(480,130,3400,900),'Now: "Date range cannot be over one year." stands above the table.',GREEN,[(535,440,470,76,GREEN)])],'A link with a period of 367 days',O+'15405-1.png')
