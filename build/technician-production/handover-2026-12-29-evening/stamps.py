import json,re,html,collections
S='/tmp/claude-0/s/009377708766/scratchpad/'; A=json.load(open(S+'verif.json')); O=json.load(open('verif.json')); X=json.load(open(S+'delta.json'))
st={i:(re.search(r'Last checked against build (\S+)[^<]*? on (\d+/\d+/\d+)',html.unescape(v['case']['expected'] or '')) or [None]*3) for i,v in A.items()}
if __name__=='__main__':
    c=collections.Counter()
    for i,o in O.items():
        x=X.get(i); c[(st[i][1],st[i][2],'never run' if not x else 'text changed since result' if x['delta'] else 'same text', x and x['status'])]+=1
    for k,n in c.most_common(): print(n,k)
    pre=collections.Counter()
    for i,x in X.items():
        if list(x['delta'])==['pre']: pre[tuple(re.sub(r'TP-\S+|\d+','#',l)[:160] for l in x['delta']['pre'])]+=1
    print(len(pre)); 
    for k,n in pre.most_common(6): print(n,k)
