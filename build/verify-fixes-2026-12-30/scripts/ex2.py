import sys; sys.path.insert(0,'/tmp/coach/n'); sys.path.insert(0,'/tmp/coach/v'); from draw import *
b=Image.open('b48.png').crop((553,238,1337,689)); b=b.resize((b.width*3//2,b.height*3//2),Image.LANCZOS)
o=caption_band(header(frame(b),'BEFORE: "Part name: 98"','Picture from this ticket (Staging, 28 Sep 2026): searched 98',RED),[('The label says "Part name" and only "98" is shown (circled by the reporter).',False,K)]); o.save('e2a.png')
shot('s48',(822,440,2058,848),'AFTER: "Part description: SP-NEW-9898"','Staging (v26.52.5-16c3ca9), 30 Dec 2026: searched 9898, same work order S2-33368',[],[('desc',1)],['1. The label is right, the whole description is shown,','and only the matching part is highlighted.'],'e2b.png','rv2',GREEN)
a,c=Image.open('e2a.png'),Image.open('e2b.png'); z=Image.new('RGB',(max(a.width,c.width),a.height+c.height+30),'white'); z.paste(a,(0,0)); z.paste(c,(0,a.height+30)); z.save('sv10548-before-after.png'); print(z.size)
