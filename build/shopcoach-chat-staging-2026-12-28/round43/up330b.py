import json,subprocess
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
B='https://shopview.atlassian.net/rest/api/2/issue/SV-15330'; t=json.loads(c(B+'?fields=description'))['fields']['description'].replace('\r\n','\n')
a='A meter reading was taken'; assert t.count(a)==1
t=t.replace(a,f'''The same happens when it is sent after a plan: "Replace the horn.", then "Also forklift 500 hour service." adds a second draft with 500 h ({L('kt_a')}).

'''+a)
print(c('-X','PUT','-H','Content-Type: application/json',B,'--data-binary',json.dumps({'fields':{'description':t}})))
r=json.loads(c(B+'?fields=description,status&expand=renderedFields')); print(r['fields']['status']['name'],r['fields']['description'].replace('\r\n','\n')==t,r['renderedFields']['description'].count('attachment/content'))
