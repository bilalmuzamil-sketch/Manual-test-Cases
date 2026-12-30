import json,re,subprocess,sys,copy
from concurrent.futures import ThreadPoolExecutor as TP
GO='--go' in sys.argv; U='https://shopview.atlassian.net/rest/api/3/issue/'
I={i['key']:i['fields'] for i in json.load(open('/tmp/coach/full.json'))}
V1={'type':'text','text':'ShopCoach V1 requirements','marks':[{'type':'link','attrs':{'href':'https://shopview.atlassian.net/wiki/spaces/PM/pages/1098055683'}}]}
AT={'@Chris':('712020:aa00b8d6-a71f-4259-8919-82a304227c20','@Chris Ward'),'@Milos':('712020:1f21c3b6-c183-4d46-9561-7b79f0e197ab','@Milos Vasic'),'@Joe':('712020:aeca752b-ffe8-4165-80de-461d7eb74e83','@Joe Lynch')}
def P(t):
    o=[]
    for x in re.split(r'(\{V1\}|@Chris|@Milos|@Joe|\*\*.+?\*\*|SV-\d+)',t):
        if not x: continue
        if x=='{V1}': o.append(copy.deepcopy(V1))
        elif x in AT: o.append({'type':'mention','attrs':{'id':AT[x][0],'text':AT[x][1],'accessLevel':''}})
        elif x.startswith('**'): o.append({'type':'text','text':x[2:-2],'marks':[{'type':'strong'}]})
        elif x.startswith('SV-'): o.append({'type':'text','text':x,'marks':[{'type':'link','attrs':{'href':'https://shopview.atlassian.net/browse/'+x}}]})
        else: o.append({'type':'text','text':x})
    return {'type':'paragraph','content':o}
