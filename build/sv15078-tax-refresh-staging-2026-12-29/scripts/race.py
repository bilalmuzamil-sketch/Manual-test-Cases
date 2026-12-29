# race.py ENV people trials : all ship to X (tax 01) one after another, then all let go at the same moment
import sys; sys.path.insert(0,'/tmp/t78'); from t import *
s=S(sys.argv[1]); n=int(sys.argv[2]); m=int(sys.argv[3]); R=s.R; A=R['co']['A']; K=[f'par{i}' for i in range(n)]; t1=R['tax']['ZZ78 QA Tax 01']; T0=time.time()
with TP(6) as x: list(x.map(lambda k: R['wo'].setdefault(k, s.wo(A,R['ctA'],R['vehA'])) if k not in R['wo'] else 0,K))
s.save(); fr=lambda:next(x['isDeletable'] for x in s.taxes() if x['id']==t1)
def all_(a):
    with TP(n) as x: return [r[0] for r in x.map(lambda k:s.timed(*s.shipto(R['wo'][k],a)),K)]
g=b=0; hb=0; nt=len(s.taxes())
for i in range(m):
    if time.time()-T0>48: break
    s.api(*s.shipto(R['wo'][K[0]],R['adr']['X'])); all_(R['adr']['X']); u=fr(); c=all_(None); f=fr(); g+=1
    if u: hb+=1
    if not f:
        b+=1; s.api(*s.shipto(R['wo']['main'],R['adr']['Z'])); s.api(*s.shipto(R['wo']['main'])); print('  trial',i,'codes',set(c),'stuck as in use; after one more save on another work order free =',fr())
print(f"{time.strftime('%FT%TZ',time.gmtime())}|{s.E}|{nt} taxes|{n} let go at once|trials {g}|left locked although unused {b}|shown free although used {hb}")
