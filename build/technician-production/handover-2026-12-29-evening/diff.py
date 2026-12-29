"""Compare the text that was tested with the text of now, in the parts a tester uses."""
import json,re,html,collections,difflib
S='/tmp/claude-0/s/009377708766/scratchpad/'; D=json.load(open(S+'versions.json')); O=json.load(open('verif.json')); A=json.load(open(S+'verif.json'))
def P(h): 
    h=re.sub(r'<img[^>]*>','',h or ''); h=re.sub(r'</(p|li|h\d|div)>|<br[^>]*>','\n',h); h=html.unescape(re.sub('<[^>]+>','',h)).replace('\xa0',' ')
    return [re.sub(r'\s+',' ',x).strip() for x in h.split('\n') if x.strip()]
def E(h):
    r=[]
    for x in P(h):
        if re.match(r'Exact quotes|References from Design|From:|Last checked|AUTOMATION|Attached pictures|Where the',x): break
        r.append(x)
    return r
def parts(v): return dict(title=[v['title']],pre=P(v['preconditions']),steps=P(v['steps']),exp=E(v['expected']))
def delta(a,b): return {k:[l for l in difflib.unified_diff(a[k],b[k],lineterm='',n=0) if not l.startswith(('---','+++','@@'))] for k in a if a[k]!=b[k]}
if __name__=='__main__':
    T=collections.Counter(); out={}
    for i,o in O.items():
        R=A[i]['results']
        if not R: continue
        r=max(R,key=lambda r:r['created_at']); a=D[f"{i}/{r['case_version_no']}"]; b=D[f"{i}/{o['last_version']}"]
        d=delta(parts(a),parts(b)); out[i]=dict(tested=r['case_version_no'],now=o['last_version'],at=r['created_at'],status=r['status'],delta=d); T[(r['status'],bool(d),tuple(d))]+=1
    json.dump(out,open(S+'delta.json','w'),ensure_ascii=False,indent=1)
    for k,n in T.most_common(): print(n,k)
    # what did the 12:49 edits change?
    c=collections.Counter(); ex=[]
    for i,v in A.items():
        V={x['version_no']:x for x in v['versions']}
        for n,x in V.items():
            if x['created_at'][:13]=='2026-12-29T12' and f'{i}/{n-1}' in D and f'{i}/{n}' in D:
                a,b=D[f'{i}/{n-1}'],D[f'{i}/{n}']; d=delta(parts(a),parts(b)); c[tuple(d)]+=1; full=delta(dict(e=P(a['expected'])),dict(e=P(b['expected']))); ex.append((i,d,full))
    print('12h edits',c); print(ex[0]); print([ (i,d) for i,d,f in ex if d][:4])
