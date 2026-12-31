import os; os.chdir('/home/user/Manual-test-Cases/build/technician-production-run/tickets')
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); D='selection-forgotten/'
stack([panel(D+'raw-1.png',(480,130,3400,800),'1. Only one technician is ticked, who worked today.',GREEN,[(1765,325,510,76,GREEN)]),
 panel(D+'raw-2.png',(480,130,3400,1080),'2. "Yesterday": this technician did not work, others did. The chip now reads "No technicians".',RED,[(1765,325,460,76,RED)]),
 panel(D+'raw-3.png',(480,130,3400,1420),'3. Back to "Today": still nobody is ticked and the table is empty. The technician should be ticked again.',RED,[(1692,325,505,76,RED),(1692,415,735,990,RED)])],'A ticked technician is forgotten','selection-forgotten/forgotten.png')
