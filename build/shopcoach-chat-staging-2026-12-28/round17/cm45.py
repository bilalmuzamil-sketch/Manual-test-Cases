exec(open('/tmp/coach/cm44.py').read().split("A=f'''")[0])
A=f'''More of the same: remarks about people become a job, ticked and with hours. Staging, 29 December 2026, version v26.52.5-15cfb97.

||Work order||Message||Extra job in the plan||
|{L('82351')}|Clutch is slipping. Boss is mad|*Diagnose boss*, 1 h|
|{L('82352')}|Wipers don't work. Customer is always complaining about our prices|*Diagnose prices*, 0.5 h|
|{L('82340')}|Regen keeps failing, SCR efficiency code. Customer is losing money, needs it back tomorrow|*Diagnose losing money*, 2.5 h|
|{L('82350')}|Check engine light on. He is broke down on the I-80 and the load is spoiling|Diagnose broke down, Diagnose spoiling load (both wait for an answer)|

Left out correctly: "Driver is upset, second time this month" {L('82347')}, "Customer is losing money every day" {L('82346')} and "Customer is losing money, needs it back tomorrow" {L('82345')}, {L('82349')}.'''
r=subprocess.run(['curl','-s','-X','POST','-H','Content-Type: application/json','https://shopview.atlassian.net/rest/api/2/issue/SV-15198/comment','--data-binary',json.dumps({'body':A})],capture_output=True,text=True).stdout; d=json.loads(r); print(d.get('id') or r[:200])
