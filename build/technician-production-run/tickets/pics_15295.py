"""pics_15295.py — pictures of the Passed comment of SV-15295 (new lead technician stays on a line edited right away), 31 Dec 2026: Staging without the fix beside the ticket's site. Run with /usr/bin/python3."""
import os; os.chdir('/home/user/Manual-test-Cases/build/technician-production-run/tickets')
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); T='/tmp/claude-0/tp/l95-'; B=(40,150,2360,1620); O='passed-1231/'
join([panel(T+'staging/0-m1000-after.png',B,'Before (Staging): the line has lost the new lead technician.',RED,[(62,462,360,90,GREEN),(1132,890,1150,150,RED)]),
 panel(T+'slow/0-m1000-after.png',B,'Now: the new lead technician is still on the line.',GREEN,[(62,462,360,90,GREEN),(1132,950,400,118,GREEN)])],'The line after "Save & Close" and a reload',O+'15295-1.png')
join([panel(T+'edits/0-m1000-after.png',B,'A second technician added before saving: both stay.',GREEN,[(1132,950,620,118,GREEN)]),
 panel(T+'edits/1-m1000-after.png',B,'The new lead taken off the line before saving: the line stays without a technician.',GREEN,[(1132,950,1150,170,GREEN)])],'Own changes in Edit Line are kept',O+'15295-2.png')
join([panel(T+'quicknormal/0-fast-after.png',B,'Normal connection, saved 1.5 seconds after the pick: the new lead is on the line.',GREEN,[(1132,950,400,118,GREEN)]),
 panel(T+'quick/0-fast-after.png',B,'Only a note: slow connection, saved 1.5 seconds after the pick. Nobody is on the line.',INK,[(1132,950,1150,170,INK)])],'Saved before Edit Line shows the new lead',O+'15295-3.png')
