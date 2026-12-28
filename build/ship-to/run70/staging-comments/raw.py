# raw.py out.png W cols id/step … — sheet of the raw step pictures of the newest results, printed with size and place (sheet px → raw px factor)
import sys,glob,os
from PIL import Image,ImageDraw
def raw(a):
    if a.startswith('/'): return a
    i,s=a.split('/');P=[d for d in glob.glob(f'/tmp/claude-0/out/st-g*/run-{i}*') if '/st-g91' not in d and '/st-g92' not in d and os.path.exists(f'{d}/result.json') and os.path.exists(f'{d}/step-{s}.png')]
    return max(P,key=lambda d:os.path.getmtime(d+'/result.json'))+f'/step-{s}.png'
if __name__=='__main__':
    o,W,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);A=sys.argv[4:];I=[]
    for a in A: z=Image.open(raw(a)).convert('RGB');I.append((a,z.size,z.resize((W,int(z.height*W/z.width)),Image.LANCZOS)))
    y=0;H=[];R=[I[k:k+c] for k in range(0,len(I),c)]
    S=Image.new('RGB',(c*(W+8),sum(max(z[2].height for z in r)+8 for r in R)),'red')
    for r in R:
        h=max(z[2].height for z in r)
        for k,(a,s,z) in enumerate(r): S.paste(z,(k*(W+8),y));print(a,'raw',s,'at',(k*(W+8),y),'factor',round(s[0]/W,3))
        y+=h+8
    S.save(o);print(S.size)
