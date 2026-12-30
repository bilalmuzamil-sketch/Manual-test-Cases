import json,re,subprocess,copy
t=open('/tmp/coach/ed/edit.py').read(); exec(t.split("RM=[]")[0].replace("GO='--go' in sys.argv; ","")); exec('def txt('+t.split('def txt(')[1].split('\n')[0]); N=lambda s:re.sub(r'\W+',' ',s).strip().lower()
def rep(b,a,c):
    s=json.dumps(b,ensure_ascii=False); assert s.count(a)==1,(a,s[:400]); return json.loads(s.replace(a,c))
F={
('SV-15096','85125'):{6:[P('It seems to depend on the form of the word: the message says "pulls" and the draft name says "pulling". It is also missed when the question names the job in other words ("Diagnose the left pull under braking").')]},
('SV-15107','85244'):{0:[P('The part number is empty every time the advisor types it. Only a number that is already in the truck’s history or on the work order is kept.')]},
('SV-15137','85128'):{3:[]},
('SV-15149','85253'):{0:[P('ShopCoach reads a typed amount only in some wordings. When it can’t read the amount, the fluid stays unticked. It reads the three examples in this ticket that worked and none of the five that failed, the same every time. That is why the title now says Functional.')]},
('SV-15203','85218'):{3:[]},('SV-15203','85266'):{7:[]},
('SV-15208','85182'):{2:[P('A message with check, inspect, diagnose, test, adjust or troubleshoot counts as only a look, unless it also has a repair word that ShopCoach knows. "Swap", "put", "new" and "needs" are not among them.')]},
('SV-15232','85243'):{0:[P('The older-truck time also stays when the advisor asks to remove it together with another change on the same line. The other change is made, the older-truck time is not removed, and the reply doesn’t say so. It happens every time, so the title now says Functional.')],7:[P('Expected: the older-truck time comes off whenever the advisor asks for it, as it does when it’s asked on its own.')],8:[]},
('SV-15195','85240'):None,('SV-15289','85251'):None}
def cu(*a): return subprocess.run(['curl','-s','-m','45',*a],capture_output=True,text=True).stdout
def go(x):
    (k,c),e=x; b0=[z for z in I[k]['comment']['comments'] if z['id']==c][0]['body']; b=copy.deepcopy(b0)
    if c=='85240': b=rep(b,' (S8-R3 and S10-R6)','')
    elif c=='85251':
        b=rep(b,'The same file also drops a job','ShopCoach also drops a job'); p=b['content'][2]; b['content'][2]=P('"Cancel button" and "cancel switch" should be read as parts, the way "Scratch on the door" already is.')
    else: b['content']=[y for n,z in enumerate(b0['content']) for y in (e[n] if n in e else [z])]
    n=P('Updated on 30 December 2026: code notes removed.'); n['content'][0]['marks']=[{'type':'em'}]; b['content'].append(n)
    cur=json.loads(cu(U+k+'/comment/'+c))['body']; assert json.dumps(cur,sort_keys=True)==json.dumps(b0,sort_keys=True)
    r=cu('-X','PUT','-H','Content-Type: application/json','-d',json.dumps({'body':b}),'-o','/dev/null','-w','%{http_code}',U+k+'/comment/'+c); a=json.loads(cu(U+k+'/comment/'+c))['body']
    m=lambda d:json.dumps(d).count('"type": "media"'); return k,c,r,N(' '.join(txt(z) for z in a['content']))==N(' '.join(txt(z) for z in b['content'])),m(b0),m(a),'.php' in json.dumps(a)
with TP(5) as x:
    for r in x.map(go,F.items()): print(*r)