B=lambda *L:{'type':'bulletList','content':[{'type':'listItem','content':[P(x)]} for x in L]}
RM=[]
E={ # block number -> new blocks ([] = removed)
'SV-15104':{9:[P('When two people have the same chat open, each sees the other’s messages and plan changes without reloading.'),P('@Joe confirmed on 28 December that this is out of scope for V1 and doesn’t block the release, and moved this ticket to ShopCoach Chat v1.1. The {V1}, FR-15, only ask for "Updates arrive through notifications or refresh." What V1 does need works: Add is refused when someone else changed the plan.')],14:RM},
'SV-15107':{14:RM},
'SV-15108':{7:[P('While the chat is loading, show that it’s loading, then the chat. The "no chat" message and the start screen only appear when there really is no chat. {V1}, FR-02: "Returning to that work order retrieves its messages, visible plan state and earlier results."')]},
'SV-15124':{12:[P('{V1}, FR-09: "Details opens one draft’s scope, hours and source, applicable guesses, estimated steps and time adjustments." Rounding is one of those adjustments (FR-10): "A recommendation may include an age allowance, range cap, rounding and credit for shared work."')]},
'SV-15133':{10:[P('@Chris decided this in his comment of 28 December: "let\'s warn people but never block Add."')],11:[B('The plan shows a message that names both trucks. If the plan is already open, it shows as soon as the truck changes.','An Update the plan button beside the message rebuilds the plan for the new truck, with its hours, parts and older-truck time.','Add still works on the old plan, with the message showing.','New plans asked for in the chat use the new truck.')],13:[P('Changing only the customer gives no message either (S2-69695). That is right: the added line gets the new customer’s labor rate, and Chris confirmed that no message is needed.')]},
'SV-15137':{10:[P('@Chris decided this in his comment of 28 December:'),B('**Finding a fault:** the total stays within the approved time, older-truck time and rounding included. If the full diagnosis doesn’t fit, the reply says what can be done in that time.','**Repairs:** the real hours stay. If they are over, the first reply says by how much, for example: "The plan is 4.75 h, 2.75 h over the 2 h the customer approved." Add still works.','All work covered by the same approval is added up. Two diagnoses on a 1-hour approval share that hour.'),P('The {V1}, QA-09, also say for one approved hour: "total ≤1.00 h and no repair".')]},
'SV-15139':{11:RM,12:RM},
'SV-15148':{10:[P('@Chris decided this in his comment of 28 December: ShopCoach makes the changes it can. For each one it can’t make, the reply names it and gives the same reason as when it’s asked for on its own. For "Remove the shims and set tech hours to 1.5", the plan shows 1.5 tech hours, and the reply says why the shims weren’t removed.')],11:RM,12:RM},
'SV-15190':{14:[P('The advisor is told in the reply that ShopCoach can’t make the line free, the same way as on S2-76535, and the customer’s description doesn’t promise something the price doesn’t show. The {V1} have no rule for free work asked for in the first message, so the exact fix is for @Milos and @Chris to decide.')]},
'SV-15193':{13:[P('Every line starts with the action, for example Replace starter, Replace alternator, Replace batteries. SV-14651 asks the same of a line added later: "name the component, position and work in the new draft".')]},
'SV-15195':{15:[P('A remark marked as private, or ShopCoach’s own assumption, is never printed for the customer. The {V1} have no rule for remarks in the description, so the exact fix is for @Milos and @Chris to decide. One simple option is to show the description on the plan, so the advisor sees it before adding.')],16:RM,17:RM},
'SV-15197':{13:[P('The hours typed for a job are the hours on its line. The word that cancels them should count only when it is about those hours ("max 3 hours", "3 hours total"). From the test plan on SV-13804: "Replace front brake pads, 2.5 hours, tech time 2 hours" gives "The line has 2.5 h and Tech 2 h".')],14:RM},
'SV-15198':{11:[P('Only the work asked for today is in the plan. SV-12805: "Courtesy and logistics text never becomes a job." The {V1}, FR-05, also ask for no "duplicate job or unrequested repair".')]},
'SV-15199':{12:[P('The old part comes off the line and the new part goes on, as the reply says. {V1}, FR-11: "An advisor can request a scope correction", and "sending it should affect the specified draft".')]},
'SV-15203':{12:[P('Only a number that counts the part sets the quantity. "Replace the 10 ply trailer tire" is 1 tire. {V1}, FR-05: "Treat a different scope as a finding to resolve before adding."')],13:RM},
'SV-15204':{15:[P('A new draft in both cases. Left and right are told apart today; axle numbers are not. {V1}: for another place, QA-11 says "A new opposite-side job differs from correcting a side." For the repair after a diagnosis, FR-14 says "propose the repair in a new plan once the diagnosis has been added".')],16:RM},
'SV-15208':{12:[P('A swap with a test after it is a repair: the draft keeps the swap, with its hours, and the part is in Parts. {V1}, FR-05: "Treat a different scope as a finding to resolve before adding."')],13:RM,14:RM,15:RM},
'SV-15210':{2:[P('When ShopCoach asks a question before it builds, it offers the link **Don’t build anything** under the answers. Clicking it works. Typing the same words does the opposite: the whole plan is built, ticked and ready to add (5 of 5 times).')],3:RM,11:[P('The click puts the same words in the chat as the advisor’s own message, so the chat shows the same message with opposite results.')],13:[P('Typing "Don’t build anything" builds nothing, the same as clicking it. {V1}, FR-06: "Don’t build anything cancels the current addition when offered."')],14:RM},
'SV-15211':{10:[P('The part the advisor asks to replace is included, whatever name they use for it. The test plan on SV-13804 asks this for the DEF pump: "The pump is on the line as a part, not only under Optional parts."')],11:RM},
'SV-15213':{13:[P('A percentage changes the hours shown on the line by that percentage: 7.0 h plus 25% is 8.75 h. {V1}, FR-10: "The age allowance is applied to an applicable recommendation once."')],14:RM},
'SV-15215':{12:[P('SV-12805: "Free-text complaints become separate proposed lines". The {V1}, FR-05, also ask for no "duplicate job or unrequested repair".')],14:RM},
'SV-15216':{11:[P('Only the jobs the customer approved are ready to add. The others are left out, or shown without a tick, and the reply says so. This is what ShopCoach already does the other 6 times. {V1}, section 3: the goal is to "add only authorized scope".')]},
'SV-15218':{12:[P('{V1}, FR-05: no "duplicate job or unrequested repair". FR-13: "A shared part should transfer once."')]},
'SV-15225':{17:RM},
'SV-15226':{10:[P('The job keeps its words: "Charge 4 batteries". Only real prices are hidden, such as "$400". {V1}, section 6: "Amounts are intended to be filtered while hours, counts and usable part numbers remain."')],11:RM,12:[P('The same happens to hours in a chat answer: "How long will the whole job take?" is answered with "[amount removed] estimated".')]},
'SV-15238':{12:RM},
'SV-15247':{12:[P('{V1}, FR-11: "An advisor can request a scope correction, another job, removal, restoration, a split or a combination in conversation."')]},
'SV-15262':{11:[P('{V1}, FR-05: "ShopCoach can separate complaints, identify an existing job, and propose new repair, inspection or diagnostic work."')]},
'SV-15267':{10:[P('Two jobs: the oil change and the grease. "Plus" and "along with" only join two jobs. {V1}, FR-05: no "duplicate job or unrequested repair".')],11:RM},
'SV-15269':{11:RM},
'SV-15270':{11:[P('SV-14651 says the same: "A complete request such as “Diagnose DEF heater” keeps its wording."')]},
'SV-15272':{11:[P('{V1}, section 3: the goal is to "add only authorized scope".')]},
'SV-15276':{10:[P('At least both ends of one axle: 2 seals and 2 shoe sets, the same in both jobs. If ShopCoach isn’t sure, the guess should start from both ends. The {V1}, FR-07, show it that way: for "Replace the rear brake shoes" the guess is “both rear sides”.')],11:RM},
'SV-15288':{12:[P('{V1}, FR-11: "Check that unrelated jobs and deliberate manual overrides survive."')],13:RM},
'SV-15289':{12:[P('"Diagnosis only" applies to the problem it was typed with. The other jobs in the message are planned as usual. {V1}, section 3: the goal is to "Separate diagnosis from repair".')],13:RM,14:RM},
'SV-15291':{13:[P('A part the customer declined stays off the plan. If ShopCoach thinks another job still needs it, it offers it unticked and says so. {V1}, section 3: the goal is to "add only authorized scope".')],15:RM,16:RM},
'SV-15296':{12:[P('{V1}, QA-18: "Check that shared parts appear once."')],13:RM},'SV-15299':{16:RM,17:RM},
'SV-15301':{18:[P('The main part is on the draft once: not twice, and not left out. ShopCoach adds what the past job doesn’t list. {V1}, FR-10: "A usable match can supply parts". FR-13: "A shared part should transfer once."')],19:RM,20:RM},
'SV-15317':{13:[B('{V1}, FR-12: "A manual Estimated edit carries Tech with it until Tech has been set independently."','SV-13804: "Tech hours follow the estimate until you set them yourself. Change a line\'s estimate hours: Tech changes to match."')]},
'SV-15344':{0:[P('When ShopCoach can’t finish a draft, the draft is marked Not built. Asking for it again in the chat is usually refused, and the draft can’t be removed. So it stays Not built.')],8:[P('The failed draft can’t be removed. It has no X, and "Remove Draft 6." is answered with "Draft 6 is no longer available to edit."')],10:[P('**Expected Result:** The advisor can have the draft built again by asking, or remove it.')],16:[P('{V1}, about an unknown or failed draft (Not built): "Recover or re-request the missing work." That the screen gives no reason is already on the list of known problems (SV-13804), so it isn’t part of this ticket.')]},
}
TITLE={'SV-15344':'Functional: Shop Coach: a draft marked "Not built" usually can\'t be built again or removed'}
NOTE={'SV-15104':'expected behaviour corrected after Joe’s answer','SV-15133':'expected behaviour replaced by Chris’s answer','SV-15137':'expected behaviour replaced by Chris’s answer','SV-15148':'expected behaviour replaced by Chris’s answer, code notes removed','SV-15210':'the point about "Use your best guess" was removed, because the V1 requirements allow the question to stay open','SV-15344':'the point about the missing reason was removed, because it is a known problem','SV-15317':'one wrong sentence about the V1 requirements was removed'}
SRC=open('/tmp/coach/1098055683.txt').read(); D=json.load(open('/tmp/coach/src.json')); SRC+=' '.join(v['d']+' '.join(c[3] for c in v['c']) for v in D.values())
N=lambda s:re.sub(r'\W+',' ',s).strip().lower(); SN=N(SRC)
def txt(n): return n.get('text','') if n.get('type')=='text' else n.get('attrs',{}).get('text','') if n.get('type')=='mention' else ''.join(txt(c) for c in n.get('content',[]) or [])+(' ' if n.get('type') in('paragraph','listItem','tableCell') else '')
bad=0
for k,e in E.items():
    for n,bl in e.items():
        for b in bl:
            for qt in re.findall(r'["“]([^"“”]{18,})["”]',txt(b)):
                if N(qt) not in SN and N(qt) not in N(' '.join(txt(x) for x in I[k]['description']['content'])): print('QUOTE NOT FOUND',k,qt); bad+=1
