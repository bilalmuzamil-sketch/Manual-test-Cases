"""One worklist per kept test: lines from removed tests, confirmed corrections, extra checks, eighth-list text, folder. -> WORK.json"""
import json,re,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); Z='../size-review-2026-12-29/'
B=json.load(open('../eighth-list-2026-12-28/BASE.json')); K={d['tms_id']:k for k,d in B.items()}
E={c['key']:c for c in json.load(open('../eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']}
C={int(k):v for k,v in json.load(open(Z+'text.json')).items()}
R={int(r['id']):r for k in range(1,5) for r in json.load(open(Z+f'out/C{k}.json'))}
D={i for i,r in R.items() if r['verdict'] in('REPEAT','LOOK')}
F={int(r['id']):r for k in(1,2,3) for r in json.load(open(Z+f'out/F{k}.json'))}
V={int(r['id']):r for n in range(1,11) for r in json.load(open(Z+f'out/W{n}.json'))}
W=collections.defaultdict(lambda:dict(lines=[],fix=[],refs=[])); S=lambda s:set(re.findall(r'S\d+-[A-Z]+\d+[a-z]?|SV-\d+|INV-\d+',s or '')); drop={}
NM={v:k for k,v in json.load(open('../tms-2026-12-21/state.json'))['folders'].items()}
for i in sorted(D):
    r=R[i]; t=int(r['target']); g=[t]+[int(x) for x in re.findall(r'1000\d{4}',r.get('add') or '') if int(x) not in D and int(x)!=t and int(x)!=i]
    if i==10007710: g=[10007728]
    if i==10006766: g=[10007931]
    if i==10007741: g=[t,10007731]
    if r['verdict']=='LOOK':
        for x in dict.fromkeys(g): W[x]['lines'].append({'from':i,'from_key':K[i],'add':r['add'],'reason':r['reason']})
    miss=sorted(S(C[i]['refs'])-S(C[t]['refs']))
    if miss: W[t]['refs'].append({'from':i,'ids':miss})
    drop[K[i]]={'tms_id':i,'title':C[i]['title'],'kept':t,'kept_key':K[t],'verdict':r['verdict'],'add':r.get('add'),'reason':r['reason'],'added_to':[K[x] for x in dict.fromkeys(g)] if r['verdict']=='LOOK' else []}
for i,r in F.items():
    if r['verdict'].startswith('VALID') and i not in D and (not r.get('in_eighth') or i==10007784): W[i]['fix'].append({'severity':r['severity'],'text':r.get('text') or V[i]['fix'],'source':r.get('source'),'reason':r.get('reason')})
X={10006842:'Same fault as 10006841: "Order Details Complete" is not offered on a PO with no lines. Check.',10007000:'Buttons are white, not grey (PRD comment 1105920184 item 153).',10007445:'S5-R16: the Undo Placement window has a tick box; the button needs the reason AND the tick. A tick step is missing.',
 10007346:'The message STARTS WITH the quoted text (see 10007787).',10007629:'The message STARTS WITH the quoted text (see 10007787).',10007018:'It creates a customer invoice, but its role has no Invoicing & payments right.',10006804:'It goes on with the Drafts window still open: a Close step is missing.',
 10008329:'Step 2 says all groups are closed, but a "No Parts Yet" group opens by itself. Check.',10007440:'Step 8: part sale Cancel with "The job still needs these 2" ticked: check the result against the PO answers.',10007989:'The confirm button is loosely named: name it from a source.',10007172:'The confirm button is loosely named: name it from a source.',10007193:V[10007193]['fix'],10008533:V[10008533]['fix'],10006762:'Step 1 asks for part checkboxes while the groups are still closed. Check.',10006569:"Its user has no 'Part Library and Inventory → View'; the entry 'Part Library' may not show. See the line from 10007534."}
for i in(10007032,10007057,10008014,10008017): X[i]='Unit cost in the Receive Parts box: five decimals (S6-R22), as in the neighbouring tests. Check whether this step is in Receive Parts and correct.'
for i in(10007613,10007621,10008242,10008478,10008521,10008528): X[i]="A payment action in the vendor invoice's three-dots menu is in no source (S13-R56 lists that menu). Check how the source says a vendor invoice is paid (S13-R16, PO answers, the SETUP file line 210) and use only a path a source gives; see how 10007233 and 10007283 are corrected in out/F2.json."
for i,t in X.items():
    if i not in D: W[i]['fix'].append({'severity':'check','text':t,'source':'','reason':'found during the review, not yet confirmed'})
for r in json.load(open(Z+'out/W11.json')):
    if r['verdict']=='FIX' or (r['verdict']=='MERGE' and E[r['id']]['action']=='create'):  # a live test proposed by W11 only was not in the approved 198: it stays
        e=E[r['id']]
        if r['verdict']=='FIX': W[e['tms_id'] or r['id']]['fix'].append({'severity':'draft','text':r['fix'],'source':'','reason':'review of the drafts'})
        else:
            t=str(r['target']); t=int(t) if t.isdigit() else t
            if t not in E and t in B: t=B[t]['tms_id']
            W[t]['lines'].append({'from':r['id'],'from_key':r['id'],'add':r.get('how'),'reason':r.get('proof')})
            drop[r['id']]={'tms_id':e['tms_id'],'title':e['title'],'kept':t,'verdict':'DRAFT-MERGE','add':r.get('how'),'draft':True}
out={}
for i,w in W.items():
    if i in D: print('target is dropped?',i); continue
    k=K.get(i,i); w['base']='eighth' if k in E else 'live'; w['key']=k; w['tms_id']=i if isinstance(i,int) else E[k]['tms_id']; w['folder']=(NM[C[i]['sec']] if i in C else E[k]['folder_path'].split(' > ')[-1]); w['title']=(E.get(k) or B[k])['title']; out[k]=dict(w)
json.dump(out,open('WORK.json','w'),ensure_ascii=False,indent=1); json.dump(drop,open('DROP.json','w'),ensure_ascii=False,indent=1)
refonly=[k for k,w in out.items() if not w['lines'] and not w['fix']]
print('tests to touch',len(out),'refs only',len(refonly),'both',sum(bool(w['lines'] and w['fix']) for w in out.values()),'base eighth',sum(w['base']=='eighth' for w in out.values()),'drop',len(drop)); print(collections.Counter(w['folder'] for w in out.values()))
need=set()
for i in D:
    for x in R[i].get('also_needs') or []: need.add(int(x))
print('needed but dropped',(need|{10007693,10006772,10008230,10006576,10006897,10006882,10006593,10007950,10007731,10007412,10008263,10007204,10008277,10007461,10007624,10006923,10007249})&D)
