import json,subprocess; from PIL import Image
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout; U='https://shopview.atlassian.net/rest/api/2/issue/SV-15319'
d=json.loads(c(U+'?fields=description'))['fields']['description']; w,h=Image.open('/tmp/coach/n/hours-past-job.png').size
def rep(a,b):
    global d; assert d.count(a)==1,(a[:50],d.count(a)); d=d.replace(a,b)
rep("ShopCoach doesn't use those hours as typed. On an older truck it adds the age time on top, so the customer is quoted more. The reply doesn't say so.","ShopCoach doesn't use those hours. On a truck with a past job it takes the hours of the past job instead. On an older truck it adds the age time on top. The customer is quoted the wrong time, and the reply doesn't say so.")
rep("For example, on a truck from 2014:\n",f"""For example, on a truck with a past job:
* "Replace the starter and the alternator. 3 hours for the starter, 4 hours for the alternator." The plan has 1 h and 1.5 h, together 2.5 h instead of 7 h ({L('82889')}, first picture).
* "Replace the water pump and the horn. Bill 6 hours for the water pump and 1 hour for the horn." The water pump has 2 h ({L('82887')}).
* "Replace the starter and the horn. 4 hours for the starter, 1 hour for the horn." The starter has 1 h ({L('82881')}).

On a truck from 2014 without past jobs:
""")
rep(f"({L('82745')}, picture)",f"({L('82745')}, second picture)")
rep("gives 3.5 h and 2.5 h ("+L('82737')+", also a 2014 truck).","gives 3.5 h and 2.5 h ("+L('82737')+", 2014 truck). \"Replace the starter, 3 hours, and the alternator, 4 hours.\" gives 3 h and 4 h on a truck with the same past jobs ("+L('82888')+").")
rep("*Actual Result:* The typed hours are changed, 8 of 8 times:","*Actual Result:* The typed hours are not used: 3 of 3 times on trucks with a past job (above), and 8 of 8 times on trucks from 2014:")
rep("h2. Screenshots\n",f"h2. Screenshots\n!hours-past-job.png|width={w//2},height={h//2}!\n\n")
print(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/n/hours-past-job.png',U+'/attachments')[:80])
print(c('-X','PUT','-H','Content-Type: application/json',U,'--data-binary',json.dumps({'fields':{'description':d,'summary':'Functional: Shop Coach: hours typed after the list of jobs are not used ("3 hours for the starter, 4 hours for the alternator" gives 1 h and 1.5 h)'}})) or 'saved')
f=json.loads(c(U+'?fields=description,summary,priority,assignee&expand=renderedFields')); print(f['fields']['summary']); print(f['renderedFields']['description'].count('<img'),f['fields']['priority']['name'],f['fields']['assignee']['displayName']); print(f['fields']['description'][:1900])
