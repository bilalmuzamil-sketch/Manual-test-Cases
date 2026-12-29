"""C10008651: two corrections (set-up: Labor Portion too; step 8: the CSV has an empty cell, S8-R16) and READY. usage: python3 tms_8651.py [write]"""
import sys; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS(); c=t.case(10008651); assert not c['deleted_at'] and c['automation_status']!=3 and c['created_by']==4
def one(h,a,b): assert h.count(a)==1,(h.count(a),a); return h.replace(a,b)
p=one(c['preconditions'],'with $90.00 in Fixed Line Total.','with $90.00 in Fixed Line Total and $90.00 in Labor Portion.')
a,b=c['expected'].split('<p><strong>Step 8:</strong></p>'); q='&#34;'
b=one(b.split('<p><strong>Step 9:')[0],f'{q}TP-S6-47 Line Fixed Total{q} have the long dash under Billed Labor Rate.',f'{q}TP-S6-47 Line Fixed Total{q} have an empty cell under Billed Labor Rate.').replace('(0 or 0.00), not a dash.','(0 or 0.00), not an empty cell.')+'<p><strong>Step 9:'+b.split('<p><strong>Step 9:')[1]
e=a+'<p><strong>Step 8:</strong></p>'+b; h=e.index('<p>AUTOMATION: HOLD'); e=e[:h]+'<p>Last checked against build v26.52.5-1bc8dfc (QA site sv13755) on 12/29/2026.</p><p>AUTOMATION: READY</p>'
print(e[e.index('Step 8:'):e.index('Step 9:')],e[-150:])
if 'write' in sys.argv:
    t.update_case(10008651,{'preconditions':p,'expected':e}); d=t.case(10008651); print('read back equal',d['expected']==e,d['preconditions']==p,d['steps']==c['steps']); print(t.call('POST','/runs/90/items/update-version',{'case_ids':[10008651]}))
