"""pics_1504.py — pictures of the Passed comments of SV-15404 (ticked technician stays) and SV-15405 (message over one year), 31 Dec 2026. Run with /usr/bin/python3."""
import os; os.chdir('/home/user/Manual-test-Cases/build/technician-production-run/tickets')
import glob
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); R='/tmp/claude-0/tp/final/r1231b/out/'; A=glob.glob(R+'re-10006385c-*/*')[0]+'/'; Y=glob.glob(R+'re-10006387-*/*')[0]+'/'; O='passed-1231/'
join([panel('selection-forgotten/raw-3.png',(480,130,3400,1420),'Before the fix, back to "Today": nobody is ticked and the table is empty.',RED,[(1765,325,460,76,RED),(1692,415,735,990,RED)]),
 panel(A+'step-15.png',(480,130,3400,1420),'Now, back to "Today": the technician is ticked again and the row is there.',GREEN,[(1698,325,485,76,GREEN),(1700,408,412,665,GREEN),(560,545,1100,170,GREEN)])],'One technician ticked, "Yesterday" (only others worked), then "Today"',O+'15404-1.png')
join([panel('/tmp/claude-0/tp/final/nine/out/rp1-022634/100-final-run-10006387-A-d-0934f-r-sent-in-a-link-is-refused/step-10.png',(480,130,3400,900),'Before the fix: only "Something went wrong", without the reason.',RED,[(530,520,970,72,RED)]),
 panel(Y+'step-10.png',(480,130,3400,900),'Now: "Date range cannot be over one year." stands above the table.',GREEN,[(535,440,470,76,GREEN)])],'A link with a period of 367 days',O+'15405-1.png')
one=lambda p: max(glob.glob(R+p),key=os.path.getmtime); L='/tmp/claude-0/tp/left/'; T='/tmp/claude-0/tp/'
stack([panel(L+'two-7.png',(480,300,3400,900),'1. Two technicians are ticked.',GREEN,[]),panel(L+'two-9.png',(480,300,3400,900),'2. "Yesterday": only one of them worked.',GREEN,[]),
 panel(L+'two-12.png',(480,300,3400,1220),'3. Back to "Today": both are ticked again and both rows show.',GREEN,[])],'Two technicians ticked',O+'15404-2.png')
stack([panel(one('re-ar3-113432/*10006275*/step-8.png') if glob.glob(R+'re-ar3-113432/*10006275*/step-8.png') else one('re-ar3-113432/*10006275*/step-7.png'),(480,300,3400,1010),'A period of 366 days loads (no work in it here), without a message above the table.',GREEN,[]),
 panel(T+'err-server-error.png',(480,300,3400,800),'A server error: the general text with "Retry".',GREEN,[]),
 panel(T+'err-connection-lost.png',(480,300,3400,800),'A lost connection: the same text with "Retry".',GREEN,[]),
 panel(one('re-ar4-*/*10008815*/step-11.png'),(480,300,3400,800),'More than 4,000 work orders: its own message with "Retry".',GREEN,[])],'The other messages of the report',O+'15405-2.png')
