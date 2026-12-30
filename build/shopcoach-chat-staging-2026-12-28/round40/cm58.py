import json,subprocess,sys
from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
w,h=Image.open('/tmp/coach/n/part-refused.png').size
b=f'''The same answer also comes for a part when a plan with two jobs is open: 2 of 8 chats on Staging, 30 December 2026.

||Plan||Message||Answer||Work order||
|Starter, horn|Add 2 cans of brake cleaner.|"I can't help with that here yet"|{L('kg_d')}|
|Alternator, mirrors|Add 2 tubes of dielectric grease.|"I can't help with that here yet"|{L('kh_b')}|
|Starter, horn (same message, second try)|Add 2 cans of brake cleaner.|Asks which job: the starter or the horn. This is right.|{L('kh_a')}|

Steps: on a work order without lines, click *ShopCoach Line Builder*, send "Replace the starter and the horn.", wait for the plan, then send "Add 2 cans of brake cleaner."

!part-refused.png|width={w//2},height={h//2}!'''
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
B='https://shopview.atlassian.net/rest/api/2/issue/SV-15262'
print(json.loads(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/part-refused.png',B+'/attachments'))[0]['filename'])
i=json.loads(c('-X','POST','-H','Content-Type: application/json',B+'/comment','--data-binary',json.dumps({'body':b})))['id']
r=json.loads(c(B+f'/comment/{i}?expand=renderedBody')); print(i,r['body'].replace('\r\n','\n')==b,r['renderedBody'].count('attachment/content'))
