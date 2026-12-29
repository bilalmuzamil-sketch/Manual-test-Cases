import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
a=Shot('ev/c5.png',marks_json='ev/c5.json'); a.box('notes',n=1,color=(20,130,60)); a.render(); a.review('ex/rv/c5')
caption_band(header(frame(crop_snap(a,(0,0,3200,1700))),'WITH THE FIX, 611 TAXES: 2 seconds after Save, the window is closed','Staging, 29 December 2026, version v26.52.4-487fd3d. This save took 1.9 seconds. Before the fix: 51.6 seconds with 578 taxes.',(20,130,60)),[('1: the note typed in Edit Customer is saved.',False,(25,25,25))]).save('ex/SV-15078-3-611-taxes.png')
