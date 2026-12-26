"""make_pics.py — 26 Dec 2026: the two pictures of the "Edit Customer loses the website" bug, from Production screenshots (tests/143-reg-website.spec.ts). Usage: /usr/bin/python3 make_pics.py"""
from PIL import Image, ImageDraw, ImageFont
S='/tmp/claude-0/shipto/reg/prod/V-'; F=lambda n,b='-Bold': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf',n); G,R=(27,126,63),(200,30,30)
def make(out,title,parts,crop,scale):
    ims=[]
    for src,txt,good,boxes in parts:
        i=Image.open(S+src).convert('RGB').crop(crop); w,h=int(i.width*scale),int(i.height*scale); ims.append((i.resize((w,h),Image.LANCZOS),txt,good,[[v*scale for v in (b[0]-crop[0],b[1]-crop[1],b[2]-crop[0],b[3]-crop[1])] for b in boxes]))
    W=60+sum(i.width for i,*_ in ims)+40*(len(ims)-1); W=max(W,1960); H=150+ims[0][0].height+30; o=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(o); d.rectangle((0,0,W,64),fill=(243,244,246)); assert d.textlength(title,font=F(32))<W-40,title; d.text((20,13),title,font=F(32),fill='black')
    gap=(W-sum(i.width for i,*_ in ims))/(len(ims)+1); x=gap
    for n,(i,txt,good,bs) in enumerate(ims,1):
        col=G if good else R; d.ellipse((x,84,x+42,126),fill=col); d.text((x+21,105),str(n),font=F(26),fill='white',anchor='mm'); assert d.textlength(txt,font=F(26,''))<i.width+gap-60,(txt,d.textlength(txt,font=F(26,'')),i.width+gap); d.text((x+54,90),txt,font=F(26,''),fill=col); o.paste(i,(int(x),146)); d.rectangle((x,146,x+i.width,146+i.height),outline=(209,213,219),width=2)
        for b in bs: d.rounded_rectangle((x+b[0]-6,146+b[1]-6,x+b[2]+6,146+b[3]+6),10,outline=col,width=6)
        x+=i.width+gap
    o.save(out); print(out,o.size)
if __name__=='__main__':
    make('1-window.png','Production, Edit Customer: the website disappears when an address suggestion is picked',[('c2-window.png','Before: the website is example.com',True,[(1036,1615,2164,1705)]),('c5-website.png','After picking the address: empty',False,[(1036,469,2164,546),(1036,1615,2164,1705)])],(990,90,2210,1890),0.78)
    make('2-page.png','Production, customer page: the website is lost after Save',[('c1-page.png','Before: example.com',True,[(75,820,515,905)]),('c6-saved.png','After Save: N/A',False,[(75,820,515,905)])],(50,150,560,1130),1.0)
