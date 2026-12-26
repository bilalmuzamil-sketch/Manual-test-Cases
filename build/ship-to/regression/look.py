#!/usr/bin/env python3
"""look.py out.png a.png b.png … — put pictures side by side (900 px wide each) for a quick look."""
import sys
from PIL import Image
W=int(1800/len(sys.argv[2:])); ims=[Image.open(f).convert('RGB') for f in sys.argv[2:]]; ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]
o=Image.new('RGB',(W*len(ims)+10*(len(ims)-1),max(i.height for i in ims)),'red'); x=0
for i in ims: o.paste(i,(x,0)); x+=W+10
o.save(sys.argv[1])
