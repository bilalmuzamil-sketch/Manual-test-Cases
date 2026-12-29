import json,subprocess
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
B='https://shopview.atlassian.net/rest/api/2/issue/SV-15160'
print(json.loads(c(B+'?fields=status'))['fields']['status']['name'])
a=json.loads(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/other-side-refused.png',B+'/attachments')); print(a[0]['filename'])
rows=[('Replace the left headlight.','Also replace the right headlight.','83071'),('Replace the left headlight.','Replace the right headlight.','83074'),('Replace the left headlight.','Replace the right one too.','83070'),('Replace the left headlight.','Also the right one.','83066'),('Replace the left headlight.','Now the right one too.','83061'),('Replace the left headlight.','Now the right one too.','83065'),('Replace the left headlight.','Right headlight is out, replace it.','83079'),('Replace the left steer tire.','Do the right side as well.','83067'),('Replace the front brake shoes.','Same on the rear.','83069'),('Replace the brake chamber on axle 1.','Replace the brake chamber on axle 2.','83076')]
b='''The same refusal also happens with a plain new job and nothing else in the message: *the same part on the other side or the other axle*. It was refused 10 of 12 times on Staging, 29 December 2026.

*Steps to reproduce*
# Open a work order without lines and click *ShopCoach Line Builder*.
# Send _Replace the left headlight._ and wait for the plan.
# Click *Add 1 Line*.
# Send _Also replace the right headlight._

*Actual:* "This plan is read only. Changes are made on the work order line. You can still ask questions about it." No draft is made for the right headlight.
*Expected:* a new plan with a draft for the right headlight. ShopCoach V1 requirements, FR-19: "Start a new proposal in the same conversation for additional work."

!other-side-refused.png|width=797,height=560!

||Added first||Message after Add||Work order||
'''+'\n'.join(f'|{x}|{y}|{L(z)}|' for x,y,z in rows)+f'''

*Works:* a different job after the same Add ("Also replace the horn.", {L('83078')}), and two of the 12 ("Replace the drive tires." after the steer tires, {L('83075')}; "Customer also wants the rear brake shoes replaced.", {L('83077')}).'''
r=json.loads(c('-X','POST','-H','Content-Type: application/json',B+'/comment','--data-binary',json.dumps({'body':b}))); print(r['id'])
t=json.loads(c(B+'/comment/'+r['id']))['body']; print(t==b or len(t)-len(b), t.count('|S2-')+t.count('[S2-'))
h=json.loads(c(B+'/comment/'+r['id']+'?expand=renderedBody'))['renderedBody']; print('img' , h.count('<img'),h[h.find('<img'):][:160])
