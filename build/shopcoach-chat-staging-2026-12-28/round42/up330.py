import json,subprocess
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
B='https://shopview.atlassian.net/rest/api/2/issue/SV-15330'; t=json.loads(c(B+'?fields=description'))['fields']['description'].replace('\r\n','\n')
a='These are right:'; assert t.count(a)==1
t=t.replace(a,f'''A meter reading was taken as labor hours in 1 of 9 messages: "Machine has 450 hours, do an inspection." is planned with 450 h ({L('kp_g')}). The same message was right on the second try ({L('kq_a')}).

'''+a)
print(c('-X','PUT','-H','Content-Type: application/json',B,'--data-binary',json.dumps({'fields':{'description':t}})))
r=json.loads(c(B+'?fields=description&expand=renderedFields')); print(r['fields']['description'].replace('\r\n','\n')==t,r['renderedFields']['description'].count('attachment/content'))
