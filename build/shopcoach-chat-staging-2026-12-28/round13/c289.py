import sys,json; sys.path.insert(0,'/tmp/coach/n'); from cm import post
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; L=lambda k:f"[{W[k]['n'].replace('S-','S2-')}|https://app.staging.shopview.com/workorders/{W[k]['id']}/lines]"
C='https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/FreshWorkScope.php'
print(post('SV-15289',f'''The same file also drops a job when its sentence starts with the word "Cancel", even when it names a part. The reply doesn't mention it either.

||Message||Work order||Plan||
|Cancel button on the cruise control is broken, fix it. Replace the horn.|{L('dq_d')}, {L('dq_i')}|only the horn|
|Replace the horn. Cancel switch for the turn signals is stuck, repair it.|{L('dq_j')}|only the horn|
|The cancel button on the cruise control is broken, fix it. Replace the horn.|{L('dq_k')}|both jobs (right)|

"Cancel button" and "cancel switch" should be read as parts, the way "Scratch on the door" already is: [FreshWorkScope.php, line 22|{C}#L22].

Staging Heavy Duty, 29 December 2026, version v26.52.5-c960de8.'''))