print('quotes checked, not found:',bad)
import datetime
def build(k):
    d=copy.deepcopy(I[k]['description']); e=E[k]; out=[]
    for n,b in enumerate(d['content']):
        if n in e: out+=e[n]
        else: out.append(b)
    if k=='SV-15210':
        for b in out:
            if b['type']=='orderedList': assert 'best guess' in txt(b['content'][-1]); b['content'].pop()
            if b['type']=='table': c0=len(b['content']); b['content']=[r for r in b['content'] if 'best guess' not in txt(r)]; assert c0-len(b['content'])==2
    if k=='SV-15133':
        for b in out:
            if b['type']=='orderedList': li=b['content'][-1]; assert 'without a question' in txt(li); li['content']=[P('Go back to the plan and click Add 1 Line. The line is added, and nothing mentions the new truck.')]
    if k=='SV-15344' and 'The' : pass
    note=P('Updated on 30 December 2026: '+NOTE.get(k,'source of the expected behaviour corrected and code notes removed' if any(v for v in e.values()) and any(not v for v in e.values()) else 'code notes removed' if not any(e.values()) else 'source of the expected behaviour corrected')+'.')
    for c in note['content']: c.setdefault('marks',[]).append({'type':'em'}) if c['type']=='text' else 0
    i=len(out)
    while i and re.match(r'FYI',txt(out[i-1]).strip()): i-=1
    out.insert(i,note); d['content']=out; return d
