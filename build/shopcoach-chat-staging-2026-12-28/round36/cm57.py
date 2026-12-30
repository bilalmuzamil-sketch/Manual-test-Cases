import json,subprocess,sys
from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
rows=[('Customer brings his own starter.','Replace the starter.','1 starter on the line','jz_a'),('Customer supplies the tires.','Replace the steer tires.','2 steer tires on the line','ka_b'),('Labor only, customer has all the parts.','Replace the water pump.','water pump and gasket on the line','ka_c'),('No parts, labor only.','Replace the alternator.','1 alternator on the line','jz_f'),('Only work on the left side today.','Replace the headlights and the mirrors.','both sides','jz_c'),('We only do the right side today.','Replace the steer tires and the brake chambers on the steer axle.','both sides','ka_d')]
w,h=Image.open('/tmp/coach/n/own-tires-lost.png').size
b='''The same thing happens with other facts, not only the engine. When the advisor writes a condition first and the job in the next message, ShopCoach answers that it can't help or finds no job, and the plan ignores the condition. The customer can be charged for his own parts, or for both sides.

6 of 7 chats on Staging (version v26.52.5-e27884c), 30 December 2026:
||First message||Second message||Plan||Work order||
'''+'\n'.join(f'|{x}|{y}|{z}|{L(k)}|' for x,y,z,k in rows)+f'''

It worked for "He has his own batteries.", then "Replace the batteries." ({L('ka_a')}).
It also works when both are in one message, 3 of 3: "Customer brings his own starter. Replace the starter." ({L('ka_e')}), "Only work on the left side today. Replace the headlights and the mirrors." ({L('ka_f')}), "No parts, labor only. Replace the alternator." ({L('ka_g')}).

Steps for the picture: open a work order without lines, click *ShopCoach Line Builder*, send "Customer supplies the tires.", then send "Replace the steer tires."

!own-tires-lost.png|width={w//2},height={h//2}!'''
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
B='https://shopview.atlassian.net/rest/api/2/issue/SV-15326'
print(b[:300]) 
if 'go' in sys.argv:
    print(json.loads(c(B+'?fields=status'))['fields']['status']['name'])
    print(json.loads(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/own-tires-lost.png',B+'/attachments'))[0]['filename'])
    i=json.loads(c('-X','POST','-H','Content-Type: application/json',B+'/comment','--data-binary',json.dumps({'body':b})))['id']
    r=json.loads(c(B+f'/comment/{i}?expand=renderedBody')); print(i,r['body'].replace('\r\n','\n')==b,r['renderedBody'].count('attachment/content'),r['body'].count('S2-'))
