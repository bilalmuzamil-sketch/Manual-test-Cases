import re,glob
R=[];tot=0
for f in glob.glob('/tmp/coach/q/ota*.txt'):
    for blk in re.split(r'(?m)^## ',open(f).read())[1:]:
        head=blk.split('\n')[0]; prev=None; msg=None; sc=''; cur={}
        def close():
            global tot
            if prev is None or not cur or not msg: return
            tot+=1
            ch=[]
            for n,v in cur.items():
                if n in prev and prev[n]!=v: ch.append(n)
            for n in ch:
                a,b=prev[n],cur[n]; w=[x for x in re.findall('[a-z]{4,}',(a[0]+' '+b[0]).lower()) if x not in('replace','left','right','front','rear','axle','both','with','install')]
                if not any(re.sub('s$','',x) in sc.lower() or re.sub('s$','',x) in msg.lower() for x in w): R.append((head,msg[:70],n,a[1:4],b[1:4],b[0][:40],sc[:200]))
        for L in blk.split('\n')[1:]:
            m=re.match(r'^(> |\* )(.*)',L)
            if m:
                close(); prev=cur or prev; cur={}; sc=''; msg=m.group(2) if m.group(1)=='> ' else None
                continue
            if L.startswith('   SC:'): sc+=L; continue
            m=re.match(r'^     (\d+)\[(.)\]([^|]*)\|([^|]*)\|est ([^|]*) tech ([^|]*)\|([^|]*)',L)
            if m: cur[m.group(1)]=(m.group(3),m.group(2),m.group(5)+'/'+m.group(6),m.group(7)[:150])
        close()
print(tot,'changes by message;',len(R),'with a job changed that the reply and message don\'t name')
for r in R: print(*r,sep=' | ')
