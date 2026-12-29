import json,subprocess
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; I={v['n']:v['id'] for v in W.values()}; L=lambda n:f"[S2-{n}|https://app.staging.shopview.com/workorders/{I['S-'+n]}/lines]"
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
def up(key,cid,a,b):
    U=f'https://shopview.atlassian.net/rest/api/2/issue/{key}/comment/{cid}'; t=json.loads(c(U))['body']; assert t.count(a)==1; t=t.replace(a,b); r=json.loads(c('-X','PUT','-H','Content-Type: application/json',U,'--data-binary',json.dumps({'body':t}))); print(key,r.get('updated'),b[:200] in r['body'])
a='On a newer truck there is no 25%, so the hours often look right there.'
up('SV-15197','85271',a,a+f'\n\nOn a truck with a past job, ShopCoach uses the hours of the past job instead: "Replace the water pump, not the belt, 6 hours." gives 2 h ({L("82913")}). _Added on 29 December 2026._')
a="Right with the tech's hours directly behind the job:"
up('SV-15221','85272',a,f'On a truck with a past job both numbers are lost: "Replace the starter, 4 hours. Tech gets 3 hours on the starter." gives 1 h and 1 h, the hours of the past job ({L("82912")}). _Added on 29 December 2026._\n\n'+a)
