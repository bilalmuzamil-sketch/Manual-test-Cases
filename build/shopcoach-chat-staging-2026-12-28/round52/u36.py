import json,subprocess,sys
U='https://shopview.atlassian.net/rest/api/2/issue/SV-15336'
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
g=lambda:json.loads(subprocess.run(['curl','-s','-m','20',U+'?fields=description,summary'],capture_output=True,text=True).stdout)['fields']
f=g(); d=f['description']; print(f['summary']); nl='\r\n' if '\r\n' in d else '\n'
a='There is no line 3, 4, 5 or 6 on those work orders.'; assert d.count(a)==1 and 'It is not only about removing' not in d
new=a+nl+nl+f'''It is not only about removing. On work orders with 2 saved lines and Draft 3 to Draft 6 in the plan, 11 of 13 other changes by number were refused the same way:'''+nl+nl.join([
f'* {L("lj_b")}: "Combine 3 and 4.", "Add a relay to 4.", "2 of them on 5." and "Split 4."',
f'* {L("lj_d")}: "Untick 4.", "Move 6 to the top.", "Rename 3 to Replace city horn.", "Make 5 warranty." and "Take the part off 4."',
f'* {L("lj_f")}: "Split 4."', f'* {L("lj_g")}: "{MSG}"'.replace('{MSG}','') if False else f'* {L("lj_g")}: "'+json.load(open('/tmp/coach/q/ta180.json'))['lj_g']['s'][-1][1]+'"'])+nl+nl+'With the word "Draft" it works, for example "Add a relay to Draft 6." and "Untick Draft 6."'
n=d.replace(a,new)
if '--go' in sys.argv:
    json.dump({'fields':{'description':n}},open('/tmp/coach/u36.json','w')); print(subprocess.run(['curl','-s','-m','20','-w','%{http_code}','-X','PUT','-H','Content-Type: application/json','-d','@/tmp/coach/u36.json',U],capture_output=True,text=True).stdout); print('as sent:',g()['description'].replace('\r','')==n.replace('\r',''))
else: print(new)
