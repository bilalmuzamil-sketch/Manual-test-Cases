import sys,json,subprocess; sys.path.insert(0,'/tmp/coach/n'); from cm import post,L
B='https://shopview.atlassian.net/rest/api/2/issue/'; R='https://github.com/ShopView/shopview-shopcoach/blob/ee188c69987afc10e3e8e5358f659a9b69456c6d/app/Services/Assistants/'
def att(k,f): print(subprocess.run(['curl','-s','-H','X-Atlassian-Token: no-check','-F','file=@'+f,B+k+'/attachments'],capture_output=True,text=True).stdout[:0]+f.split('/')[-1])
att('SV-15149','/tmp/coach/n/diff-amount.png'); att('SV-15203','/tmp/coach/n/filters-doubled.png')
post('SV-15149',f'''*Cause found.* A fixed rule in the code reads the typed amount, and it only knows some wordings: [LineBuilderLineValidator.php, statedAmount|{R}LineBuilderLineValidator.php#L922-L943]. When it can't read the amount, the fluid stays unticked. Running the rule on this ticket's eight examples gives the same result as the table: it reads the three that worked and none of the five that failed. So this is a code fault and not a model one, and the title now says Functional.

||Wording||Is the amount read?||Seen today||
|Change the coolant, 12 gallons|yes| |
|Change the coolant *with* 12 gallons|no|not ticked, {L('dr_s')}|
|Change the transmission fluid *with* 28 quarts|no|not ticked, {L('dr_t')}|
|Oil *change, 40 quarts*|no|in the table above|
|A/C recharge, 2.5 pounds of *R134a* (without the word "refrigerant")|no|in the table above|
|14 quarts *in the front*, 18 quarts *in the rear* of 75W-90|no|not ticked, {L('dr_p')}|

*Two amounts in one message can also go wrong.* "Change the diff fluid, 20 quarts front diff and 18 quarts rear diff of 75W-90" gave both diffs 18 quarts on {L('dr_j')}. Only the amount next to "75W-90" is read, and it was used for the front diff too. On {L('dr_o')} the same message left the front diff's 20 quarts unticked.

!diff-amount.png|width=848,height=795!

Staging Heavy Duty, 29 December 2026, version v26.52.5-c960de8.''')
post('SV-15203',f'''An everyday oil change shows the same fault, 2 of 2 times: *"Oil change with 11 gal of 15W40, 2 fuel filters, 1 oil filter."* The 2 from "2 fuel filters" becomes two complete services, so the line gets 4 fuel filters and 2 oil filters, and more hours.

!filters-doubled.png|width=848,height=662!

||Work order||Oil filters (1 asked)||Fuel filters (2 asked)||Estimated||
|{L('dr_m')}|2|4|2.5 h|
|{L('dr_q')}|2|4|3.5 h|

With "Oil change, 2 fuel filters and 1 air filter" the filters got their own drafts and the amounts were right ({L('dr_r')}).

Staging Heavy Duty, 29 December 2026, version v26.52.5-c960de8.''')
T='Functional: Shop Coach: a fluid is left off the line even when the message gives the amount'
print(subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','-X','PUT','-H','Content-Type: application/json','-d',json.dumps({'fields':{'summary':T}}),B+'SV-15149'],capture_output=True,text=True).stdout)
for k in('SV-15149','SV-15203'):
    f=json.loads(subprocess.run(['curl','-s',B+k+'?fields=summary,comment,attachment,status,assignee'],capture_output=True,text=True).stdout)['fields']; print(k,f['summary'],f['status']['name'],f['assignee']['displayName'],[a['filename'] for a in f['attachment']][-2:],f['comment']['comments'][-1]['body'][:80])
