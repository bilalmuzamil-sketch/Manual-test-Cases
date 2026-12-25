"""Folds the approved second list into the drafts (QA lead, 25 Dec 2026: "Yes, write the second list for PO and Receiving") and writes tms-2026-12-25/NEXT-WRITE-LIST.json."""
import json,glob,os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
J=json.load(open(P+'second-list-2026-12-24/SECOND-LIST.json')); U={c['key']:c for c in J['cases']+J['wording_only']}; RM={r['key']:r for r in J['remove']}
KEEP=('key','action','tms_id','folder_path','title','preconditions','steps','expected','automation','refs','pictures','held','hold_reason','basis','no_manual')
seen=set(); wl=[]
for f in sorted(glob.glob(P+'drafts/DRAFTS-W*-2026-12-21.json')):
    if '-WU-' in f: continue
    raw=open(f).read(); d=json.loads(raw); cs=d if isinstance(d,list) else d.get('drafts',d.get('cases')); n=0
    for c in cs:
        if c['key'] in U:
            u=U[c['key']]; seen.add(c['key']); n+=1
            for k in KEEP:
                if k in('key','action','tms_id'): continue
                c[k]=u.get(k)
            if u.get('tms_id'): c['tms_id']=int(u['tms_id'])
        if c['key'] in RM: c['remove']=True; c['remove_reason']='25 Dec 2026: '+RM[c['key']]['why']; c['tms_id']=int(RM[c['key']]['tms_id']); seen.add(c['key']); n+=1
    if n: open(f,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
new=[{k:c.get(k) for k in KEEP} for c in U.values() if c['action']=='create']
fu=P+'drafts/DRAFTS-WU-2026-12-21.json'
if not os.path.exists(fu): json.dump(new,open(fu,'w'),indent=1,ensure_ascii=False)
assert {k for k,c in U.items() if c['action']=='update'}|set(RM)==seen
cases=[{'key':k,'action':c['action'],'tms_id':c.get('tms_id'),'held':bool(c.get('held'))} for k,c in U.items()]
json.dump({'date':'2026-12-25','feature_squad':'PO and Receiving','what':'second list, all of Ammar\'s answers up to 24 Dec 19:20 UTC','counts':{'update':len(seen)-len(RM),'create':len(new),'remove':len(RM)},'remove':J['remove'],'cases':cases},open(P+'tms-2026-12-25/NEXT-WRITE-LIST.json','w'),indent=1,ensure_ascii=False)
print(len(seen),len(new))
