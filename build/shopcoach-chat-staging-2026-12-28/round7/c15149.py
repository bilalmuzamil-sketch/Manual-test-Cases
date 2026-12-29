import json,subprocess
from PIL import Image
def c(*a):
    o=subprocess.run(['curl','-s','--compressed','-m','60','-w','\n%{http_code}',*a],capture_output=True,text=True).stdout; b,_,s=o.rpartition('\n'); return s,(json.loads(b) if b.strip() else {})
J='https://shopview.atlassian.net/rest/api/2/issue/SV-15149'
s,i=c(J+'?fields=status,comment'); print(s,i['fields']['status']['name'],len(i['fields']['comment']['comments']))
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[S2-{W[k]['n'].split('-')[-1]}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
im=Image.open('oil.png'); h=round(720*im.height/im.width)
b=f"""The same happens when the advisor names the fluid in a second message. 4 of 5 on Staging Heavy Duty, 29 December 2026, version v26.52.4-487fd3d.

*Steps to reproduce*
# Open a work order with a customer and a truck but no lines. Click *ShopCoach Line Builder* at the top right.
# Send _Oil change_ and wait for the plan.
# Send _Use 40 quarts of 10W-30_
# Look at the draft: *Parts (1)* is only the oil filter.
# Click *Optional parts (2)*. The 40 quarts of 10W-30 are there, next to a second oil row that nobody asked for.

!oil.png|width=720,height={h}!

||Second message||Work order||Is it on the line?||
|Use 40 quarts of 10W-30|{L('wh_2')}|No, optional|
|Make it 44 quarts of Rotella 15W-40|{L('wh_3')}|No, optional|
|Use 38 quarts of 15W-40 and 2 filters|{L('wh_1')}|No, optional (the filters are right)|
|Use 28 quarts of synthetic ATF|{L('wh_5')}|No, optional|
|Use 38 quarts of 15W-40 and 2 filters|{L('wg_2')}|Yes, but as "Engine oil" without the grade|
|Use 38 quarts (no grade)|{L('wh_6')}|Yes|

*Expected:* the fluid the advisor named, in that amount, is on the line, and the row it replaces is gone."""
s,a=c('-H','X-Atlassian-Token: no-check','-F','file=@oil.png',J+'/attachments'); print('att',s)
s,r=c('-X','POST','-H','Content-Type: application/json','-d',json.dumps({'body':b}),J+'/comment'); print('comment',s,r.get('id'))
s,r=c(f"https://shopview.atlassian.net/rest/api/3/issue/SV-15149/comment/{r['id']}"); t=json.dumps(r); print(t.count('"type": "media"'),t.count('"tableRow"'))
