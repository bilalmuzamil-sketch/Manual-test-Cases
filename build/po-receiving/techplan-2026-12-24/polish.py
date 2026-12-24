import json,re
M=json.load(open('MERGED.json')); K={m['key']:m for m in M}
s=json.dumps(M,ensure_ascii=False).replace('{id}','[id]'); M=json.loads(s); K={m['key']:m for m in M}
MID="Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen."
for k in ['PR-TP-A-06']+['PR-TP-B-%02d'%i for i in (1,2,7,10,11,12)]:
    p=K[k]['preconditions']; i=[n for n,x in enumerate(p) if x.startswith('Start on')]; p.insert(i[0] if i else len(p),MID)
def rep(k,a,b):
    x=json.dumps(K[k],ensure_ascii=False); a2,b2=json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]; assert a2 in x,(k,a); K[k].clear(); K[k].update(json.loads(x.replace(a2,b2)))
rep('PR-TP-A-03',"Switching Require Ordering Parts on keeps today's confirmation text","Switching Require Ordering Parts on asks with its own confirmation text")
rep('PR-TP-A-04',', as before the switch.',', the quantity it had when it was added.')
rep('PR-S19-05','Have an old vendor invoice, saved before this release, whose line','Have an old vendor invoice whose line')
p=K['PR-TP-D-11']['preconditions']; p[-1]='Have the "before" pictures of the four screens in the steps (attached to this test). They were taken on staging before the preparation version was deployed there.'
p+=['Compare under the same conditions as the pictures: same location, same user, and the same app time zone and browser time zone (America/Edmonton).','Open each "before" picture side by side with the live screen, in the same sitting, and take a screenshot of both sides.']
rep('PR-TP-D-10','"PR-TP-D-10-A" still shows as Unpaid.','"PR-TP-D-10-A" shows as Unpaid.')
M=list(K.values()); json.dump(M,open('MERGED.json','w'),ensure_ascii=False,indent=1)
M=json.load(open('MERGED.json')); m={x['key']:x for x in M}['PR-S13-54']; r=m['expected'][-1]['results']
if len(r)==2:
    m['steps'].append('Click "Edit Vendor Invoice".'); r.pop(); m['expected'].append({'step':len(m['steps']),'results':['The line\'s empty Cost box shows the amber outline and "Cost missing".']})
json.dump(M,open('MERGED.json','w'),ensure_ascii=False,indent=1)
