import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); K=(25,25,25)
t=Image.open('tx-list.png').convert('RGB'); c=Image.open('ca-list.png').convert('RGB')
f=2880/525
A=t.crop((1540,228,2430,968)); B=c.crop((1540,480,2430,1220))
p=lambda im,h,l: caption_band(header(frame(im),h,'Saved cards offered when paying',G,size=26),[(l,False,K)],size=22)
z=hstack([p(A,"ZZ US Texas invoice",'Amex 0005 was added only at Texas.'),p(B,"ZZ US California invoice",'Discover 1117 was added only at California.')]); z.save('SV-14883-3-paying-an-invoice.png'); print(z.size)
