import json,subprocess
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
B='https://shopview.atlassian.net/rest/api/2/issue/SV-15278'
f=json.loads(c(B+'?fields=status'))['fields']; print(f['status']['name'])
a=json.loads(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/own-part-back.png',B+'/attachments')); print(a[0]['filename'])
own=[('Customer already bought the radiator.','Make it one line.','83233'),('Customer brings his own starter.','Combine them.','83221'),('Customer brings his own starter.','Combine them.','83223'),('Customer brings his own starter.','Combine the horn and the starter.','83212'),('The customer is bringing the water pump.','Combine the two.','83225'),('Customer supplies the alternator.','Put both on one line.','83231'),('He has his own headlight.','Combine them.','83232')]
hand=[('X on the horn part','Combine them.','83229'),('X on the starter part','Put both on one line.','83230')]
b=f'''Combining also brings back parts that were left out on purpose: *a part the customer supplies, or a part removed by hand*. The customer is then charged for his own part. It happened 9 of 9 times on Staging, 29 December 2026.

*Steps to reproduce*
# Open a work order without lines and click *ShopCoach Line Builder*.
# Send _Replace the radiator and the fan belt._ and wait for the plan.
# Send _Customer already bought the radiator._ ShopCoach answers "The radiator: customer-supplied radiator" and leaves the radiator off.
# Send _Make it one line._
# Look at *Parts* on the combined draft.

*Actual:* 1 x Radiator is on the draft again and included. The reply doesn't mention it.
*Expected:* the radiator stays off. ShopCoach V1 requirements, FR-11: "Check that unrelated jobs and deliberate manual overrides survive."

!own-part-back.png|width=666,height=799!

||Part left out by||Then||Work order||
'''+'\n'.join(f'|{x}|{y}|{L(z)}|' for x,y,z in own+hand)+f'''

On {L('83232')} the combined draft was added, so the customer's own headlight is now on the work order.

*Works:* when the customer's part is named in the first message, it stays off after combining ({L('83222')}, {L('83224')}).'''
r=json.loads(c('-X','POST','-H','Content-Type: application/json',B+'/comment','--data-binary',json.dumps({'body':b}))); print(r['id'])
t=json.loads(c(B+'/comment/'+r['id']+'?expand=renderedBody')); print(t['body']==b,t['renderedBody'].count('<img'),t['renderedBody'].count('S2-'))
