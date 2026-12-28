import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
d=json.load(open('lk-phone.json')); l=d['lines'][0]; y=int(d['msg'][1]); i=Image.open('lk-phone.png').convert('RGB').crop((0,y-70,780,int(d['msg'][3])+20)); w=Image.new('RGB',(960,i.size[1]),'white'); w.paste(i,(0,0)); D=ImageDraw.Draw(w); D.line([(783,0),(783,i.size[1])],fill='#667085',width=3)
m=int((l[1]+l[3])/2)-(y-70); D.line([(900,m),(806,m)],fill=RED,width=6); D.polygon([(794,m),(818,m-13),(818,m+13)],fill=RED)
e=vstack([title_band(w,'S2-73041 on a phone (390 wide)')])
e=caption_band(e,[('Red arrow: the link runs out of the bubble and off the screen.',True,None),('Grey line: the edge of the screen.',False,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)]); e.save('long-link.png'); print(e.size)
