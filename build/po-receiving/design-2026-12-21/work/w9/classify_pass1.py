import json,re,collections,sys
sys.path.insert(0,'design-2026-12-21/work/w9')
from prd_corpus import norm
C=json.load(open('design-2026-12-21/work/w9/prd-corpus.json'))
inv=json.load(open('design-2026-12-21/TEXT-INVENTORY.json'))
rows=inv['rows']
dv=json.load(open('design-2026-12-21/work/design-vs-prd-final.json'))
dcat={}
for r in dv['design_rows']: dcat[norm(r['t'])]=r['cls']
CODE=re.compile(r'(&&|\|\||=>|Math\.|\bx\.|\bl\.|\(\)|indexOf|===|!==|\bvar\b|\breturn\b|\bfunction\b|[{};]\s*$|^\W+$)')
IDS=re.compile(r'\b(S\d{1,2}-[RNE]\d{1,3}[a-z]?)\b')
def prd_ids(t):
    n=norm(t).replace('{...}',' ').strip(' .,:;()"\'-→·')
    if len(n)<3: return []
    hits=[k for k,v in C.items() if n in v]
    return hits
out=[]
for i,r in enumerate(rows):
    f=r['where'].split('6b734792-a9db-482a-9ec5-3f2952943a78/')[-1].rsplit(':',1)[0]
    line=int(r['where'].rsplit(':',1)[1]); t=r['text']; n=norm(t)
    rec={'i':i,'text':t,'file':f,'line':line}
    cls='';why=''
    if r['class'].startswith('DATA'): cls='DATA';why='pre-marked by the inventory tool (date, amount, VIN or time)'
    elif f in ('SKILL.md','index.html'): cls='OUT-OF-SCOPE';why='design-tool file (canvas editor instructions), no ShopView screen'
    elif f=='project/canvas.json': cls='OUT-OF-SCOPE';why='canvas board title or note (design annotation, not an app screen); behaviour from the PRD'
    elif CODE.search(t) and not re.search(r'[A-Za-z]{3,} [A-Za-z]{3,} [A-Za-z]{3,}',t.replace('Math','')):
        cls='OUT-OF-SCOPE';why='program code fragment caught by the inventory tool, not on-screen text'
    rec['cls']=cls;rec['why']=why
    rec['ids']=prd_ids(t) if not cls else []
    rec['cited']=sorted(set(IDS.findall(t)))
    rec['dcat']=dcat.get(n,'')
    out.append(rec)
json.dump(out,open('design-2026-12-21/work/w9/pass1.json','w'),indent=0)
c=collections.Counter(r['cls'] for r in out); print(c)
print('with prd hit',sum(1 for r in out if not r['cls'] and r['ids']))
print('cited',sum(1 for r in out if not r['cls'] and r['cited']))
print('dcat',collections.Counter(r['dcat'] for r in out if not r['cls']))
