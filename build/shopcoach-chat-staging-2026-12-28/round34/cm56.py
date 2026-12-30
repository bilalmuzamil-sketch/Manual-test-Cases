import json,subprocess
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
c=lambda *a: subprocess.run(['curl','-s',*a],capture_output=True,text=True).stdout
b=f'''Two more assemblies are cut in two every time I tried. Both halves are included, although each is sold as one part. Staging, 29 December 2026:

||Message||Parts listed||Split||Work orders||
|Replace the ring and pinion|"Ring" + "Pinion gear set"|4 of 4|{L('is_a')}, {L('it_a')}, {L('it_b')}, {L('it_c')} (Ford F-350)|
|Replace the hub and bearing assembly|"Hub" + "Bearing assembly"|3 of 3|{L('it_d')}, {L('is_f')} and {L('it_h')} (Ford F-350)|
|Replace the yoke and shaft assembly|"Yoke" + "Shaft assembly"|1 of 1|{L('is_g')}|

The ring and pinion matters most: the two gears are a matched set and aren't bought separately.'''
B='https://shopview.atlassian.net/rest/api/2/issue/SV-15157/comment'
r=json.loads(c('-X','POST','-H','Content-Type: application/json',B,'--data-binary',json.dumps({'body':b}))); print(r['id'], json.loads(c(B+'/'+r['id']))['body']==b)
