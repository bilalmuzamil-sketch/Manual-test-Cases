# several people saving at once, each on their own test work order / customer
exec(open('/tmp/t78/flags.py').read())
n=6; K=[f'par{i}' for i in range(n)]
with TP(6) as x: list(x.map(lambda k: R['wo'].setdefault(k, s.wo(A,R['ctA'],R['vehA'])) if k not in R['wo'] else 0,K))
s.save(); Q=[]; T1=time.time()
def person(i):
    o=[]
    for j in range(5): o.append(s.timed(*s.shipto(R['wo'][K[i]],R['adr']['XYZ'[(i+j)%3]])))
    return o
with TP(6) as x: Q=sum(x.map(person,range(n)),[])
q=[b for _,b in Q]; l=f"{time.strftime('%FT%TZ',time.gmtime())}|st|{len(s.taxes())}|6 people at once, Ship To|median {st.median(q):.2f}|max {max(q):.2f}|n {len(q)}|codes {sorted({a for a,_ in Q})}|"; print(l); open('times.txt','a').write(l+'\n')
fin=[ (i+4)%3 for i in range(n)]; print({'XYZ'[k] for k in fin}); chk('after 30 saves by 6 at once',{'01','02','03'})
with TP(6) as x: list(x.map(lambda k: ship(R['wo'][k],None),K))
chk('all six back to this customer, at once',set())
