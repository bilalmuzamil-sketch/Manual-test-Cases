# bb.py: sending while a plan is building, two people sending at once, edits with an old plan version, repeated Add
import sys,json,uuid,threading; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
TJ=D+'tech.jar'
def as_(jar,m,p,b=None):
    a=['curl','-s','-g','-m','60','-X',m,'-b',jar,'-H','Accept: application/json','-H','Content-Type: application/json','-H','Origin: '+O,'-w','\n%{http_code}',A+p]
    if b is not None: a+=['-d',json.dumps(b)]
    o=subprocess.run(a,capture_output=True,text=True).stdout; t,_,c=o.rpartition('\n')
    try: t=json.loads(t)
    except Exception: pass
    return int(c or 0),t
def wait(w):
    T=time.time(); time.sleep(3)
    while time.time()-T<150:
        c,t=th(w)
        if c==200 and not busy(t): return t
        time.sleep(2)
    return t
R=[]; say=lambda *a: print(*a,flush=True)
if not os.path.exists('/tmp/coach/q/.in') or time.time()-os.path.getmtime('/tmp/coach/q/.in')>3000: setup()
say('tech login',login('tech',TJ)); say('tech loc',as_(TJ,'POST','/api/iam/change-location',{'workplace_id':S['w'],'workplace_timezone':S['tz']})[0])
k=sys.argv[3] if len(sys.argv)>3 else os.environ['K']; mk([k]); w=W[k]['id']; say(k,W[k]['n'])
t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]; tid=t['thread']['id']; M=f'/api/shopcoach/threads/{tid}/messages'
# 1 both send at the same moment on an empty chat
res={}
def go(n,j,m): res[n]=as_(j,'POST',M,{'content':m})
a=[threading.Thread(target=go,args=x) for x in(('adv',RJ,'Replace the front brake chambers.'),('tech',TJ,'Replace the cabin air filter.'))]; [x.start() for x in a]; [x.join() for x in a]
say('1 together',{n:(r[0],str(r[1])[:170]) for n,r in res.items()})
# 2 send again while building
time.sleep(1.5); r=as_(TJ,'POST',M,{'content':'Also change the oil.'}); say('2 while building',r[0],str(r[1])[:200])
t=wait(w); ms=msgs(tid); say('   messages kept:',[(x.get('author_type'),str(x.get('text') or x.get('content'))[:60]) for x in ms]); p=t['plans'][-1]; say('\n'.join(fmt(p)))
# 3 same version, two different edits on the same line, by two people
rev=p['revision']; pid=p['id']; U=f'/api/shopcoach/plans/{pid}/lines/1'
x=as_(RJ,'PATCH',U,{'action':'set_hours','value':3,'revision':rev}); y=as_(TJ,'PATCH',U,{'action':'set_hours','value':4,'revision':rev}); z=as_(TJ,'PATCH',U,{'action':'add_part','name':'ZZ clamp','quantity':2,'revision':rev})
say('3 adv 3h',x[0],'| tech 4h on old version',y[0],str(y[1])[:300],'| tech part on old version',z[0])
p=th(w)[1]['plans'][-1]; say('\n'.join(fmt(p)))
# 4 tech undoes the advisor's change
ch=[c for c in p['changes'] if c.get('undoable')]; say('   changes',[(c['code'],c['by_user_id'][:6]) for c in p['changes']])
if ch: r=as_(TJ,'POST',f'/api/shopcoach/plans/{pid}/undo',{'change_id':ch[-1]['id'],'revision':p['revision']}); say('4 undo by the other person',r[0],str(r[1])[:120] if r[0]!=200 else '')
# 5 edit during a message build
r=as_(RJ,'POST',M,{'content':'Also replace the fuel filter.'}); time.sleep(4); p=th(w)[1]['plans'][-1]; e=as_(TJ,'PATCH',U,{'action':'set_hours','value':2,'revision':p['revision']}); say('5 edit while the next message builds',r[0],e[0],str(e[1])[:200] if e[0]!=200 else '')
t=wait(w); p=t['plans'][-1]; say('\n'.join(fmt(p)))
# 6 both press Add at once
cc={}
def ad(n,j): cc[n]=as_(j,'POST',f'/api/shopcoach/plans/{pid}/commit',{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())})
a=[threading.Thread(target=ad,args=x) for x in(('adv',RJ),('tech',TJ))]; [q.start() for q in a]; [q.join() for q in a]; say('6 both add',{n:(r[0],str(r[1])[:220]) for n,r in cc.items()})
time.sleep(2); say('   lines on order',[ (l.get('name'),l.get('estimated_hours') or l.get('estimate')) for l in api('GET',f'/api/work-orders/lines/{w}?limit=100')[1].get('data',{}).get('collection',[])][:12])
