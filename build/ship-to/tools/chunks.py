# chunks.py — read a site's served front-end code (no sign-in): how many files carry Ship To, its app calls and texts; writes <host>.txt in the current folder for comparing versions. Usage: python3 chunks.py <host> > out.txt
import re,subprocess,sys,concurrent.futures as cf,collections
host=sys.argv[1]
def get(u): return subprocess.run(['curl','-s','--max-time','20',u],capture_output=True).stdout.decode('utf8','ignore')
b=f'https://{host}'; h=get(b+'/'); seen=set(); todo=set(re.findall(r'["\'](/[^"\']+\.js)["\']',h)); txt={}
for depth in range(3):
    new=[x for x in todo if x not in seen][:900]; seen|=set(new)
    with cf.ThreadPoolExecutor(16) as ex: r=list(ex.map(lambda p:get(b+p),new))
    todo=set()
    for p,t in zip(new,r):
        txt[p]=t; d=p.rsplit('/',1)[0]
        for m in re.findall(r'["\'](?:\./|/?assets/)([\w.\-]+\.js)["\']',t): todo.add(('/assets/' if '/assets' in p or 'assets/' in t[:200] else d+'/')+m)
print(host,'files',len(txt),'KB',sum(map(len,txt.values()))//1024)
print(' files with Ship To:',sum(bool(re.search(r'Ship To|ship_to|shipTo',t)) for t in txt.values()))
paths=collections.Counter(m for t in txt.values() for m in re.findall(r'[`"\'](/?(?:api/)?[\w\-/${}.]*(?:ship-to|ship_to|shipTo|address)[\w\-/${}.]*)[`"\']',t) if '/' in m)
print(' paths',[p for p,_ in paths.most_common(40)])
open(f'{host}.txt','w').write('\n'.join(f'//// {p}\n{t}' for p,t in txt.items() if re.search(r'Ship To|ship_to|shipTo|ship-to',t)))
for w in ('Show all','Show All','more than 500','500 documents','open documents','too many'):
    n=[p for p,t in txt.items() if w in t]; s=[re.sub(r'\s+',' ',t[max(0,t.index(w)-90):t.index(w)+90]) for p,t in txt.items() if w in t and re.search(r'ship_to|shipTo|Ship To',t)]
    print('  TEXT',repr(w),len(n),'files;',len(s),'with Ship To',s[:1])
