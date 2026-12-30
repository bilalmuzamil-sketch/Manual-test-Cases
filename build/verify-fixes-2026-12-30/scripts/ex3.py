import sys; sys.path.insert(0,'/tmp/coach/n'); sys.path.insert(0,'/tmp/coach/v'); from draw import *
def stack(L,o):
    I=[Image.open(x) for x in L]; z=Image.new('RGB',(max(i.width for i in I),sum(i.height for i in I)+26*(len(I)-1)),'white'); y=0
    for i in I: z.paste(i,(0,y)); y+=i.height+26
    z.save(o); print(o,z.size)
b=Image.open('t15_2-case2-new-lead-dropped.png').crop((24,745,1177,1318))
caption_band(header(frame(b),'BEFORE: the new lead is gone, "Deleted user" stays','Case 2, picture from this ticket (v26.52.3-bf6f0e9, 28 Dec 2026)',RED),[('After a title-only save, only the deleted technician was left on the line.',False,K)]).save('f1.png')
shot('e15B',(1012,498,2188,1052),'AFTER, case 2: the new lead keeps the line','S13755-21595, title changed and saved (v26.52.5-6d91f64, 30 Dec 2026)',[],[('tech',1,{'ink':False})],['1. Only the new lead is on the line. "Deleted user" is gone.'],'f2.png','rvf2',GREEN)
shot('e15A',(1012,524,2188,1024),'AFTER, case 1: nobody is left on the line','S13755-21594, title changed and saved (v26.52.5-6d91f64, 30 Dec 2026)',[],[('label',2)],['2. No technician is listed. "Deleted user" is gone.'],'f3.png','rvf3',GREEN)
stack(['f1.png','f2.png','f3.png'],'sv15130-edit-line.png')
