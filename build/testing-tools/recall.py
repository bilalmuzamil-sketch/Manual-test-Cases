#!/usr/bin/env python3
"""recall.py - find what we already learned. Run it BEFORE starting a ticket and before saying "not found" (Rules 27/82/117).

  build/testing-tools/recall.sh customer import duplicate        words, any order: best match first
  build/testing-tools/recall.sh -n 25 "credit memo" pdf          more results; quotes keep a phrase together

Every note is split into its own blocks (table row / bullet / paragraph) and scored by how many of the words it holds and how
rare they are. The books (playbook, lessons, rules) and the findings folders each get their own list, so one big file can no
longer push the others out. Folder dates come from the folder name, not from file times (a fresh clone resets those).
"""
import re,sys,os,glob,math
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
BOOKS=[('lessons',['build/LESSONS-INDEX.md','build/LESSONS-*.md']),('playbook',['build/APP-ACTIONS-PLAYBOOK.md','build/TESTING-RUNBOOK.md']),
       ('rules',['CLAUDE.md','build/rules/*.md','build/skills/*.md','build/*.md'])]
START=re.compile(r'\s*([-*]|\d+[.)])\s|\||#')
def norm(t): return ' '+re.sub(r'[^a-z0-9§]+',' ',t.lower())
def has(s,n): return norm(s) in n     # word START match on normalised text (import -> imported, not reimport)
def blocks(path):
    cur=[];start=1;head=''
    for n,l in enumerate(open(path,encoding='utf-8',errors='replace'),1):
        l=l.rstrip('\n')
        if l.startswith('#'): head=l.strip('# ').strip()
        if not l.strip() or START.match(l) or sum(map(len,cur))>1800:
            if cur: yield start,h,' '.join(cur)
            cur=[];
        if l.strip():
            if not cur: start=n;h=head
            cur.append(l.strip())
    if cur: yield start,h,' '.join(cur)
def stem(w):
    w=w.lower()
    for s in ('ations','ation','ating','ated','ate','ings','ing','ies','es','ed','s'):
        if ' ' not in w and w.endswith(s) and len(w)-len(s)>=4: return w[:-len(s)]
    return w
def fdate(p):
    d=re.findall(r'(20\d\d-\d\d-\d\d)',p); return max(d) if d else '0000'
def load():
    seen=set();out=[]
    def add(kind,f):
        r=os.path.relpath(f,ROOT)
        if r in seen: return
        seen.add(r)
        for n,h,t in blocks(f): out.append((kind,r,n,h,t,norm((h if kind!='findings' else r+' '+h)+' '+t)))
    for kind,pats in BOOKS:
        for p in pats:
            for f in sorted(glob.glob(os.path.join(ROOT,p))): add(kind,f)
    for f in glob.glob(os.path.join(ROOT,'build','**','*.md'),recursive=True): add('findings',f)
    return out
SYN={'login':['sign in','signin','log in'],'sign':['login','log in'],'signin':['login','sign in'],'workorder':['work order'],'wo':['work order'],'screenshot':['picture','exhibit'],'staging':['stage'],'impersonate':['switch user']}
STOP=set('a an the in on of to for and or is it at by with how where what do does did not i my'.split())
def search(words,db,limit=12):
    words=[w for w in words if w.lower() not in STOP] or words
    st=[stem(w) for w in words]; N=len(db)
    ns=[norm(x) for x in st]
    al=[[norm(y) for y in SYN.get(w.lower(),[])] for w in words]
    idf=[math.log(1+N/(1+sum(x in b[5] for b in db))) for x in ns]
    res={}
    for k,r,n,h,t,low in db:
        hit=[i for i,x in enumerate(ns) if x in low or any(y in low for y in al[i])]
        if not hit: continue
        body=low if k=='findings' else norm(t); sc=sum(idf[i]*(1 if ns[i] in body else .6) for i in hit)*(len(hit)/len(st))*(1.7 if t.startswith('#') else 1)
        sc*= 1/(1+max(0,len(t)-900)/6000)
        if re.search(r'(PRD|spec|requirements|REGISTER)[^/]*\.md$',r,re.I): sc*=.7   # documents, not lessons
        res.setdefault(k,[]).append((round(sc,3),fdate(r+' '+t[:120]),r,n,h,t,len(hit)))
    for k in res: res[k].sort(key=lambda x:(x[0],x[1]),reverse=True)
    return res,st
def snip(t,st,w=300):
    low=t.lower(); pos=[low.find(s) for s in st if s in low]; a=max(0,min(pos)-90) if pos and len(t)>w else 0
    return ('…' if a else '')+t[a:a+w].replace('**','')+('…' if a+w<len(t) else '')
def main():
    a=sys.argv[1:]; lim=8
    if a[:1]==['-n']: lim=int(a[1]); a=a[2:]
    if not a: sys.exit(__doc__)
    res,st=search(a,load())
    for k in ('lessons','playbook','rules','findings'):
        L=res.get(k,[]); print(f'\n=== {k.upper()}: {len(L)} matching notes, best {min(lim,len(L))} shown')
        for s,d,r,n,h,t,c in L[:lim]: print(f'[{c}/{len(st)}] {r}:{n}  ({h[:70]})\n     {snip(t,st)}')
    tl=[]
    for f in glob.glob(os.path.join(ROOT,'build/testing-tools/*.*')):
        low=norm(open(f,errors='replace').read()); c=sum(has(x,low) for x in st)
        if c>=max(1,(len(st)+1)//2): tl.append((c,os.path.basename(f)))
    print('\n=== TOOLS:',', '.join(f for c,f in sorted(tl,reverse=True)[:8]) or 'none')
    if not res: print('\nNOTHING SAVED on this. Try other words for the same thing (the on-screen label, the endpoint, the error text) before saying "not found".')
if __name__=='__main__': main()
