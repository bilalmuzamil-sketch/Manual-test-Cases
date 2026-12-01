import json,re,sys
from collections import Counter
sys.path.insert(0,'.')
from signin import detect,build,join
E=json.load(open('base.json'))
OV=json.load(open('overrides.json')) if __import__('os').path.exists('overrides.json') else {}
def alltext(e): return [e['title']]+e['preconditions']+e['steps']+[r for x in e['expected'] for r in x['results']]
def txt(e): return '\n'.join(alltext(e))
def mapall(e,f):
    e['title']=f(e['title']); e['preconditions']=[f(x) for x in e['preconditions']]; e['steps']=[f(x) for x in e['steps']]
    for x in e['expected']: x['results']=[f(r) for r in x['results']]
# ---------- prefixes
ASSIGN={'10000727':'BT-S6-16','10000767':'BT-REL-9','10000785':'BT-REL-10','10000846':'BT-REL-11'}
cnum=65; 
def cpref(key):
    global cnum
    m=re.fullmatch(r'DC-(\d+)',key)
    if m: return 'BT-D-%d'%int(m.group(1))
    cnum+=1; return 'BT-D-%d'%cnum
for e in E:
    if e['source_batch']=='C': e['prefix']=cpref(e['key'])
    else:
        c=Counter(re.findall(r'BT-[A-Z0-9]+-\d+',txt(e)))
        e['prefix']=c.most_common(1)[0][0] if c else ASSIGN.get(e['key'])
# ---------- labels
LAB=re.compile(r'\b([Ww]ork orders?|[Pp]art sales?|POs?)((?: [GR]?\d+[a-z]?\b(?:,| and| or)?)+)')
def labels(e):
    labs={}
    for s in alltext(e):
        for m in LAB.finditer(s):
            if re.search(r'BT-\S+ $',s[:m.start()]): continue
            noun=m.group(1).lower().rstrip('s')
            noun='PO' if noun=='po' else noun
            for l in re.findall(r'[GR]?\d+[a-z]?',m.group(2)): labs.setdefault(noun,set()).add(l)
    return labs
def labmap(e):
    pre=e['prefix']; out={}
    story,num=re.match(r'BT-([A-Z0-9]+)-(\d+)',pre).groups()
    for noun,ls in labels(e).items():
        tied=any(re.search(r'[A-Za-z]',l) for l in ls)
        for l in ls:
            if tied:
                m=re.fullmatch(r'[GR]?(\d+)([a-z]?)',l)
                out[(noun,l)]='BT-%s-%s%s'%(story,m.group(1),m.group(2))
            elif len(ls)==1: out[(noun,l)]=pre
            else: out[(noun,l)]='%s-%s'%(pre,l)
    return out
def apply_labels(e):
    lm=labmap(e)
    if not lm: return 0
    n=[0]
    def f(s):
        def rep(m):
            if re.search(r'BT-\S+ $',s[:m.start()]): return m.group(0)
            noun=m.group(1).lower().rstrip('s'); noun='PO' if noun=='po' else noun
            def r2(mm):
                k=(noun,mm.group(0))
                if k in lm: n[0]+=1; return lm[k]
                return mm.group(0)
            return m.group(1)+re.sub(r'[GR]?\d+[a-z]?',r2,m.group(2))
        s=LAB.sub(rep,s)
        # bare lettered labels (9a, G5b, R8a)
        for (noun,l),v in lm.items():
            if re.search(r'[A-Za-z]',l):
                s2=re.sub(r'(?<![\w-])'+l+r'\b',v,s)
                if s2!=s: n[0]+=1; s=s2
        return s
    mapall(e,f); return n[0]
# ---------- customer letters (C and a few A/B)
CROLE_DEF={'A':'Payer','B':'Customer','C':'Customer Two','D':'Head Office','P':'Payer','Q':'Branch'}
def letter_map(e):
    t=txt(e)
    ls=set(re.findall(r'\b[Cc]ustomers? ([A-DPQ])\b(?! to Z)',t))
    if not ls: return {}
    m={l:CROLE_DEF[l] for l in ls}
    if re.search(r'customer B, with [^.]*?customer A saved as its Bill Invoices To',t): m['B']='Branch'
    m.update(OV.get('roles',{}).get(e['key'],{}))
    return {l:'%s %s'%(e['prefix'],r) for l,r in m.items()}
def apply_letters(e):
    lm=letter_map(e)
    if not lm: return 0
    n=[0]
    def f(s):
        def rep(m):
            n[0]+=1; return '"%s"'%lm[m.group(2)]
        s=re.sub(r'\b([Cc]ustomer) ([A-DPQ])\b(?! to Z)',lambda m: rep(m) if m.group(2) in lm else m.group(0),s)
        # tidy
        s=re.sub(r'a new customer for this test, ("[^"]+ Payer"), the payer\b',r'a new customer for this test, \1',s)
        return s
    mapall(e,f); return n[0]
# ---------- sign-in
SIGN=re.compile(r'^(You are logged in as|Sign in as|You can log in as|You are logged in to)\b')
def start_text(e): return ' '.join(p for p in e['preconditions'] if p.startswith('Start on'))
def convert_signin(e):
    for i,p in enumerate(e['preconditions']):
        if not SIGN.match(p): continue
        if e['key'] in OV.get('signin',{}):
            e['signin_old']=p; e['preconditions'][i]=OV['signin'][e['key']]; e['signin_changed']=True; return
        if 'whose role' in p:
            q=re.sub(r'^You are logged in as','Sign in as',p)
            if q!=p: e['preconditions'][i]=q; e['signin_changed']=True
            return
        if p.startswith('You are logged in to') or p.startswith('You can log in as'):
            e['signin_review']=True; return
        if not re.search(r'Admin|admin|who can',p): return
        # context after the role description
        body=re.sub(r'^(You are logged in as|Sign in as) ','',p)
        body=re.sub(r'^(an Admin|an administrator|a user with the Admin role|a user who can [^(]*?(?= \(|\.$))','',body)
        body=re.sub(r'^,? as today','',body)
        extra=''
        mm=re.match(r"^ with ('View History Logs')",body)
        if mm: body=body[mm.end():]
        body=re.sub(r'^ ?\([^)]*\)','',body)
        also=re.search(r"\.? ?The role also has ('[^']+')",body)
        if also: body=body[:also.start()]
        body=body.rstrip('.')
        ctx=body if body.strip() else ''
        if ctx and not ctx.startswith((',',' at',' on')): ctx=' '+ctx.strip()
        perms,caps=detect(' '.join(e['steps']),start_text(e),e['title']+' '+' '.join(r for x in e['expected'] for r in x['results']))
        if also and also.group(1) not in perms: perms.append(also.group(1))
        if mm and "'View History Logs'" not in perms: perms.append("'View History Logs'")
        e['caps']=caps
        e['preconditions'][i]=build(perms,caps,ctx); e['signin_changed']=True; e['signin_old']=p
        if 'NEEDS-SETTING' in caps: e['signin_review']=True
        return
for e in E:
    e['n_labels']=apply_labels(e) if e['prefix'] else 0
    e['n_letters']=apply_letters(e) if e['prefix'] else 0
    convert_signin(e)
json.dump(E,open('stage1.json','w'),indent=1,ensure_ascii=False)
print('labels',sum(1 for e in E if e['n_labels']),'letters',sum(1 for e in E if e['n_letters']),'signin',sum(1 for e in E if e.get('signin_changed')))
