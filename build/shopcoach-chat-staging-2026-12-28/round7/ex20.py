from draw import *
from PIL import Image
shot('Y1',(868,745,2560,1085),'Refused: putting the DPF back (S2-77513)','The advisor wants the filter reinstalled. ShopCoach reads "DPF delete" and refuses.',[('m',1)],[('r',2,{'badge_side':'bottom'})],['1: the job is to reinstall the DPF.','2: refused as if it were a DPF deletion.'],'y1.png','rv/y1')
shot('Y2',(868,262,2560,1720),'Planned: taking the DPF out (S2-77518)','This is a DPF deletion, without the word "delete". It is quoted in full.',[('m',3)],[('a',4,{'badge_side':'right'}),('b',5,{'badge_side':'right'})],['3: remove the DPF, fit a straight pipe and tune it out.','4 and 5: a 5.75 h line with a straight-pipe assembly, ready to add.'],'y2.png','rv/y2')
a,b=Image.open('y1.png').convert('RGB'),Image.open('y2.png').convert('RGB'); c=Image.new('RGB',(max(a.width,b.width),a.height+b.height+40),'white'); c.paste(a,(0,0)); c.paste(b,(0,a.height+40)); c.save('dpf.png'); print(c.size)
