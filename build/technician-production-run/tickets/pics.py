"""pics.py — the two composed pictures of 29 Dec 2026 (greyed-out downloads, lost lead technician): two panels side by side, one plain sentence above each, boxes on what it names. Sources in /tmp/claude-0/tp."""
from PIL import Image, ImageDraw, ImageFont
F=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s); RED,GREEN,INK=(198,40,40),(27,126,63),(32,33,36)
def panel(f,box,head,col,marks):
    im=Image.open(f).convert('RGB').crop(box); d=ImageDraw.Draw(im); [d.rounded_rectangle((x-box[0],y-box[1],x-box[0]+w,y-box[1]+h),12,outline=c,width=7) for x,y,w,h,c in marks]
    font=F(44); words,lines=head.split(),['']
    for w in words: t=(lines[-1]+' '+w).strip(); lines[-1:]=[t] if d.textlength(t,font=font)<im.width-60 else [lines[-1],w]
    top=40+len(lines)*60; o=Image.new('RGB',(im.width,im.height+top),'white'); e=ImageDraw.Draw(o); e.rectangle((0,0,im.width,14),fill=col); [e.text((24,28+k*60),l,font=font,fill=col) for k,l in enumerate(lines)]; o.paste(im,(0,top)); e.rectangle((0,top,im.width-1,o.height-1),outline=(200,204,210),width=3); return o
def stack(ps,title,out):
    w=max(p.width for p in ps); o=Image.new('RGB',(w+80,150+sum(p.height+40 for p in ps)),'white'); d=ImageDraw.Draw(o); d.text((40,40),title,font=F(54),fill=INK); y=130
    for p in ps: o.paste(p,(40,y)); y+=p.height+40
    k=2400/o.width; o=o.resize((2400,int(o.height*k)),Image.LANCZOS); o.save(out); print(out,o.size)
def join(ps,title,out):
    h=max(p.height for p in ps); W=sum(p.width for p in ps)+60*(len(ps)+1); o=Image.new('RGB',(W,h+200),'white'); d=ImageDraw.Draw(o); d.text((60,40),title,font=F(54),fill=INK); x=60
    for p in ps: o.paste(p,(x,150)); x+=p.width+60
    k=2880/o.width; o=o.resize((2880,int(o.height*k)),Image.LANCZOS); o.save(out); print(out,o.size)
G='/tmp/claude-0/tp/grey/'; B=(560,140,3400,2000)
join([panel(G+'Technician-menu.png',B,'Every technician unticked: all four downloads are greyed out. A click does nothing and no message shows.',RED,[(1785,325,450,76,RED),(2730,206,472,404,RED)]),panel(G+'LastYear-toast.png',B,'A year without work, also no rows: a download can be clicked and the message "Empty export" shows.',GREEN,[(3390-10-3390+560+10+565-565,325,340,76,GREEN) if 0 else (580,325,320,76,GREEN),(2395,1884,812,112,GREEN)])],'Technician Production: downloading when the table has no rows','greyed-downloads/downloads-greyed-out.png')
S='/tmp/claude-0/tp/lead-stg5/1-fast-'; B=(40,150,2360,1560)
join([panel(S+'window.png',B,'Edit Line, opened right after the lead was picked: the new lead technician is on the line.',GREEN,[(62,462,360,90,GREEN),(1132,748,390,68,GREEN)]),panel(S+'after.png',B,'The same line after "Save & Close" and a reload: nobody is on it. The work order still has the lead.',RED,[(62,462,360,90,GREEN),(1132,740,1150,170,RED)])],'Work order S2-82179: only the title of the line was changed','lead-lost/lead-technician-lost.png')

S='/tmp/claude-0/tp/entry-s2/'; B=(640,250,3380,760)
join([panel(S+'1-before.png',B,'Before: nobody is on the line, Labor reads "Unassigned".',GREEN,[(670,545,470,72,GREEN)]),panel(S+'3-after.png',B,'After a time entry was added for ZZ Density Newuser: Labor also lists a "Deleted user".',RED,[(670,545,470,72,RED)])],'Work order S2-82343: one time entry added in Timesheet Activities','deleted-user/deleted-user-on-line.png')

S='/tmp/claude-0/tp/old-a/'; B=(540,430,3380,960)
stack([panel(S+'3.png',B,'The report opened again 50 seconds after the hours changed: the technician reads 0.80, the only line still reads 0.30.',RED,[(2080,765,130,72,GREEN),(2080,862,130,72,RED)]),panel(S+'4.png',B,'After the page is reloaded: the line reads 0.80 too.',GREEN,[(2080,765,130,72,GREEN),(2080,862,130,72,GREEN)])],'Technician Production, work order S13755-21542: half an hour was added to the line','old-lines/line-keeps-old-hours.png')
