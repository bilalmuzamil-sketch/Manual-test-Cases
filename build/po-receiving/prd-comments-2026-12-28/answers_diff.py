"""Every answer on both of Ammar's pages, read 28 Dec 2026, against the text we last worked from. Writes ANSWERS-NOW.json and ANSWERS-CHANGED.md"""
import json,re,difflib,subprocess
T='/root/.claude/projects/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/tool-results/'
D='prd-comments-2026-12-28/'
n=lambda s:re.sub(r'\s+',' ',s or '').strip()
# last read, question page
old={}
for r in json.load(open('sources/PO-ANSWERS-question-page-2026-12-24.json')): old[('A',str(r['question']))]=r['note_verbatim']
m=open('po-answers-2026-12-25/AMMAR-ANSWERS-2026-12-25.md').read()
for s in re.split(r'(?m)^## Question ',m)[1:]:
    q=re.match(r'\d+',s)[0]; a=re.search(r'- Answer \([^)]*\), choice \w+: (.*)',s,re.S); old[('A',q)]=re.split(r'\n- [A-Z][a-z ]+:',a[1])[0]
# last read, PRD review page (by title, ids differ from card numbers)
led=json.load(open('PRD-VALIDATION-ANSWER-LEDGER.json'))['answers']
js=open(D+'prd-review-page.html').read()
cards={}
code=js[js.index('const Q=['):js.index('const L=["A"')]
open(T+'../cards.js','w').write(code+';const o={};for(const x of Q.concat(Q2,Q3))o[x.k]={no:x.no,t:x.t,q:x.q,o:x.o,prob:x.prob,today:x.today,after:x.after,li:x.li,s:x.s,mv:x.mv,tb:x.tb,an:x.an,ref:x.ref};F.forEach((f,i)=>o["t"+(i+1)]={no:"T"+(i+1),t:f.w,q:JSON.stringify(f)});console.log(JSON.stringify(o))')
cards=json.loads(subprocess.run(['node',T+'../cards.js'],capture_output=True,text=True,check=True).stdout)
bytitle={n(a['title']):a['note_verbatim'] for a in led}
Q={}
for l in open(T+'mcp-claude-artifacts-blob-1798453868783-7grao3.txt'):
    d=json.loads(l)['data']; Q[str(d['n'])]=d
now=[]
strip=lambda s:n(re.sub(r"The PRD stays locked at v146:.*?(or both\.|$)",'',s))
for r in json.load(open(D+'question-page-answers.json')):
    k=str(r['n']); q=Q[k]; now.append(dict(page='question page',no=k,title=q['title'],question=q['stem'],options=[f"{o['k']}: {o['t']}" for o in q['options']],choice=r['choice'],note=r['note'],saved=r['updatedAt'][:16],old=old.get(('A',k)),held=q.get('held_cases')))
for r in json.load(open(D+'prd-review-page-answers.json')):
    c=cards.get(r['id'],{}); now.append(dict(page='PRD Review page',no=str(c.get('no',r['id'])),id=r['id'],title=c.get('t'),question=c.get('q'),options=c.get('o'),context={k:c.get(k) for k in('prob','today','after','li','ref') if c.get(k)},choice=r['data']['choice'],note=r['data']['note'],saved=r['updatedAt'][:16],old=bytitle.get(n(c.get('t')))))
out=['# Ammar\'s answers that are new or reworded since we last worked from them (read 28 Dec 2026)','']
cnt={}
for a in now:
    o=a['old']; a['status']='NEW' if o is None else 'SAME' if strip(o)==strip(a['note']) else 'REWORDED'
    cnt[(a['page'],a['status'])]=cnt.get((a['page'],a['status']),0)+1
    if a['status']!='SAME':
        out+=[f"## {a['page']} {a['no']}: {a['title']} [{a['status']}, saved {a['saved']}]",'',f"- Asked: {n(a['question'])}",f"- Now ({a['choice']}): {strip(a['note'])}"]
        if o:
            x,y=strip(o).split(' '),strip(a['note']).split(' ')
            for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,False).get_opcodes():
                if t!='equal': out.append(f"  - was: \"{' '.join(x[i1:i2])}\" -> now: \"{' '.join(y[j1:j2])}\"")
        out.append('')
json.dump(now,open(D+'ANSWERS-NOW.json','w'),ensure_ascii=False,indent=1); open(D+'ANSWERS-CHANGED.md','w').write('\n'.join(out))
print(cnt,len('\n'.join(out)))
print('review ledger titles not matched',[t for t in bytitle if t not in {n(c['t']) for c in cards.values()}])
