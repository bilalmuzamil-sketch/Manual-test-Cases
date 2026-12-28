import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
from PIL import Image
R=(200,30,30); G=(20,130,60)
def one(f,t,sub,c,h,cap,s=None):
    j=json.load(open(f+'.json'))
    if s: j['sum']=s
    json.dump(j,open(f+'.json','w')); a=Shot(f+'.png',marks_json=f+'.json'); a.box('head',n=1,color=c,badge_side='left'); a.box('steps',n=2,color=c,badge_side='left')
    if s: a.box('sum',n=3,color=c,badge_side='left')
    i=a.render(); a.review('rev/'+f); return caption_band(header(frame(i.crop((1190,120,2880,h))),t,sub,c,size=32),[(x,False,(25,25,25)) for x in cap],size=30)
A=one('d22','S2-66828, 2022 truck: no explanation','Details of "Replace starter"',R,1150,['1: the line says 2.0 h.','2: the steps are 0.2 + 0.3 + 1.0 + 0.3 = 1.8 h.','Nothing says where the other 0.2 h comes from.'])
B=one('d95','S2-66829, 1995 truck: the sum is shown','Details of "Replace starter"',G,1350,['1: the line says 2.0 h.','2 and 3: Steps 1.5 h, Older truck +30%, rounded up, Total 2.0 h.'],[1234,1158,2832,1322])
g=30; I=Image.new('RGB',(A.width+B.width+g,max(A.height,B.height)),'white'); I.paste(A,(0,0)); I.paste(B,(A.width+g,0)); I.save('steps-sum.png'); print(I.size)