def cu(*a): return subprocess.run(['curl','-s','-m','45',*a],capture_output=True,text=True).stdout
def go(k):
    cur=json.loads(cu(U+k+'?fields=summary,status,description'))['fields']
    if json.dumps(cur['description'],sort_keys=True)!=json.dumps(I[k]['description'],sort_keys=True): return k,'CHANGED SINCE SNAPSHOT, skipped'
    f={'description':build(k)}; 
    if k in TITLE: f['summary']=TITLE[k]
    open(f'/tmp/coach/ed/{k}.json','w').write(json.dumps({'fields':f}))
    r=cu('-X','PUT','-H','Content-Type: application/json','-d','@/tmp/coach/ed/'+k+'.json','-w','%{http_code}',U+k)
    a=json.loads(cu(U+k+'?fields=summary,status,description,priority,assignee,parent'))['fields']
    ok=N(' '.join(txt(b) for b in a['description']['content']))==N(' '.join(txt(b) for b in f['description']['content'])); m=lambda d:json.dumps(d).count('"type": "media"')
    return k,r[-160:],a['status']['name'],'text ok' if ok else 'TEXT DIFFERS','images',m(I[k]['description']),m(a['description']),'title ok' if a['summary']==f.get('summary',I[k]['summary']) else 'TITLE?',(a.get('parent') or {}).get('key'),a['assignee']['displayName']
if not GO:
    for k in ('SV-15210','SV-15133','SV-15137','SV-15344','SV-15226'):
        print('=====',k); [print('  -',txt(b).strip()[:420]) for b in build(k)['content'] if b['type']!='table']
elif bad==8:  # 8 = own example messages, read one by one
    with TP(6) as x:
        for r in x.map(go,[k for k in E if len(sys.argv)<3 or k in sys.argv[2:]]): print(*r)
