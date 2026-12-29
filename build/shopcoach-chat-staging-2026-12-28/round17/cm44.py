import json,subprocess,sys
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
A=f'''More of the same: the customer declines a job for one side, then wants it on both sides. ShopCoach puts the first job back and adds one for the other side, which is right. But the new job is planned for *both* sides, so there are 3 parts instead of 2, all ticked. 6 of 10 tries, Staging, 29 December 2026, version v26.52.5-15cfb97.

||Work order||Last message||Job put back||New job for the other side||
|{L('82308')}|Actually do the air bags after all, both sides|1 air bag, 1.75 h|*2 air bags*, 2.75 h|
|{L('82314')}|Actually do the air bags after all, both sides|1 air bag, 1.5 h|*2 air bags*, 2.75 h|
|{L('82317')}|He changed his mind, do the steer tires, both sides|1 tire, 1 h|*2 tires*, 2.75 h|
|{L('82318')}|He says go ahead with the chambers after all, both sides|1 brake chamber, 1.5 h|*2 brake chambers*, 2 h|
|{L('82277')}|Actually he changed his mind, do the mudflap, both sides|1 mudflap, 0.5 h|*2 mudflaps*, 0.75 h|
|{L('82281')}|Actually he changed his mind, do the mudflap, both sides|1 mudflap, 0.5 h|*2 mudflaps*, 0.75 h|

Right 4 times: shocks {L('82306')}, mirrors {L('82307')}, mudflaps {L('82315')} and marker lights {L('82319')}.

*Expected:* one part and one side's hours on each job.'''
B=f'''It also happens when the complaint is added later to an open plan: after "Replace the horn", the message "Also the engine is overheating. Thermostat was replaced last week by another shop." adds a job named "Replace engine overheating" ({L('82312')}, Staging, 29 December 2026).'''
for k,b in(('SV-15218',A),('SV-15299',B)):
    r=subprocess.run(['curl','-s','-X','POST','-H','Content-Type: application/json',f'https://shopview.atlassian.net/rest/api/2/issue/{k}/comment','--data-binary',json.dumps({'body':b})],capture_output=True,text=True).stdout; d=json.loads(r); print(k,d.get('id') or r[:200], d.get('body','')==b)
