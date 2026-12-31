# pic.py — picture for the prepared ticket "one job without a customer stops the whole Completed tab" (31 Dec 2026). Run with /usr/bin/python3
import os; os.chdir('/home/user/Manual-test-Cases/build/technician-production-run/tickets')
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); D='job-without-customer/'
stack([panel(D+'raw-1-before.png',(480,130,3400,1000),'1. Before: the Completed tab loads.',GREEN,[]),
 panel(D+'raw-2-with-the-job.png',(480,130,3400,900),'2. With one finished job without a customer: the whole tab fails.',RED,[(540,445,940,72,RED)]),
 panel(D+'raw-5-after.png',(480,130,3400,1000),'3. The same tab after that job was deleted: it loads again.',GREEN,[])],'One job without a customer stops the Completed tab','job-without-customer/whole-tab.png')
