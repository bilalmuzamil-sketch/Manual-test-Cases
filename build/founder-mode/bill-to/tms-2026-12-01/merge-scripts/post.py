import json,re,os,sys
sys.path.insert(0,'.')
from signin import detect,build
R='/home/user/Manual-test-Cases/'
D=R+'build/founder-mode/bill-to/'
OUT=D+'tms-2026-12-01/'
E=json.load(open('stage1.json'))
C=json.load(open(OUT+'REVIEW-C.json'))
OV=json.load(open('overrides.json'))
RUN='AUTOMATION: Not available on Build to test Yet - Last checked 12/1/2026'
log=[]
def allstr(e): return [e['title']]+e['preconditions']+e['steps']+[r for x in e['expected'] for r in x['results']]
def mapall(e,f):
    e['title']=f(e['title']); e['preconditions']=[f(x) for x in e['preconditions']]; e['steps']=[f(x) for x in e['steps']]
    for x in e['expected']: x['results']=[f(r) for r in x['results']]
# 1. coordinator update
E=[e for e in E if e['key']!='DC-H18']
for e in E:
    e.setdefault('notes',[])
    if e['key'] in ('DC-H16','DC-H17'):
        q='16 (now 20)' if e['key']=='DC-H16' else '17'
        e['automation']=RUN; e['held']=False
        e['notes'].append('Released from hold on 1 Dec 2026: question %s was withdrawn because the tech plan answers it (%s); this design-version case follows that answer.'%(q, 'section 5: the payer\'s Customer column ignores search and follows Open only' if e['key']=='DC-H16' else 'D9: the asset tab\'s Bill To column is decided over the whole filtered list'))
    if 'row 39' in e['automation']:
        e['automation']='AUTOMATION: HOLD - waiting on the PO: on an invoiced work order, which Bill To the deposit link check compares (question 27)'
    e['held']=e['automation'].startswith('AUTOMATION: HOLD')
# 2. phone sign-in lines (C)
for e in E:
    for i,p in enumerate(e['preconditions']):
        m=re.match(r'^Use a phone, or a browser window 390 pixels wide, signed in as an Admin at the test location\.$',p)
        if m:
            perms,caps=detect(' '.join(e['steps']),' '.join(x for x in e['preconditions'] if x.startswith('Start on')),e['title']+' '+' '.join(r for x in e['expected'] for r in x['results']))
            s=build(perms,caps)[len('Sign in as '):]
            e['preconditions'][i]='Use a phone, or a browser window 390 pixels wide, signed in at the test location as '+s
            e['signin_changed']=True; e['signin_old']=p
# 3. text overrides
TOV=json.load(open('text_overrides.json'))
for e in E:
    for old,new in TOV.get(e['key'],[]):
        hit=[False]
        def f(s):
            if old in s: hit[0]=True; return s.replace(old,new)
            return s
        mapall(e,f)
        if not hit[0]: log.append('TEXT-OVERRIDE MISS %s: %s'%(e['key'],old[:80]))
# 4. assets in C
for e in E:
    if e['source_batch']!='C': continue
    pre=e['prefix']; t='\n'.join(e['preconditions'])
    if 'a new asset for this test' in t:
        u='"%s Unit"'%pre
        def f(s):
            if 'a new asset for this test' in s and u not in s:
                s=s.replace('a new asset for this test, ','a new asset for this test ',1).replace('a new asset for this test','a new asset for this test, %s,'%u,1)
            s=s.replace("Open the asset's page.",'Open the page of asset %s.'%u)
            s=s.replace("Start on the asset's Work Orders tab",'Start on the Work Orders tab of asset %s'%u)
            return s
        e['preconditions']=[f(x) for x in e['preconditions']]; e['steps']=[f(x) for x in e['steps']]
        e['n_letters']=e.get('n_letters',0)+1
# 5. name cleanups
def clean(s):
    s=re.sub(r'\["(BT-[^"]+)"\'s name\]',r'\1',s)
    s=re.sub(r' \(the part in square brackets is "BT-[^"]+"\'s name( as saved)?\)','',s)
    s=re.sub(r'"(BT-[^"]+)"\'s name\b(?! field)',r'"\1"',s)
    s=s.replace('a new customer for this test, a new customer for this test','a new customer for this test')
    return s
for e in E: mapall(e,clean)
# 6. Reverse window buttons in capitals
for e in E:
    if e['key'] in ('10000789','10000790'):
        e['steps']=[s.replace('Click "Open Payments".','Click "OPEN PAYMENTS".').replace('Click "Close".','Click "CLOSE".') for s in e['steps']]
# 7. angle brackets and menu paths
for e in E:
    had=[False]
    def f(s):
        s=s.replace('Settings > Roles & Permissions','Settings, then Roles & Permissions').replace('Edit Customer > Internal customer','Edit Customer, then Internal customer')
        if '<' in s or '>' in s:
            had[0]=True
            s=s.replace('<','[less-than sign]').replace('>','[greater-than sign]')
        return s
    mapall(e,f)
    if had[0]:
        e['preconditions'].append('Where this test writes [less-than sign] or [greater-than sign], type, or look for, the less-than or greater-than character itself; the test case tool cannot display those two characters.')
        e['notes'].append('The less-than and greater-than characters are written as [less-than sign] and [greater-than sign] because TMS strips them; the last precondition tells the tester to type the characters themselves.')
def cap(s): return s[0].upper()+s[1:] if s and s[0].islower() else s
for e in E: mapall(e,cap)
json.dump(E,open('stage2.json','w'),indent=1,ensure_ascii=False)
print('\n'.join(log)); print(len(E))
