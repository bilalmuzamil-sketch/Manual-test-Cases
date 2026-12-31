"""pics.py — pictures of the Passed comment of SV-15355 (long Ship To list), 31 Dec 2026: Staging without the fix beside the test site with it. Run with /usr/bin/python3."""
import os; os.chdir('/home/user/Manual-test-Cases/build/technician-production-run/tickets')
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); W='/tmp/claude-0/shipto/sv15355/'; O='/home/user/Manual-test-Cases/build/ship-to/tickets/SV-15355/'
join([panel(W+'before.png',(0,0,1000,2000),'Before (Staging): the list ends below the window.',RED,[(75,1462,650,530,RED)]),
 panel(W+'q1/8last-wo-1000-1.png',(0,0,1000,2000),'Now, first opening: the whole list is seen.',GREEN,[(75,460,650,910,GREEN)]),
 panel(W+'q2/8last-ps-1000-1.png',(0,0,1000,2000),'Now, on a part sale: the whole list is seen.',GREEN,[(75,1095,650,900,GREEN)])],'Ship To list, eight addresses, the last one chosen, window 1000 high',O+'1-before-now.png')
join([panel(W+'q1/8last-wo-700-1.png',(0,0,1000,1400),'Small window (700), first opening: inside the window.',GREEN,[(75,4,650,704,GREEN)]),
 panel(W+'q1/8last-wo-700-2.png',(0,0,1000,1400),'Second opening: the chosen address is in view.',GREEN,[(75,4,650,704,GREEN)])],'Ship To list in a small window',O+'2-small-window.png')
