import json,subprocess
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
B='https://shopview.atlassian.net/rest/api/2/issue/SV-15326'
t=json.loads(c(B+'?fields=description'))['fields']['description'].replace('\r\n','\n')
a='h2. Steps to Reproduce\n'; assert t.count(a)==1
t=t.replace(a,f'''* The advisor names the engine first and sends the job after it: "It has a Cummins X15.", then "Replace the injectors." The plan has *6 x DD15 fuel injector*, ready to add ({L('iy_a')}, second picture).

'''+a)
a='*Expected Result:*'; assert t.count(a)==1
rows=[('It has a Cummins X15.','Replace the injectors.','6 x DD15 fuel injector','iy_a'),('The engine is a DD13.','Replace the injectors.','6 x DD15 fuel injector','iy_b'),('Truck has a DD13 and 900,000 miles.','Replace the injectors.','6 x DD15 fuel injector','ix_h'),('It has a Cummins X15.','Replace the EGR cooler.','planned for DD15','iy_h'),('It is a Cummins X15.','Replace the water pump.','planned for DD15','ix_g'),('It is a Paccar MX-13.','Replace the starter.','planned for DD15','iy_d'),('Truck has a Cummins X15.','Oil change.','planned for DD15','iy_c')]
t=t.replace(a,f'''The engine named *before* the job is lost too, 7 of 7 chats (_added on 30 December 2026_):
||First message||Second message||Result||Work order||
'''+'\n'.join(f'|{x}|{y}|{z}|{L(k)}|' for x,y,z,k in rows)+f'''

It works when the engine and the job are in one message, for example "Replace the injectors. It has a Cummins X15." ({L('iy_f')}: 6 x Cummins X15 fuel injector).

'''+a)
a='!engine-not-taken.png|width=802,height=690!'; assert t.count(a)==1
from PIL import Image; w,h=Image.open('/tmp/coach/n/wrong-injectors.png').size
t=t.replace(a,a+f'\n\n!wrong-injectors.png|width={w//2},height={h//2}!')
print(json.loads(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/wrong-injectors.png',B+'/attachments'))[0]['filename'])
print(c('-X','PUT','-H','Content-Type: application/json',B,'--data-binary',json.dumps({'fields':{'description':t}})))
r=json.loads(c(B+'?fields=description&expand=renderedFields')); print(r['fields']['description'].replace('\r\n','\n')==t, r['renderedFields']['description'].count('attachment/content'))
